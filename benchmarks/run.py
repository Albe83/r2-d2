#!/usr/bin/env python3
"""Run a ChaosNLI System One benchmark plan against R2D2's public API."""

from __future__ import annotations

import argparse
import gzip
import json
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from benchlib import (
    DataError,
    EXPECTED_JOB_COUNTS,
    LOCK_PATH,
    SCHEMA_VERSION,
    SUITE_ITEMS,
    TEMPLATE_VERSION,
    ManifestError,
    build_plan,
    iso_utc,
    load_lock,
    missing_prediction_row,
    plan_request_bytes,
    prediction_row,
    raw_row,
    read_json_lines,
    serialize_plan,
    sha256_bytes,
    sha256_file,
    validate_datasets,
)


def sanitize_endpoint(endpoint):
    parsed = urllib.parse.urlsplit(endpoint)
    host = parsed.hostname or ""
    if ":" in host and not host.startswith("["):
        host = f"[{host}]"
    netloc = host
    if parsed.port is not None:
        netloc = f"{netloc}:{parsed.port}"
    path = parsed.path or "/"
    return urllib.parse.urlunsplit((parsed.scheme, netloc, path, "", ""))


def git_state():
    try:
        sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=Path(__file__).resolve().parent.parent, text=True
        ).strip()
        dirty = bool(
            subprocess.check_output(
                ["git", "status", "--porcelain"],
                cwd=Path(__file__).resolve().parent.parent,
                text=True,
            ).strip()
        )
        return sha, dirty
    except (OSError, subprocess.CalledProcessError):
        return "unknown", None


def parse_sampling_metadata(raw):
    if raw is None or raw == "unknown":
        return "unknown"
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError(f"--sampling must be a JSON object or 'unknown': {error}") from error
    if not isinstance(value, dict):
        raise ValueError("--sampling must decode to a JSON object")
    return value


def dataset_manifest_block(lock, files):
    return {
        "name": "ChaosNLI v1.0",
        "revision": lock["revision"],
        "source": lock["source"],
        "upstream": lock["upstream"],
        "license": lock["license"],
        "files": {
            subset: {
                "filename": files[subset]["filename"],
                "sha256": files[subset]["sha256"],
                "records": files[subset]["records"],
            }
            for subset in ("snli", "mnli_m", "alphanli")
        },
    }


def make_manifest(args, plan_bytes, planned_count, lock, files):
    sha, dirty = git_state()
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": args.run_id or f"baseline-{args.suite}",
        "started_at": iso_utc(),
        "updated_at": iso_utc(),
        "finished_at": None,
        "git_sha": sha,
        "git_dirty": dirty,
        "dataset": dataset_manifest_block(lock, files),
        "suite": args.suite,
        "seed": args.seed,
        "endpoint": sanitize_endpoint(args.endpoint),
        "model": args.model,
        "template_version": args.template_version,
        "timeout_seconds": args.timeout,
        "planned_count": planned_count,
        "plan_sha256": sha256_bytes(plan_bytes),
        "backend_build": args.backend_build if args.backend_build else "unknown",
        "quantization": args.quantization if args.quantization else "unknown",
        "sampling": parse_sampling_metadata(args.sampling),
        "prompt_profile": getattr(args, "prompt_profile", "r2d2-v1"),
    }


def check_resume_compatibility(existing, expected):
    fields = (
        "schema_version",
        "suite",
        "seed",
        "endpoint",
        "model",
        "template_version",
        "prompt_profile",
        "planned_count",
        "plan_sha256",
        "dataset",
    )
    mismatches = []
    for field in fields:
        if existing.get(field) != expected.get(field):
            mismatches.append(field)
    if mismatches:
        raise ManifestError(
            "existing manifest is incompatible with this invocation: " + ", ".join(mismatches)
        )


