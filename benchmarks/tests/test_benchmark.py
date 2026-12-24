"""Offline unit tests for the ChaosNLI benchmark (no model inference required)."""

from __future__ import annotations

import base64
import copy
import gzip
import json
import math
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

BENCH_DIR = Path(__file__).resolve().parents[1]
if str(BENCH_DIR) not in sys.path:
    sys.path.insert(0, str(BENCH_DIR))

import benchlib  # noqa: E402
import compare  # noqa: E402
import evaluate  # noqa: E402
import loadtest  # noqa: E402
import run  # noqa: E402


def nli_record(uid="u-nli", old="e", majority="n", counts=(30, 70, 0), dist=(0.3, 0.7, 0.0)):
    return {
        "uid": uid,
        "old_label": old,
        "majority_label": majority,
        "label_count": list(counts),
        "label_dist": list(dist),
        "entropy": 0.8812908992306927,
        "example": {
            "uid": uid,
            "premise": "A premise sentence.",
            "hypothesis": "A hypothesis sentence.",
            "source": "test",
        },
        "old_labels": [],
        "label_counter": {},
    }


def alpha_record(uid="u-alpha", old=1, majority=2, counts=(97, 3), dist=(0.97, 0.03)):
    return {
        "uid": uid,
        "old_label": old,
        "majority_label": majority,
        "label_count": list(counts),
        "label_dist": list(dist),
        "entropy": 0.1943918578315762,
        "example": {
            "uid": uid,
            "obs1": "First observation.",
            "obs2": "Second observation.",
            "hyp1": "First hypothesis.",
            "hyp2": "Second hypothesis.",
            "source": "test",
        },
        "old_labels": [],
        "label_counter": {},
    }


def make_item(subset, uid, old_label=None, majority_label=None, human_tie=False):
    keys = benchlib.ALPHA_KEYS if subset == "alphanli" else benchlib.NLI_KEYS
    criteria = (
        {"hyp1": "First hypothesis.", "hyp2": "Second hypothesis."}
        if subset == "alphanli"
        else dict(benchlib.NLI_CRITERIA)
    )
    old_label = old_label or keys[0]
    majority_label = majority_label or keys[0]
    if human_tie:
        count = 50
        label_count = {key: (50 if index < 2 else 0) for index, key in enumerate(keys)}
        label_dist = {key: (0.5 if index < 2 else 0.0) for index, key in enumerate(keys)}
    else:
        label_count = {key: (70 if index == 0 else 30 if index == 1 else 0) for index, key in enumerate(keys)}
        label_dist = {key: value / 100.0 for key, value in label_count.items()}
    return {
        "subset": subset,
        "uid": uid,
        "state": f"SECRET SOURCE TEXT {subset} {uid}",
        "instructions": benchlib.ALPHA_INSTRUCTIONS if subset == "alphanli" else benchlib.NLI_INSTRUCTIONS,
        "criteria": criteria,
        "canonical_keys": list(keys),
        "old_label": old_label,
        "majority_label": majority_label,
        "label_count": label_count,
        "label_dist": label_dist,
        "entropy": 0.5,
        "human_tie": human_tie,
        "human_tie_keys": list(keys[:2]) if human_tie else [keys[0]],
    }


def synthetic_items(per_subset=2):
    result = {}
    for subset in benchlib.SUBSET_ORDER:
        result[subset] = [make_item(subset, f"{subset}-{index}") for index in range(per_subset)]
    return result


def make_job(item, permutation_index=0, ordered_keys=None, repeat_index=None, selection_rank=0):
    ordered_keys = list(ordered_keys or item["canonical_keys"])
    permutation_index = 0 if repeat_index is not None else permutation_index
    suffix = f"repeat:{repeat_index:02d}" if repeat_index is not None else f"perm:{permutation_index}"
    return {
        "job_id": f"{item['subset']}:{item['uid']}:{suffix}",
        "subset": item["subset"],
        "uid": item["uid"],
        "selection_rank": selection_rank,
        "permutation_index": permutation_index,
        "repeat_index": repeat_index,
        "ordered_keys": ordered_keys,
        "letter_map": benchlib.letter_map(ordered_keys),
        "reference": benchlib.make_reference(item),
    }


def response_bytes(probabilities, choice, confidence=0.5, usage=None):
    return json.dumps(
        {
            "model": "test-model",
            "answers": {
                "decision": {
                    "type": "choice",
                    "choice": choice,
                    "probabilities": probabilities,
                    "confidence": confidence,
                }
            },
            "usage": usage or {"input_tokens": 12, "output_tokens": 1},
        }
    ).encode("utf-8")


