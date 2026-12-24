#!/usr/bin/env python3
"""Closed-loop sequential and concurrent latency benchmark for System One."""

from __future__ import annotations

import argparse
import gzip
import http.client
import json
import queue
import sys
import threading
import time
import urllib.parse
from pathlib import Path

from benchlib import (
    SCHEMA_VERSION,
    build_plan,
    iso_utc,
    percentile,
    plan_request_bytes,
    sha256_bytes,
    validate_datasets,
)
from run import sanitize_endpoint

DEFAULT_CONCURRENCY = "1,2,4,8,16"


def parse_concurrency(raw):
    levels = []
    for part in raw.split(","):
        part = part.strip()
        if not part:
            continue
        value = int(part)
        if value < 1:
            raise ValueError("concurrency levels must be positive integers")
        if value not in levels:
            levels.append(value)
    if not levels:
        raise ValueError("at least one concurrency level is required")
    return levels


def build_pool(suite, seed, model, pool_size):
    items_by_subset = validate_datasets()
    items_by_key = {
        (item["subset"], item["uid"]): item
        for rows in items_by_subset.values()
        for item in rows
    }
    jobs = build_plan(items_by_subset, suite, seed, model)
    selected = jobs[:pool_size]
    payloads = []
    job_ids = []
    for job in selected:
        payloads.append(plan_request_bytes(job, items_by_key[(job["subset"], job["uid"])], model))
        job_ids.append(job["job_id"])
    pool_sha = sha256_bytes(b"".join(len(payload).to_bytes(8, "big") + payload for payload in payloads))
    return payloads, job_ids, pool_sha


def _validate_http_response(status, data):
    if status != 200:
        return False, None, f"HTTP status {status}"
    try:
        payload = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        return False, None, f"malformed JSON: {error}"
    if not isinstance(payload, dict) or not isinstance(payload.get("answers"), dict):
        return False, None, "missing answers object"
    usage = payload.get("usage")
    if isinstance(usage, dict):
        input_tokens = usage.get("input_tokens")
        output_tokens = usage.get("output_tokens")
        if (
            isinstance(input_tokens, int)
            and not isinstance(input_tokens, bool)
            and input_tokens >= 0
            and isinstance(output_tokens, int)
            and not isinstance(output_tokens, bool)
            and output_tokens >= 0
        ):
            usage = {"input_tokens": input_tokens, "output_tokens": output_tokens}
        else:
            usage = None
    else:
        usage = None
    return True, usage, None


def run_level(endpoint, concurrency, payloads, job_ids, requests_per_level, timeout):
    parsed = urllib.parse.urlsplit(endpoint)
    host = parsed.hostname
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    path = parsed.path or "/"
    if parsed.query:
        path += "?" + parsed.query
    tasks = queue.Queue()
    for index in range(requests_per_level):
        tasks.put(index)
    records = []
    records_lock = threading.Lock()

    def worker():
        connection = None
        while True:
            try:
                request_index = tasks.get_nowait()
            except queue.Empty:
                break
            payload = payloads[request_index % len(payloads)]
            if connection is None:
                connection = http.client.HTTPConnection(host, port, timeout=timeout)
                connection.connect()
            started = time.perf_counter()
            status = None
            valid = False
            usage = None
            error = None
            try:
                connection.request(
                    "POST",
                    path,
                    body=payload,
                    headers={
                        "Content-Type": "application/json",
                        "Content-Length": str(len(payload)),
                    },
                )
                response = connection.getresponse()
                data = response.read()
                status = response.status
                valid, usage, error = _validate_http_response(status, data)
                if response.will_close:
                    connection.close()
                    connection = None
            except Exception as exc:  # noqa: BLE001
                error = f"{type(exc).__name__}: {exc}"
                if connection is not None:
                    connection.close()
                    connection = None
            elapsed_ms = (time.perf_counter() - started) * 1000.0
            record = {
                "concurrency": concurrency,
                "request_index": request_index,
                "job_id": job_ids[request_index % len(job_ids)],
                "latency_ms": elapsed_ms,
                "http_status": status,
                "valid": valid,
                "error": error,
                "usage": usage,
            }
            with records_lock:
                records.append(record)
        if connection is not None:
            connection.close()

    started = time.perf_counter()
    threads = [threading.Thread(target=worker) for _ in range(concurrency)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    wall_time = time.perf_counter() - started
    records.sort(key=lambda row: row["request_index"])
    return records, wall_time


def summarize_level(concurrency, records, wall_time):
    valid_records = [row for row in records if row["valid"]]
    latencies = sorted(row["latency_ms"] for row in valid_records)
    failures = len(records) - len(valid_records)
    input_tokens = sum((row["usage"] or {}).get("input_tokens", 0) for row in valid_records)
    output_tokens = sum((row["usage"] or {}).get("output_tokens", 0) for row in valid_records)
    total_tokens = input_tokens + output_tokens
    return {
        "concurrency": concurrency,
        "requests": len(records),
        "valid": len(valid_records),
        "failures": failures,
        "failure_rate": failures / len(records) if records else None,
        "wall_time_seconds": wall_time,
        "requests_per_second": len(records) / wall_time if wall_time > 0 else None,
        "valid_requests_per_second": len(valid_records) / wall_time if wall_time > 0 else None,
        "latency_ms": {
            "successful_requests": len(latencies),
            "mean": sum(latencies) / len(latencies) if latencies else None,
            "p50": percentile(latencies, 0.50),
            "p95": percentile(latencies, 0.95),
            "p99": percentile(latencies, 0.99),
            "min": latencies[0] if latencies else None,
            "max": latencies[-1] if latencies else None,
        },
        "tokens": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "total_tokens_per_second": total_tokens / wall_time if wall_time > 0 else None,
        },
        "errors": sorted(
            {
                row["error"]
                for row in records
                if not row["valid"] and row["error"] is not None
            }
        ),
    }