def perform_request(endpoint, request_body, timeout):
    started = time.perf_counter()
    status = None
    response_body = None
    failure_kind = None
    failure_detail = None
    details = None
    request = urllib.request.Request(
        endpoint,
        data=request_body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
            response_body = response.read()
    except urllib.error.HTTPError as error:
        status = error.code
        try:
            response_body = error.read()
        except OSError:
            response_body = b""
        details = {"type": "http_error", "message": str(error.reason)}
    except urllib.error.URLError as error:
        reason = error.reason
        if isinstance(reason, TimeoutError) or "timed out" in str(reason).lower():
            failure_kind = "timeout"
        else:
            failure_kind = "transport_error"
        failure_detail = str(reason)
        details = {"type": failure_kind, "message": failure_detail}
    except TimeoutError as error:
        failure_kind = "timeout"
        failure_detail = str(error) or "request timed out"
        details = {"type": failure_kind, "message": failure_detail}
    except OSError as error:
        failure_kind = "transport_error"
        failure_detail = str(error)
        details = {"type": failure_kind, "message": failure_detail}
    elapsed_ms = (time.perf_counter() - started) * 1000.0
    return {
        "status": status,
        "response_body": response_body,
        "elapsed_ms": elapsed_ms,
        "failure_kind": failure_kind,
        "failure_detail": failure_detail,
        "details": details,
    }


def execute_jobs(
    jobs,
    items_by_key,
    endpoint,
    model,
    timeout,
    raw_path,
    predictions_path,
    completed_ids=None,
    sender=perform_request,
    progress_every=100,
    concurrency=1,
):
    completed = set(completed_ids or ())
    raw_path = Path(raw_path)
    predictions_path = Path(predictions_path)
    executed = 0
    lock = threading.Lock()
    raw_handle = raw_path.open("ab")
    predictions_handle = predictions_path.open("a", encoding="utf-8")

    def run_job(job):
        nonlocal executed
        item = items_by_key[(job["subset"], job["uid"])]
        request_body = plan_request_bytes(job, item, model)
        timestamp = iso_utc()
        outcome = sender(endpoint, request_body, timeout)
        raw = raw_row(
            job["job_id"],
            timestamp,
            outcome["elapsed_ms"],
            outcome["status"],
            request_body,
            outcome["response_body"],
            outcome.get("details"),
        )
        raw_line = json.dumps(raw, ensure_ascii=False, separators=(",", ":")).encode("utf-8") + b"\n"
        compressed_raw = gzip.compress(raw_line, mtime=0)
        prediction = prediction_row(
            job,
            outcome["status"],
            outcome["response_body"],
            outcome["elapsed_ms"],
            timestamp,
            failure_kind=outcome.get("failure_kind"),
            failure_detail=outcome.get("failure_detail"),
        )
        prediction_line = json.dumps(prediction, ensure_ascii=False, separators=(",", ":")) + "\n"
        with lock:
            raw_handle.write(compressed_raw)
            raw_handle.flush()
            predictions_handle.write(prediction_line)
            predictions_handle.flush()
            completed.add(job["job_id"])
            executed += 1
            if progress_every and executed % progress_every == 0:
                print(f"completed {executed} jobs", file=sys.stderr, flush=True)

    pending = [job for job in jobs if job["job_id"] not in completed]
    try:
        if concurrency <= 1 or len(pending) <= 1:
            for job in pending:
                run_job(job)
        else:
            with ThreadPoolExecutor(max_workers=concurrency) as executor:
                futures = [executor.submit(run_job, job) for job in pending]
                for future in as_completed(futures):
                    future.result()
    finally:
        raw_handle.close()
        predictions_handle.close()
    return executed


def write_manifest(path, manifest):
    path = Path(path)
    temp = path.with_suffix(".json.tmp")
    temp.write_text(json.dumps(manifest, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    temp.replace(path)


def run_benchmark(args, sender=perform_request, progress_every=100):
    try:
        lock, files = load_lock(LOCK_PATH)
        items_by_subset = validate_datasets()
    except DataError as error:
        raise SystemExit(f"dataset error: {error}") from error
    items_by_key = {
        (item["subset"], item["uid"]): item
        for subset in items_by_subset
        for item in items_by_subset[subset]
    }
    jobs = build_plan(items_by_subset, args.suite, args.seed, args.model)
    expected = EXPECTED_JOB_COUNTS[args.suite]
    if len(jobs) != expected:
        raise SystemExit(f"plan count {len(jobs)} does not match expected {expected} for {args.suite}")
    plan_bytes = serialize_plan(jobs)
    output_dir = Path(args.output)
    manifest_path = output_dir / "manifest.json"
    plan_path = output_dir / "plan.jsonl"
    raw_path = output_dir / "raw.jsonl.gz"
    predictions_path = output_dir / "predictions.jsonl"
    expected_manifest = make_manifest(args, plan_bytes, len(jobs), lock, files)
    concurrency = getattr(args, "concurrency", 1)
    if isinstance(concurrency, bool) or not isinstance(concurrency, int) or concurrency < 1:
        raise SystemExit("--concurrency must be a positive integer")
    if not str(expected_manifest["prompt_profile"]).strip():
        raise SystemExit("--prompt-profile must not be empty")

    if args.resume:
        if not manifest_path.exists():
            raise SystemExit(f"cannot resume: {manifest_path} is missing")
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise SystemExit(f"cannot resume: invalid manifest: {error}") from error
        try:
            check_resume_compatibility(manifest, expected_manifest)
        except ManifestError as error:
            raise SystemExit(str(error)) from error
        if not plan_path.exists() or sha256_file(plan_path) != manifest["plan_sha256"]:
            raise SystemExit("cannot resume: plan.jsonl does not match manifest plan_sha256")
    else:
        if output_dir.exists() and any(output_dir.iterdir()):
            raise SystemExit(f"output directory {output_dir} is not empty; use --resume or a new path")
        output_dir.mkdir(parents=True, exist_ok=True)
        manifest = expected_manifest
        plan_path.write_bytes(plan_bytes)
        raw_path.write_bytes(b"")
        predictions_path.write_text("", encoding="utf-8")
        write_manifest(manifest_path, manifest)

    completed_ids = set()
    if predictions_path.exists():
        existing_rows = read_json_lines(predictions_path)
        plan_ids = {job["job_id"] for job in jobs}
        for row in existing_rows:
            job_id = row.get("job_id")
            if job_id not in plan_ids:
                raise SystemExit(f"cannot resume: predictions contain unknown job_id {job_id!r}")
            if job_id in completed_ids:
                raise SystemExit(f"cannot resume: duplicate prediction for {job_id!r}")
            completed_ids.add(job_id)
    else:
        predictions_path.write_text("", encoding="utf-8")

    try:
        executed = execute_jobs(
            jobs,
            items_by_key,
            args.endpoint,
            args.model,
            args.timeout,
            raw_path,
            predictions_path,
            completed_ids=completed_ids,
            sender=sender,
            progress_every=progress_every,
            concurrency=concurrency,
        )
    except OSError as error:
        raise SystemExit(f"request execution failed: {error}") from error

    # Finalize: ensure one compact prediction row per planned job, including missing jobs.
    completed_ids = {row["job_id"] for row in read_json_lines(predictions_path)}
    missing_ids = [job["job_id"] for job in jobs if job["job_id"] not in completed_ids]
    if missing_ids:
        with predictions_path.open("a", encoding="utf-8") as handle:
            for job in jobs:
                if job["job_id"] in missing_ids:
                    handle.write(
                        json.dumps(missing_prediction_row(job), ensure_ascii=False, separators=(",", ":"))
                        + "\n"
                    )
            handle.flush()

    manifest["finished_at"] = iso_utc()
    manifest["updated_at"] = manifest["finished_at"]
    if raw_path.exists():
        manifest["raw_capture"] = {
            "file": "raw.jsonl.gz",
            "sha256": sha256_file(raw_path),
            "bytes": raw_path.stat().st_size,
        }
    if predictions_path.exists():
        manifest["predictions_file"] = {
            "file": "predictions.jsonl",
            "sha256": sha256_file(predictions_path),
            "bytes": predictions_path.stat().st_size,
        }
    write_manifest(manifest_path, manifest)
    return {"executed": executed, "planned": len(jobs), "output": str(output_dir)}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", required=True, choices=sorted(SUITE_ITEMS))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--template-version", default=TEMPLATE_VERSION)
    parser.add_argument("--backend-build", default="unknown")
    parser.add_argument("--quantization", default="unknown")
    parser.add_argument("--sampling", default="unknown")
    parser.add_argument(
        "--prompt-profile",
        default="r2d2-v1",
        help="Profile or service label recorded for this run (for example r2d2-v1 or cole-v1)",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=1,
        help="Number of concurrent in-flight System One requests",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        result = run_benchmark(args)
    except (ValueError, ManifestError) as error:
        print(f"run failed: {error}", file=sys.stderr)
        return 1
    print(
        f"{args.suite} run complete: executed={result['executed']} "
        f"planned={result['planned']} output={result['output']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