def prediction_for(job, probabilities=None, choice=None, validation_result="ok"):
    row = benchlib.prediction_base(job)
    row.update(
        {
            "timestamp": "2026-12-23T00:00:00Z",
            "latency_ms": 10.0,
            "http_status": 200,
            "validation_result": validation_result,
            "validation_detail": None if validation_result == "ok" else "invalid",
            "error": None if validation_result == "ok" else "invalid",
            "semantic_choice": None,
            "probabilities": None,
            "confidence": None,
            "max_probability": None,
            "usage": None,
        }
    )
    if validation_result == "ok":
        canonical = job["reference"]["canonical_keys"]
        probabilities = probabilities or {key: (0.8 if index == 0 else 0.2 / (len(canonical) - 1)) for index, key in enumerate(canonical)}
        choice = choice or max(probabilities, key=probabilities.get)
        row.update(
            {
                "semantic_choice": choice,
                "probabilities": probabilities,
                "confidence": 0.4,
                "max_probability": max(probabilities.values()),
                "usage": {"input_tokens": 12, "output_tokens": 1},
            }
        )
    return row


def write_synthetic_run(directory, suite, jobs, predictions, manifest_extra=None):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    manifest = {
        "schema_version": 1,
        "run_id": f"test-{suite}",
        "started_at": "2026-12-23T00:00:00Z",
        "finished_at": "2026-12-23T00:00:01Z",
        "git_sha": "abc123",
        "git_dirty": False,
        "dataset": {"revision": "rev"},
        "suite": suite,
        "seed": 42,
        "endpoint": "http://127.0.0.1:8082/v1/systemone",
        "model": "test-model",
        "template_version": benchlib.TEMPLATE_VERSION,
        "timeout_seconds": 30.0,
        "planned_count": len(jobs),
        "plan_sha256": benchlib.sha256_bytes(benchlib.serialize_plan(jobs)),
        "backend_build": "unknown",
        "quantization": "unknown",
        "sampling": "unknown",
    }
    manifest.update(manifest_extra or {})
    (directory / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (directory / "plan.jsonl").write_text(
        "".join(json.dumps(job, separators=(",", ":")) + "\n" for job in jobs), encoding="utf-8"
    )
    (directory / "predictions.jsonl").write_text(
        "".join(json.dumps(row, separators=(",", ":")) + "\n" for row in predictions), encoding="utf-8"
    )
    return directory


class DatasetMappingTests(unittest.TestCase):
    def test_nli_mapping_and_distribution_validation(self):
        for subset in ("snli", "mnli_m"):
            item = benchlib.validate_record(subset, nli_record())
            self.assertEqual(item["canonical_keys"], list(benchlib.NLI_KEYS))
            self.assertEqual(item["criteria"], benchlib.NLI_CRITERIA)
            self.assertEqual(item["old_label"], "entailment")
            self.assertEqual(item["majority_label"], "neutral")
            self.assertEqual(item["label_count"], {"entailment": 30, "neutral": 70, "contradiction": 0})
            self.assertEqual(item["label_dist"], {"entailment": 0.3, "neutral": 0.7, "contradiction": 0.0})
            self.assertEqual(item["state"], "Premise: A premise sentence.\nHypothesis: A hypothesis sentence.")
            self.assertEqual(item["instructions"], benchlib.NLI_INSTRUCTIONS)
            self.assertFalse(item["human_tie"])

    def test_alpha_mapping_and_tie_flag(self):
        item = benchlib.validate_record("alphanli", alpha_record())
        self.assertEqual(item["canonical_keys"], ["hyp1", "hyp2"])
        self.assertEqual(item["criteria"], {"hyp1": "First hypothesis.", "hyp2": "Second hypothesis."})
        self.assertEqual(item["old_label"], "hyp1")
        self.assertEqual(item["majority_label"], "hyp2")
        self.assertEqual(item["label_count"], {"hyp1": 97, "hyp2": 3})
        self.assertEqual(item["label_dist"], {"hyp1": 0.97, "hyp2": 0.03})
        self.assertEqual(item["state"], "First observation: First observation.\nSecond observation: Second observation.")
        self.assertEqual(item["instructions"], benchlib.ALPHA_INSTRUCTIONS)
        tied = benchlib.validate_record("snli", nli_record(counts=(50, 50, 0), dist=(0.5, 0.5, 0.0)))
        self.assertTrue(tied["human_tie"])

    def test_invalid_records_are_rejected(self):
        bad = nli_record(counts=(30, 60, 10))
        with self.assertRaises(benchlib.DataError):
            benchlib.validate_record("snli", bad)
        bad = nli_record(dist=(0.3, 0.6, 0.1))
        with self.assertRaises(benchlib.DataError):
            benchlib.validate_record("snli", bad)
        bad = alpha_record(old=3)
        with self.assertRaises(benchlib.DataError):
            benchlib.validate_record("alphanli", bad)

    def test_lock_and_expected_job_counts(self):
        lock, files = benchlib.load_lock()
        self.assertEqual(files["snli"]["records"], 1514)
        self.assertEqual(files["mnli_m"]["records"], 1599)
        self.assertEqual(files["alphanli"]["records"], 1532)
        self.assertEqual(
            lock["base_url"],
            "https://huggingface.co/datasets/earino/chaosnli/resolve/"
            "eb7cc18dbfa0f161d93a2b22c7856ca0faafcf2b/raw/",
        )
        counts = {"snli": 1514, "mnli_m": 1599, "alphanli": 1532}
        items = {
            subset: [
                {"uid": f"{subset}-{index}", "canonical_keys": list(
                    benchlib.ALPHA_KEYS if subset == "alphanli" else benchlib.NLI_KEYS
                )}
                for index in range(count)
            ]
            for subset, count in counts.items()
        }
        for suite, expected in benchlib.EXPECTED_JOB_COUNTS.items():
            self.assertEqual(benchlib.expected_job_count(items, suite), expected, suite)


class PlanTests(unittest.TestCase):
    def test_smoke_plan_is_deterministic_and_identity_first(self):
        items = synthetic_items(2)
        plan_a = benchlib.build_plan(items, "smoke", 42, "test-model")
        plan_b = benchlib.build_plan(items, "smoke", 43, "test-model")
        self.assertEqual(len(plan_a), 28)
        self.assertEqual(benchlib.serialize_plan(plan_a), benchlib.serialize_plan(benchlib.build_plan(items, "smoke", 42, "test-model")))
        self.assertNotEqual(benchlib.serialize_plan(plan_a), benchlib.serialize_plan(plan_b))
        for item in [entry for rows in items.values() for entry in rows]:
            jobs = [job for job in plan_a if job["subset"] == item["subset"] and job["uid"] == item["uid"]]
            self.assertEqual(len(jobs), 6 if item["subset"] != "alphanli" else 2)
            identity = next(job for job in jobs if job["permutation_index"] == 0)
            self.assertEqual(identity["ordered_keys"], item["canonical_keys"])
            self.assertEqual(len({tuple(job["ordered_keys"]) for job in jobs}), len(jobs))

    def test_repeat_plan_uses_identical_canonical_bytes_and_subset_of_standard(self):
        items = synthetic_items(12)
        standard = benchlib.build_plan(items, "standard", 42, "test-model")
        repeat_plan = benchlib.build_plan(items, "repeat", 42, "test-model")
        self.assertEqual(len(repeat_plan), 600)
        by_subset_standard = {
            subset: {job["uid"] for job in standard if job["subset"] == subset}
            for subset in benchlib.SUBSET_ORDER
        }
        by_subset_repeat = {
            subset: {job["uid"] for job in repeat_plan if job["subset"] == subset}
            for subset in benchlib.SUBSET_ORDER
        }
        for subset in benchlib.SUBSET_ORDER:
            self.assertTrue(by_subset_repeat[subset].issubset(by_subset_standard[subset]))
            self.assertEqual(len(by_subset_repeat[subset]), 10)
        item = synthetic_items(1)["snli"][0]
        jobs = [job for job in repeat_plan if job["subset"] == "snli" and job["uid"] == item["uid"]]
        self.assertEqual(len(jobs), 20)
        request_bytes = {benchlib.plan_request_bytes(job, item, "test-model") for job in jobs}
        self.assertEqual(len(request_bytes), 1)
        self.assertEqual(sorted(job["repeat_index"] for job in jobs), list(range(20)))


class ValidationAndExecutionTests(unittest.TestCase):
    def setUp(self):
        self.item = make_item("snli", "u")
        self.job = make_job(self.item, 0)
        self.probabilities = {"entailment": 0.8, "neutral": 0.1, "contradiction": 0.1}

    def test_response_validation_accepts_only_consistent_choices(self):
        good = benchlib.validate_prediction_response(
            self.job, 200, response_bytes(self.probabilities, "entailment", confidence=0.6)
        )
        self.assertEqual(good["validation_result"], "ok")
        self.assertEqual(good["probabilities"], self.probabilities)
        self.assertEqual(good["max_probability"], 0.8)
        self.assertEqual(good["confidence"], 0.6)
        self.assertEqual(good["usage"], {"input_tokens": 12, "output_tokens": 1})

        missing = {"entailment": 0.8, "neutral": 0.2}
        result = benchlib.validate_prediction_response(self.job, 200, response_bytes(missing, "entailment"))
        self.assertEqual(result["validation_result"], "missing_options")
        self.assertIsNone(result["probabilities"])

        extra = {**self.probabilities, "other": 0.0}
        result = benchlib.validate_prediction_response(self.job, 200, response_bytes(extra, "entailment"))
        self.assertEqual(result["validation_result"], "extra_options")

        sum_bad = {"entailment": 0.7, "neutral": 0.1, "contradiction": 0.1}
        result = benchlib.validate_prediction_response(self.job, 200, response_bytes(sum_bad, "entailment"))
        self.assertEqual(result["validation_result"], "invalid_probability_sum")

        wrong_choice = benchlib.validate_prediction_response(
            self.job, 200, response_bytes(self.probabilities, "neutral")
        )
        self.assertEqual(wrong_choice["validation_result"], "invalid_choice")

        negative = {"entailment": 1.1, "neutral": -0.1, "contradiction": 0.0}
        result = benchlib.validate_prediction_response(self.job, 200, response_bytes(negative, "entailment"))
        self.assertEqual(result["validation_result"], "invalid_probability")

        bad_confidence = benchlib.validate_prediction_response(
            self.job, 200, response_bytes(self.probabilities, "entailment", confidence=1.2)
        )
        self.assertEqual(bad_confidence["validation_result"], "invalid_confidence")

        bad_usage = benchlib.validate_prediction_response(
            self.job, 200, response_bytes(self.probabilities, "entailment", usage={"input_tokens": -1, "output_tokens": 1})
        )
        self.assertEqual(bad_usage["validation_result"], "invalid_usage")

        malformed = benchlib.validate_prediction_response(self.job, 200, b"{")
        self.assertEqual(malformed["validation_result"], "malformed_json")
        http_error = benchlib.validate_prediction_response(self.job, 502, b'{"error":"x"}')
        self.assertEqual(http_error["validation_result"], "http_error")
        timeout = benchlib.validate_prediction_response(
            self.job, None, None, failure_kind="timeout", failure_detail="timed out"
        )
        self.assertEqual(timeout["validation_result"], "timeout")

    def test_execute_jobs_preserves_failures_raw_captures_and_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            jobs = [self.job] + [
                make_job(self.item, index, [self.item["canonical_keys"][index % 3], self.item["canonical_keys"][(index + 1) % 3], self.item["canonical_keys"][(index + 2) % 3]])
                for index in range(1, 6)
            ]
            # Renumber the extra jobs to keep each job id unique.
            for index, job in enumerate(jobs):
                job["job_id"] = f"job-{index}"
            items_by_key = {("snli", "u"): self.item}
            outcomes = [
                {"status": 200, "response_body": response_bytes(self.probabilities, "entailment"), "elapsed_ms": 12.0, "failure_kind": None, "failure_detail": None, "details": None},
                {"status": None, "response_body": None, "elapsed_ms": 5000.0, "failure_kind": "timeout", "failure_detail": "timed out", "details": {"type": "timeout", "message": "timed out"}},
                {"status": 502, "response_body": b'{"error":"bad"}', "elapsed_ms": 4.0, "failure_kind": None, "failure_detail": None, "details": {"type": "http_error", "message": "Bad Gateway"}},
                {"status": 200, "response_body": b"{", "elapsed_ms": 5.0, "failure_kind": None, "failure_detail": None, "details": None},
                {"status": 200, "response_body": response_bytes({"entailment": 0.8, "neutral": 0.2}, "entailment"), "elapsed_ms": 6.0, "failure_kind": None, "failure_detail": None, "details": None},
                {"status": 200, "response_body": response_bytes({"entailment": 0.8, "neutral": 0.1, "contradiction": 0.1}, "neutral"), "elapsed_ms": 7.0, "failure_kind": None, "failure_detail": None, "details": None},
            ]
            calls = []

            def sender(endpoint, request_body, timeout):
                calls.append((endpoint, request_body, timeout))
                return copy.deepcopy(outcomes[len(calls) - 1])

            raw_path = tmp / "raw.jsonl.gz"
            pred_path = tmp / "predictions.jsonl"
            executed = run.execute_jobs(
                jobs, items_by_key, "http://example.invalid/v1/systemone", "test-model", 1.5,
                raw_path, pred_path, sender=sender, progress_every=0
            )
            self.assertEqual(executed, 6)
            self.assertEqual(len(calls), 6)
            raw_rows = list(benchlib.read_gzip_json_lines(raw_path))
            self.assertEqual(len(raw_rows), 6)
            self.assertEqual(base64.b64decode(raw_rows[0]["request_b64"]), benchlib.plan_request_bytes(jobs[0], self.item, "test-model"))
            self.assertEqual(base64.b64decode(raw_rows[0]["response_b64"]), outcomes[0]["response_body"])
            self.assertEqual(raw_rows[1]["error"]["type"], "timeout")
            self.assertEqual(raw_rows[2]["http_status"], 502)
            prediction_rows = benchlib.read_json_lines(pred_path)
            self.assertEqual(len(prediction_rows), 6)
            self.assertEqual(
                [row["validation_result"] for row in prediction_rows],
                ["ok", "timeout", "http_error", "malformed_json", "missing_options", "invalid_choice"],
            )
            self.assertIsNone(prediction_rows[1]["probabilities"])
            self.assertEqual(prediction_rows[0]["max_probability"], 0.8)
            self.assertEqual(prediction_rows[0]["confidence"], 0.5)

            # Resume skips all completed IDs and appends nothing.
            executed = run.execute_jobs(
                jobs, items_by_key, "http://example.invalid/v1/systemone", "test-model", 1.5,
                raw_path, pred_path, completed_ids={row["job_id"] for row in prediction_rows},
                sender=lambda *_: (_ for _ in ()).throw(AssertionError("sender must not be called")),
                progress_every=0,
            )
            self.assertEqual(executed, 0)
            self.assertEqual(len(list(benchlib.read_gzip_json_lines(raw_path))), 6)
            self.assertEqual(len(benchlib.read_json_lines(pred_path)), 6)

    def test_execute_jobs_supports_concurrency(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            jobs = []
            for index in range(6):
                job = make_job(self.item, index)
                job["job_id"] = f"concurrent-{index}"
                jobs.append(job)
            calls = []

            def sender(endpoint, request_body, timeout):
                calls.append(request_body)
                time.sleep(0.01)
                return {
                    "status": 200,
                    "response_body": response_bytes(self.probabilities, "entailment"),
                    "elapsed_ms": 10.0,
                    "failure_kind": None,
                    "failure_detail": None,
                    "details": None,
                }

            raw_path = tmp / "raw.jsonl.gz"
            pred_path = tmp / "predictions.jsonl"
            executed = run.execute_jobs(
                jobs,
                {("snli", "u"): self.item},
                "http://example.invalid/v1/systemone",
                "test-model",
                1.5,
                raw_path,
                pred_path,
                sender=sender,
                progress_every=0,
                concurrency=3,
            )
            self.assertEqual(executed, 6)
            self.assertEqual(len(calls), 6)
            self.assertEqual(len(list(benchlib.read_gzip_json_lines(raw_path))), 6)
            rows = benchlib.read_json_lines(pred_path)
            self.assertEqual(len(rows), 6)
            self.assertEqual({row["job_id"] for row in rows}, {job["job_id"] for job in jobs})
            self.assertTrue(all(row["validation_result"] == "ok" for row in rows))

    def test_cli_accepts_external_profile_label_and_concurrency(self):
        args = run.parse_args(
            [
                "--suite",
                "smoke",
                "--endpoint",
                "http://127.0.0.1:8083/v1/systemone",
                "--model",
                "h2o-lightning-4b",
                "--output",
                "out",
                "--prompt-profile",
                "h2o-lightning-4b",
                "--concurrency",
                "4",
            ]
        )
        self.assertEqual(args.prompt_profile, "h2o-lightning-4b")
        self.assertEqual(args.concurrency, 4)

    def test_loadtest_helpers(self):
        self.assertEqual(loadtest.parse_concurrency("1,2,4,2"), [1, 2, 4])
        records = [
            {"valid": True, "latency_ms": 10.0, "usage": {"input_tokens": 5, "output_tokens": 1}},
            {"valid": True, "latency_ms": 20.0, "usage": {"input_tokens": 5, "output_tokens": 1}},
            {"valid": False, "latency_ms": 5.0, "usage": None, "error": "HTTP status 502"},
        ]
        summary = loadtest.summarize_level(2, records, 1.0)
        self.assertEqual(summary["requests"], 3)
        self.assertEqual(summary["valid"], 2)
        self.assertEqual(summary["failures"], 1)
        self.assertAlmostEqual(summary["latency_ms"]["mean"], 15.0)
        self.assertAlmostEqual(summary["latency_ms"]["p50"], 15.0)
        self.assertEqual(summary["tokens"]["total_tokens"], 12)
        self.assertEqual(summary["errors"], ["HTTP status 502"])

    def test_manifest_compatibility(self):
        args = SimpleNamespace(
            suite="smoke", seed=42, endpoint="http://user:secret@127.0.0.1:8082/v1/systemone?x=1",
            model="m", timeout=30.0, run_id="r", template_version=benchlib.TEMPLATE_VERSION,
            backend_build="unknown", quantization="unknown", sampling="unknown", prompt_profile="cole-v1",
        )
        lock, files = benchlib.load_lock()
        plan_bytes = b"{}\n"
        manifest = run.make_manifest(args, plan_bytes, 1, lock, files)
        self.assertEqual(manifest["endpoint"], "http://127.0.0.1:8082/v1/systemone")
        self.assertEqual(manifest["prompt_profile"], "cole-v1")
        run.check_resume_compatibility(manifest, copy.deepcopy(manifest))
        changed = copy.deepcopy(manifest)
        changed["seed"] = 43
        with self.assertRaises(benchlib.ManifestError):
            run.check_resume_compatibility(changed, manifest)
        changed = copy.deepcopy(manifest)
        changed["prompt_profile"] = "r2d2-v1"
        with self.assertRaises(benchlib.ManifestError):
            run.check_resume_compatibility(changed, manifest)

    def test_run_benchmark_resume_end_to_end_with_synthetic_data(self):
        items = synthetic_items(2)
        items_by_key = {
            (item["subset"], item["uid"]): item
            for rows in items.values()
            for item in rows
        }
        response_cache = {}

        def sender(endpoint, request_body, timeout):
            response_cache[request_body] = response_cache.get(request_body, 0) + 1
            request = json.loads(request_body.decode("utf-8"))
            criteria = request["questions"]["decision"]["criteria"]
            keys = list(criteria)
            probabilities = {key: 1.0 / len(keys) for key in keys}
            body = response_bytes(probabilities, keys[0], confidence=0.0, usage={"input_tokens": 5, "output_tokens": 1})
            return {"status": 200, "response_body": body, "elapsed_ms": 1.0, "failure_kind": None, "failure_detail": None, "details": None}

        args = SimpleNamespace(
            suite="smoke", seed=42, endpoint="http://127.0.0.1:8082/v1/systemone", model="test-model",
            output="", timeout=30.0, resume=False, run_id="test-smoke", template_version=benchlib.TEMPLATE_VERSION,
            backend_build="unknown", quantization="unknown", sampling="unknown",
        )
        with tempfile.TemporaryDirectory() as tmp:
            args.output = str(Path(tmp) / "out")
            with mock.patch.object(run, "validate_datasets", return_value=items):
                result = run.run_benchmark(args, sender=sender, progress_every=0)
                self.assertEqual(result["executed"], 28)
                self.assertEqual(len(response_cache), 28)
                self.assertEqual(len(benchlib.read_json_lines(Path(args.output) / "predictions.jsonl")), 28)
                self.assertTrue((Path(args.output) / "plan.jsonl").exists())
                manifest = json.loads((Path(args.output) / "manifest.json").read_text())
                self.assertEqual(manifest["planned_count"], 28)
                self.assertEqual(manifest["prompt_profile"], "r2d2-v1")
                self.assertIn("raw_capture", manifest)
                summary = evaluate.evaluate_directory(args.output)
                self.assertEqual(summary["overall"]["counts"]["valid_predictions"], 28)

                args.resume = True
                responses_before = len(response_cache)
                result = run.run_benchmark(args, sender=lambda *_: (_ for _ in ()).throw(AssertionError("must skip")), progress_every=0)
                self.assertEqual(result["executed"], 0)
                self.assertEqual(len(response_cache), responses_before)

                args.resume = False
                with self.assertRaises(SystemExit):
                    run.run_benchmark(args, sender=sender, progress_every=0)


class MetricAndEvaluationTests(unittest.TestCase):
    def test_jsd_extremes(self):
        self.assertEqual(benchlib.jsd_bits({"a": 1.0, "b": 0.0}, {"a": 1.0, "b": 0.0}), 0.0)
        self.assertAlmostEqual(benchlib.jsd_bits({"a": 1.0, "b": 0.0}, {"a": 0.0, "b": 1.0}), 1.0, places=12)

    def test_weighted_metrics_bins_ties_and_tie_handling(self):
        sample1 = {
            "probabilities": {"a": 0.8, "b": 0.2},
            "choice": "a",
            "reference": {"old_label": "a", "majority_label": "a", "label_dist": {"a": 0.7, "b": 0.3}, "human_tie": False},
            "confidence": 0.6,
            "weight": 1.0,
        }
        sample2 = {
            "probabilities": {"a": 0.4, "b": 0.6},
            "choice": "b",
            "reference": {"old_label": "b", "majority_label": "a", "label_dist": {"a": 0.5, "b": 0.5}, "human_tie": True},
            "confidence": 0.9,
            "weight": 1.0,
        }
        metrics = benchlib.compute_metrics([sample1, sample2])
        self.assertAlmostEqual(metrics["accuracy_old_label"], 1.0)
        self.assertAlmostEqual(metrics["accuracy_majority_label"], 0.5)
        self.assertAlmostEqual(metrics["accuracy_majority_label_non_tied"], 1.0)
        self.assertAlmostEqual(metrics["brier_old_label"], (0.08 + 0.32) / 2.0)
        self.assertAlmostEqual(metrics["nll_old_label"], (-math.log(0.8) - math.log(0.6)) / 2.0)
        self.assertAlmostEqual(metrics["ece"]["value"], 0.3)
        nonempty = [row for row in metrics["ece"]["bins"] if row["count"]]
        self.assertEqual(len(nonempty), 2)
        self.assertEqual(nonempty[0]["mean_predicted_probability"], 0.6)
        self.assertEqual(nonempty[0]["empirical_accuracy"], 1.0)
        self.assertEqual(nonempty[1]["mean_predicted_probability"], 0.8)
        self.assertAlmostEqual(metrics["mean_reported_confidence"], 0.75)
        self.assertAlmostEqual(metrics["mean_max_probability"], 0.7)
        self.assertIsNotNone(metrics["jsd_label_dist_mean"])
        self.assertLessEqual(metrics["jsd_label_dist_max"], 1.0)
        self.assertEqual(benchlib.argmax_choice({"a": 0.5, "b": 0.5}, ["a", "b"]), ("a", True))
        self.assertEqual(benchlib.percentile([1.0, 2.0, 3.0, 4.0], 0.5), 2.5)

    def test_identical_distributions_have_zero_jsd_and_zero_flips(self):
        item = make_item("snli", "stable")
        jobs = [make_job(item, index) for index in range(6)]
        probs = {"entailment": 0.8, "neutral": 0.1, "contradiction": 0.1}
        predictions = [prediction_for(job, probs, "entailment") for job in jobs]
        with tempfile.TemporaryDirectory() as tmp:
            directory = write_synthetic_run(tmp, "smoke", jobs, predictions)
            summary = evaluate.evaluate_directory(directory)
            items = benchlib.read_json_lines(directory / "items.jsonl")
            self.assertEqual(len(items), 1)
            self.assertTrue(items[0]["complete"])
            self.assertFalse(items[0]["winner_changed"])
            self.assertEqual(items[0]["pairwise_jsd_mean"], 0.0)
            self.assertEqual(items[0]["pairwise_jsd_max"], 0.0)
            self.assertEqual(summary["overall"]["order_sensitivity"]["flip_rate"], 0.0)
            self.assertEqual(summary["overall"]["order_sensitivity"]["pairwise_jsd_mean"], 0.0)
            report = (directory / "report.md").read_text(encoding="utf-8")
            items_text = (directory / "items.jsonl").read_text(encoding="utf-8")
            self.assertNotIn("SECRET SOURCE TEXT", report)
            self.assertNotIn("SECRET SOURCE TEXT", items_text)

    def test_failures_missing_rows_and_flip_metrics(self):
        item = make_item("alphanli", "flip", old_label="hyp1", majority_label="hyp2")
        jobs = [make_job(item, 0), make_job(item, 1)]
        # One permutation has a different winner; handle missing and invalid in another item.
        item2 = make_item("alphanli", "partial")
        jobs.append(make_job(item2, 0))
        predictions = [
            prediction_for(jobs[0], {"hyp1": 0.9, "hyp2": 0.1}, "hyp1"),
            prediction_for(jobs[1], {"hyp1": 0.1, "hyp2": 0.9}, "hyp2"),
            prediction_for(jobs[2], validation_result="http_error"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            directory = write_synthetic_run(tmp, "smoke", jobs, predictions)
            summary = evaluate.evaluate_directory(directory)
            items = benchlib.read_json_lines(directory / "items.jsonl")
            stable_item = next(row for row in items if row["uid"] == "flip")
            partial_item = next(row for row in items if row["uid"] == "partial")
            self.assertTrue(stable_item["complete"])
            self.assertTrue(stable_item["winner_changed"])
            self.assertEqual(stable_item["win_counts"], {"hyp1": 1, "hyp2": 1})
            self.assertFalse(partial_item["complete"])
            counts = summary["overall"]["counts"]
            self.assertEqual(counts["planned_jobs"], 3)
            self.assertEqual(counts["valid_predictions"], 2)
            self.assertEqual(counts["invalid_predictions"], 1)
            self.assertEqual(counts["failure_rate"], 1.0 / 3.0)
            self.assertEqual(summary["overall"]["order_sensitivity"]["flip_rate"], 1.0)
            self.assertGreater(summary["overall"]["order_sensitivity"]["pairwise_jsd_mean"], 0.0)

    def test_compare_runs_reports_paired_changes_bootstrap_and_plan_mismatch(self):
        items = synthetic_items(1)
        items["snli"][0]["old_label"] = "neutral"
        items["snli"][0]["majority_label"] = "entailment"
        items["snli"].append(make_item("snli", "snli-1", old_label="entailment", majority_label="entailment"))
        items["snli"][0]["uid"] = "snli-0"
        items["snli"][1]["uid"] = "snli-1"
        jobs = benchlib.build_plan(items, "repeat", 42, "test-model")
        predictions_a = []
        predictions_b = []
        for job in jobs:
            keys = job["reference"]["canonical_keys"]
            old_label = job["reference"]["old_label"]
            majority_label = job["reference"]["majority_label"]
            choice_a = old_label
            choice_b = choice_a
            if job["subset"] == "snli" and job["uid"] == "snli-0":
                choice_b = majority_label
            elif job["subset"] == "snli" and job["uid"] == "snli-1" and job["repeat_index"] % 2 == 1:
                choice_b = next(key for key in keys if key != old_label)
            for choice, destination in ((choice_a, predictions_a), (choice_b, predictions_b)):
                probabilities = {
                    key: (0.8 if key == choice else 0.2 / (len(keys) - 1)) for key in keys
                }
                destination.append(prediction_for(job, probabilities, choice))
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            directory_a = write_synthetic_run(
                tmp / "a", "repeat", jobs, predictions_a,
                manifest_extra={"run_id": "run-a", "prompt_profile": "r2d2-v1"},
            )
            directory_b = write_synthetic_run(
                tmp / "b", "repeat", jobs, predictions_b,
                manifest_extra={"run_id": "run-b", "prompt_profile": "cole-v1"},
            )
            output = tmp / "comparison"
            comparison = compare.compare_directories(
                directory_a, directory_b, output_dir=output, bootstrap_samples=100, bootstrap_seed=7
            )
            self.assertTrue(comparison["compatibility"]["plan"]["identical"])
            self.assertEqual(comparison["a"]["prompt_profile"], "r2d2-v1")
            self.assertEqual(comparison["b"]["prompt_profile"], "cole-v1")
            overall = comparison["scopes"]["overall"]
            paired = overall["paired_accuracy"]
            self.assertEqual(paired["paired_items"], 4)
            self.assertAlmostEqual(paired["accuracy_old_label"]["delta_b_minus_a"], -1.0 / 4.0)
            self.assertAlmostEqual(paired["accuracy_majority_label"]["delta_b_minus_a"], 1.0 / 4.0)
            self.assertEqual(paired["corrected_regressed"]["old_label"]["regressed"], 1)
            self.assertEqual(paired["corrected_regressed"]["old_label"]["corrected"], 0)
            self.assertEqual(paired["corrected_regressed"]["majority_label"]["corrected"], 1)
            self.assertEqual(paired["corrected_regressed"]["majority_label"]["regressed"], 0)
            self.assertIsNotNone(paired["accuracy_old_label"]["bootstrap"]["ci95_low"])
            self.assertAlmostEqual(overall["paired_flip"]["delta_b_minus_a"], 1.0 / 4.0)
            self.assertIsNotNone(overall["paired_flip"]["bootstrap"]["ci95_low"])
            self.assertIn("winner_frequency_by_displayed_position", overall["stability"])
            self.assertIn("mean_probability_old_label_by_position", overall["stability"])
            self.assertIn("Paired canonical accuracy", (output / "report.md").read_text(encoding="utf-8"))
            self.assertIn(
                "Winner frequency by displayed position",
                (output / "report.md").read_text(encoding="utf-8"),
            )
            self.assertIn("Flags: regressions", (output / "report.md").read_text(encoding="utf-8"))
            self.assertTrue((output / "comparison.json").exists())

            plan_path = directory_b / "plan.jsonl"
            plan_rows = benchlib.read_json_lines(plan_path)
            plan_rows[0]["ordered_keys"] = list(reversed(plan_rows[0]["ordered_keys"]))
            plan_path.write_text(
                "".join(json.dumps(row, separators=(",", ":")) + "\n" for row in plan_rows),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                compare.compare_runs(directory_a, directory_b, bootstrap_samples=10, bootstrap_seed=1)

    def test_mean_probability_argmax_and_high_confidence_errors(self):
        item = make_item("snli", "err", old_label="entailment", majority_label="entailment")
        jobs = [make_job(item, index) for index in range(6)]
        predictions = []
        for index, job in enumerate(jobs):
            if index % 2 == 0:
                probs = {"entailment": 0.2, "neutral": 0.7, "contradiction": 0.1}
                choice = "neutral"
            else:
                probs = {"entailment": 0.7, "neutral": 0.2, "contradiction": 0.1}
                choice = "entailment"
            predictions.append(prediction_for(job, probs, choice))
        with tempfile.TemporaryDirectory() as tmp:
            directory = write_synthetic_run(tmp, "smoke", jobs, predictions)
            summary = evaluate.evaluate_directory(directory)
            overall = summary["overall"]
            self.assertAlmostEqual(overall["canonical"]["accuracy_old_label"], 0.0)
            self.assertEqual(overall["mean_probability_argmax"]["tie_count"], 1)
            self.assertEqual(overall["mean_probability_argmax"]["accuracy_old_label"], 1.0)
            self.assertGreater(overall["order_sensitivity"]["flip_rate"], 0.0)
            report = (directory / "report.md").read_text(encoding="utf-8")
            self.assertIn("Highest-confidence canonical errors", report)
            self.assertIn("`err`", report)
            self.assertIn("20 most unstable UIDs", report)


if __name__ == "__main__":
    unittest.main()