def _fmt(value, digits=2):
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def write_report(path, summary):
    lines = [
        "# System One load test",
        "",
        f"- Service: `{summary['service_label']}`",
        f"- Model: `{summary['model']}`",
        f"- Endpoint: `{summary['endpoint']}`",
        f"- Suite/seed pool: `{summary['suite']}` / `{summary['seed']}` "
        f"({summary['pool_size']} fixed requests, sha256 `{summary['request_pool_sha256']}`)",
        f"- Requests per level: `{summary['requests_per_level']}`",
        f"- Warmup requests: `{summary['warmup_requests']}`",
        f"- Mode: closed-loop concurrency, no automatic retries, timeout `{summary['timeout_seconds']} s`",
        f"- Started: `{summary['started_at']}`; finished: `{summary['finished_at']}`",
        "",
        "Client-side latency is measured from request send to response read on persistent HTTP connections. "
        "Token rates use usage returned by the service.",
        "",
        "| Concurrency | Requests | Valid | Failures | Wall s | Req/s | Latency mean ms | p50 ms | p95 ms | p99 ms | Total tokens | Tokens/s |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in summary["levels"]:
        latency = row["latency_ms"]
        tokens = row["tokens"]
        lines.append(
            f"| {row['concurrency']} | {row['requests']} | {row['valid']} | {row['failures']} | "
            f"{_fmt(row['wall_time_seconds'], 2)} | {_fmt(row['requests_per_second'], 2)} | "
            f"{_fmt(latency['mean'], 1)} | {_fmt(latency['p50'], 1)} | "
            f"{_fmt(latency['p95'], 1)} | {_fmt(latency['p99'], 1)} | "
            f"{tokens['total_tokens']} | {_fmt(tokens['total_tokens_per_second'], 2)} |"
        )
    errors = sorted({error for row in summary["levels"] for error in row["errors"]})
    if errors:
        lines.extend(["", "## Errors", ""])
        for error in errors:
            lines.append(f"- `{error}`")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--service-label", default="external")
    parser.add_argument("--suite", default="standard")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--pool-size", type=int, default=200)
    parser.add_argument("--requests-per-level", type=int, default=200)
    parser.add_argument("--warmup", type=int, default=10)
    parser.add_argument("--concurrency", default=DEFAULT_CONCURRENCY)
    parser.add_argument("--timeout", type=float, default=120.0)
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        levels = parse_concurrency(args.concurrency)
        if args.pool_size < 1 or args.requests_per_level < 1 or args.warmup < 0:
            raise ValueError("pool-size and requests-per-level must be positive; warmup must be non-negative")
        payloads, job_ids, pool_sha = build_pool(args.suite, args.seed, args.model, args.pool_size)
    except (ValueError, OSError) as error:
        print(f"loadtest failed: {error}", file=sys.stderr)
        return 1
    output_dir = Path(args.output)
    if output_dir.exists() and any(output_dir.iterdir()):
        print(f"output directory {output_dir} is not empty", file=sys.stderr)
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    started_at = iso_utc()
    raw_path = output_dir / "raw-load.jsonl.gz"
    with gzip.open(raw_path, "wt", encoding="utf-8") as raw_handle:
        for index in range(args.warmup):
            payload_index = index % len(payloads)
            records, _ = run_level(
                args.endpoint,
                1,
                [payloads[payload_index]],
                [job_ids[payload_index]],
                1,
                args.timeout,
            )
            row = records[0]
            raw_handle.write(
                json.dumps(dict(row, phase="warmup"), ensure_ascii=False, separators=(",", ":"))
                + "\n"
            )
        level_summaries = []
        for level in levels:
            records, wall_time = run_level(
                args.endpoint,
                level,
                payloads,
                job_ids,
                args.requests_per_level,
                args.timeout,
            )
            for row in records:
                raw_handle.write(
                    json.dumps(dict(row, phase="measure"), ensure_ascii=False, separators=(",", ":"))
                    + "\n"
                )
            level_summary = summarize_level(level, records, wall_time)
            level_summaries.append(level_summary)
            print(
                f"concurrency {level}: requests={level_summary['requests']} "
                f"valid={level_summary['valid']} req/s={_fmt(level_summary['requests_per_second'])} "
                f"p50={_fmt(level_summary['latency_ms']['p50'], 1)}ms "
                f"p95={_fmt(level_summary['latency_ms']['p95'], 1)}ms "
                f"p99={_fmt(level_summary['latency_ms']['p99'], 1)}ms",
                flush=True,
            )
    summary = {
        "schema_version": SCHEMA_VERSION,
        "service_label": args.service_label,
        "model": args.model,
        "endpoint": sanitize_endpoint(args.endpoint),
        "suite": args.suite,
        "seed": args.seed,
        "pool_size": len(payloads),
        "request_pool_sha256": pool_sha,
        "requests_per_level": args.requests_per_level,
        "warmup_requests": args.warmup,
        "timeout_seconds": args.timeout,
        "started_at": started_at,
        "finished_at": iso_utc(),
        "levels": level_summaries,
    }
    (output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    write_report(output_dir / "report.md", summary)
    print(f"loadtest complete: {output_dir}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
