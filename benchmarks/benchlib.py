"""Shared helpers for the ChaosNLI System One benchmark (Python stdlib only)."""

from __future__ import annotations

import base64
import gzip
import hashlib
import itertools
import json
import math
import os
import random
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent
ROOT = BENCH_DIR.parent
LOCK_PATH = BENCH_DIR / "datasets.lock.json"
DATA_DIR = BENCH_DIR / "data"
TEMPLATE_VERSION = "systemone-choice-v1"
SCHEMA_VERSION = 1
SUBSET_ORDER = ("snli", "mnli_m", "alphanli")

NLI_KEYS = ("entailment", "neutral", "contradiction")
NLI_CRITERIA = {
    "entailment": "The hypothesis must be true given the premise.",
    "neutral": "The premise does not establish whether the hypothesis is true or false.",
    "contradiction": "The hypothesis must be false given the premise.",
}
NLI_LABELS = {"e": "entailment", "n": "neutral", "c": "contradiction"}
ALPHA_KEYS = ("hyp1", "hyp2")
ALPHA_LABELS = {1: "hyp1", 2: "hyp2", "1": "hyp1", "2": "hyp2"}
NLI_INSTRUCTIONS = "Given the premise, how does the hypothesis relate to it?"
ALPHA_INSTRUCTIONS = "Which hypothesis best explains the transition between the two observations?"

SUITE_ITEMS = {"smoke": 2, "standard": 100, "full": None, "repeat": 10}
SUITE_MODE = {"smoke": "permutations", "standard": "permutations", "full": "permutations", "repeat": "repeat"}
REPEATS_PER_ITEM = 20
EXPECTED_JOB_COUNTS = {"smoke": 28, "standard": 1400, "full": 21742, "repeat": 600}

VALIDATION_RESULTS = {
    "ok",
    "missing",
    "timeout",
    "transport_error",
    "http_error",
    "malformed_json",
    "invalid_response",
    "missing_options",
    "extra_options",
    "missing_and_extra_options",
    "invalid_probability",
    "invalid_probability_sum",
    "invalid_choice",
    "invalid_confidence",
    "invalid_usage",
}


class DataError(RuntimeError):
    """Dataset preparation or validation failure."""


class ManifestError(RuntimeError):
    """Incompatible or invalid benchmark manifest."""


def utc_now():
    return datetime.now(timezone.utc)


def iso_utc(moment=None):
    return (moment or utc_now()).isoformat().replace("+00:00", "Z")


def parse_iso_utc(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_lock(path=LOCK_PATH):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema_version") != 1:
        raise DataError("Unsupported dataset lock schema version")
    files = {}
    for entry in data["files"]:
        subset = entry["subset"]
        if subset not in SUBSET_ORDER or subset in files:
            raise DataError(f"Unexpected or duplicate subset in lock: {subset}")
        files[subset] = entry
    if set(files) != set(SUBSET_ORDER):
        raise DataError("Dataset lock does not list all expected subsets")
    return data, files


def data_path(filename, data_dir=DATA_DIR):
    return Path(data_dir) / filename


def download_file(url, destination, timeout=120):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=destination.name + ".", dir=destination.parent)
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "r2d2-chaosnli-benchmark/1"})
        with urllib.request.urlopen(request, timeout=timeout) as response, temp_path.open("wb") as handle:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                handle.write(chunk)
        temp_path.replace(destination)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def prepare_datasets(data_dir=DATA_DIR, lock_path=LOCK_PATH, download=True):
    lock, files = load_lock(lock_path)
    data_dir = Path(data_dir)
    for subset in SUBSET_ORDER:
        entry = files[subset]
        path = data_dir / entry["filename"]
        if path.exists():
            actual = sha256_file(path)
            if actual != entry["sha256"]:
                raise DataError(
                    f"Checksum mismatch for cached {path}: expected {entry['sha256']}, got {actual}"
                )
        elif download:
            url = lock["base_url"] + entry["filename"]
            download_file(url, path)
            actual = sha256_file(path)
            if actual != entry["sha256"]:
                path.unlink(missing_ok=True)
                raise DataError(
                    f"Checksum mismatch for downloaded {path}: expected {entry['sha256']}, got {actual}"
                )
        else:
            raise DataError(f"Missing dataset {path}; run benchmarks/prepare.py first")
    return validate_datasets(data_dir, lock_path)


def _require_string(value, field, subset, uid):
    if not isinstance(value, str):
        raise DataError(f"{subset}/{uid}: {field} is not a string")
    return value


def _validate_distribution(label_count, label_dist, class_count, subset, uid):
    if not isinstance(label_count, list) or len(label_count) != class_count:
        raise DataError(f"{subset}/{uid}: invalid label_count")
    if not isinstance(label_dist, list) or len(label_dist) != class_count:
        raise DataError(f"{subset}/{uid}: invalid label_dist")
    for index, (count, probability) in enumerate(zip(label_count, label_dist)):
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise DataError(f"{subset}/{uid}: invalid label_count[{index}]")
        if not isinstance(probability, (int, float)) or isinstance(probability, bool):
            raise DataError(f"{subset}/{uid}: invalid label_dist[{index}]")
        if not math.isfinite(probability) or probability < 0 or probability > 1:
            raise DataError(f"{subset}/{uid}: label_dist[{index}] out of range")
        if not math.isclose(count / 100.0, probability, rel_tol=0, abs_tol=1e-9):
            raise DataError(f"{subset}/{uid}: label_count/label_dist mismatch at index {index}")
    if sum(label_count) != 100:
        raise DataError(f"{subset}/{uid}: label_count does not sum to 100")
    if not math.isclose(sum(label_dist), 1.0, rel_tol=0, abs_tol=1e-9):
        raise DataError(f"{subset}/{uid}: label_dist does not sum to 1")


def validate_record(subset, record):
    if not isinstance(record, dict):
        raise DataError(f"{subset}: record is not an object")
    uid = record.get("uid")
    if not isinstance(uid, str) or not uid:
        raise DataError(f"{subset}: invalid uid")
    example = record.get("example")
    if not isinstance(example, dict):
        raise DataError(f"{subset}/{uid}: missing example")
    if example.get("uid") != uid:
        raise DataError(f"{subset}/{uid}: example uid mismatch")
    entropy = record.get("entropy")
    if not isinstance(entropy, (int, float)) or isinstance(entropy, bool) or not math.isfinite(entropy):
        raise DataError(f"{subset}/{uid}: invalid entropy")
    if subset in ("snli", "mnli_m"):
        label_map = NLI_LABELS
        keys = NLI_KEYS
        old_raw = record.get("old_label")
        majority_raw = record.get("majority_label")
        if old_raw not in label_map or majority_raw not in label_map:
            raise DataError(f"{subset}/{uid}: invalid NLI labels")
        state = (
            f"Premise: {_require_string(example.get('premise'), 'premise', subset, uid)}\n"
            f"Hypothesis: {_require_string(example.get('hypothesis'), 'hypothesis', subset, uid)}"
        )
        instructions = NLI_INSTRUCTIONS
        criteria = {key: NLI_CRITERIA[key] for key in keys}
        old_label = label_map[old_raw]
        majority_label = label_map[majority_raw]
    else:
        keys = ALPHA_KEYS
        old_raw = record.get("old_label")
        majority_raw = record.get("majority_label")
        if old_raw not in ALPHA_LABELS or majority_raw not in ALPHA_LABELS:
            raise DataError(f"{subset}/{uid}: invalid αNLI labels")
        obs1 = _require_string(example.get("obs1"), "obs1", subset, uid)
        obs2 = _require_string(example.get("obs2"), "obs2", subset, uid)
        hyp1 = _require_string(example.get("hyp1"), "hyp1", subset, uid)
        hyp2 = _require_string(example.get("hyp2"), "hyp2", subset, uid)
        state = f"First observation: {obs1}\nSecond observation: {obs2}"
        instructions = ALPHA_INSTRUCTIONS
        criteria = {"hyp1": hyp1, "hyp2": hyp2}
        old_label = ALPHA_LABELS[old_raw]
        majority_label = ALPHA_LABELS[majority_raw]

    label_count = record.get("label_count")
    label_dist = record.get("label_dist")
    _validate_distribution(label_count, label_dist, len(keys), subset, uid)
    counts = {key: int(count) for key, count in zip(keys, label_count)}
    distribution = {key: float(probability) for key, probability in zip(keys, label_dist)}
    max_count = max(counts.values())
    tied_keys = [key for key in keys if counts[key] == max_count]
    item = {
        "subset": subset,
        "uid": uid,
        "state": state,
        "instructions": instructions,
        "criteria": criteria,
        "canonical_keys": list(keys),
        "old_label": old_label,
        "majority_label": majority_label,
        "label_count": counts,
        "label_dist": distribution,
        "entropy": float(entropy),
        "human_tie": len(tied_keys) > 1,
        "human_tie_keys": tied_keys,
    }
    return item


def validate_datasets(data_dir=DATA_DIR, lock_path=LOCK_PATH):
    lock, files = load_lock(lock_path)
    data_dir = Path(data_dir)
    items_by_subset = {}
    for subset in SUBSET_ORDER:
        entry = files[subset]
        path = data_dir / entry["filename"]
        if not path.exists():
            raise DataError(f"Missing dataset {path}; run benchmarks/prepare.py first")
        actual = sha256_file(path)
        if actual != entry["sha256"]:
            raise DataError(f"Checksum mismatch for {path}: expected {entry['sha256']}, got {actual}")
        records = []
        seen = set()
        with path.open(encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as error:
                    raise DataError(f"{subset}:{line_number}: invalid JSON: {error}") from error
                item = validate_record(subset, record)
                if item["uid"] in seen:
                    raise DataError(f"{subset}: duplicate uid {item['uid']!r}")
                seen.add(item["uid"])
                records.append(item)
        if len(records) != entry["records"]:
            raise DataError(
                f"{subset}: expected {entry['records']} records, found {len(records)}"
            )
        items_by_subset[subset] = records
    total = sum(len(rows) for rows in items_by_subset.values())
    expected = sum(files[subset]["records"] for subset in SUBSET_ORDER)
    if total != expected:
        raise DataError("Dataset record total mismatch")
    return items_by_subset


def selection_key(seed, subset, uid):
    return hashlib.sha256(f"{seed}:{subset}:{uid}".encode("utf-8")).hexdigest()


def select_items(items, seed, subset, limit):
    ranked = sorted(items, key=lambda item: (selection_key(seed, subset, item["uid"]), item["uid"]))
    if limit is not None:
        ranked = ranked[:limit]
    return ranked


def letter_map(ordered_keys):
    return {chr(ord("A") + index): key for index, key in enumerate(ordered_keys)}


def canonical_request(item, ordered_keys, model):
    criteria = {key: item["criteria"][key] for key in ordered_keys}
    return {
        "model": model,
        "state": item["state"],
        "questions": {
            "decision": {
                "type": "choice",
                "instructions": item["instructions"],
                "criteria": criteria,
            }
        },
    }


def request_bytes(request_object):
    return json.dumps(request_object, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def plan_request_bytes(job, item, model):
    return request_bytes(canonical_request(item, job["ordered_keys"], model))


def make_reference(item):
    return {
        "canonical_keys": list(item["canonical_keys"]),
        "old_label": item["old_label"],
        "majority_label": item["majority_label"],
        "label_count": dict(item["label_count"]),
        "label_dist": dict(item["label_dist"]),
        "entropy": item["entropy"],
        "human_tie": item["human_tie"],
    }


def build_plan(items_by_subset, suite, seed, model):
    if suite not in SUITE_ITEMS:
        raise ValueError(f"Unknown suite: {suite}")
    mode = SUITE_MODE[suite]
    jobs = []
    for subset in SUBSET_ORDER:
        selected = select_items(items_by_subset[subset], seed, subset, SUITE_ITEMS[suite])
        for rank, item in enumerate(selected):
            keys = list(item["canonical_keys"])
            reference = make_reference(item)
            if mode == "repeat":
                ordered_keys = keys
                mapping = letter_map(ordered_keys)
                for repeat_index in range(REPEATS_PER_ITEM):
                    jobs.append(
                        {
                            "job_id": f"{subset}:{item['uid']}:repeat:{repeat_index:02d}",
                            "subset": subset,
                            "uid": item["uid"],
                            "selection_rank": rank,
                            "permutation_index": 0,
                            "repeat_index": repeat_index,
                            "ordered_keys": ordered_keys,
                            "letter_map": mapping,
                            "reference": reference,
                        }
                    )
            else:
                for permutation_index, order in enumerate(itertools.permutations(keys)):
                    ordered_keys = list(order)
                    jobs.append(
                        {
                            "job_id": f"{subset}:{item['uid']}:perm:{permutation_index}",
                            "subset": subset,
                            "uid": item["uid"],
                            "selection_rank": rank,
                            "permutation_index": permutation_index,
                            "repeat_index": None,
                            "ordered_keys": ordered_keys,
                            "letter_map": letter_map(ordered_keys),
                            "reference": reference,
                        }
                    )
    random.Random(seed).shuffle(jobs)
    return jobs


def serialize_plan(jobs):
    return ("".join(json.dumps(job, ensure_ascii=False, separators=(",", ":")) + "\n" for job in jobs)).encode(
        "utf-8"
    )


def load_plan(path):
    jobs = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                jobs.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {error}") from error
    return jobs


def expected_job_count(items_by_subset, suite, seed=42):
    mode = SUITE_MODE[suite]
    total = 0
    for subset in SUBSET_ORDER:
        count = len(select_items(items_by_subset[subset], seed, subset, SUITE_ITEMS[suite]))
        if mode == "repeat":
            total += count * REPEATS_PER_ITEM
        else:
            arity = len(items_by_subset[subset][0]["canonical_keys"]) if items_by_subset[subset] else 0
            total += count * math.factorial(arity)
    return total


def _numeric(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_prediction_response(job, status, response_bytes, failure_kind=None, failure_detail=None):
    """Validate one HTTP outcome and return the result fields for a prediction row."""
    result = {
        "semantic_choice": None,
        "probabilities": None,
        "confidence": None,
        "max_probability": None,
        "usage": None,
        "validation_result": None,
        "validation_detail": None,
    }

    def fail(kind, detail):
        result["validation_result"] = kind
        result["validation_detail"] = detail
        return result

    if failure_kind is not None:
        return fail(failure_kind, failure_detail or failure_kind)
    if status is None:
        return fail("transport_error", "no HTTP status")
    if not (200 <= status < 300):
        return fail("http_error", f"HTTP status {status}")
    try:
        payload = json.loads(response_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        return fail("malformed_json", str(error))
    if not isinstance(payload, dict):
        return fail("invalid_response", "response is not a JSON object")
    answers = payload.get("answers")
    if not isinstance(answers, dict) or set(answers) != {"decision"}:
        return fail("invalid_response", "answers must contain exactly the 'decision' key")
    answer = answers["decision"]
    if not isinstance(answer, dict) or answer.get("type") != "choice":
        return fail("invalid_response", "answer is not a choice")
    probabilities = answer.get("probabilities")
    if not isinstance(probabilities, dict):
        return fail("invalid_response", "probabilities is not an object")
    canonical_keys = job["reference"]["canonical_keys"]
    expected = set(canonical_keys)
    actual = set(probabilities)
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing and extra:
        return fail("missing_and_extra_options", f"missing={missing} extra={extra}")
    if missing:
        return fail("missing_options", f"missing={missing}")
    if extra:
        return fail("extra_options", f"extra={extra}")
    canonical_probabilities = {}
    for key in canonical_keys:
        value = probabilities[key]
        if not _numeric(value) or not (0.0 <= float(value) <= 1.0):
            return fail("invalid_probability", f"invalid probability for {key}")
        canonical_probabilities[key] = float(value)
    probability_sum = sum(canonical_probabilities.values())
    if not math.isfinite(probability_sum) or abs(probability_sum - 1.0) > 1e-6:
        return fail("invalid_probability_sum", f"sum={probability_sum!r}")
    choice = answer.get("choice")
    if not isinstance(choice, str) or choice not in expected:
        return fail("invalid_choice", f"choice={choice!r}")
    max_probability = max(canonical_probabilities.values())
    if canonical_probabilities[choice] != max_probability:
        return fail("invalid_choice", f"choice {choice!r} is not an argmax")
    confidence = answer.get("confidence")
    if not _numeric(confidence) or not (0.0 <= float(confidence) <= 1.0):
        return fail("invalid_confidence", f"confidence={confidence!r}")
    usage = payload.get("usage")
    if not isinstance(usage, dict):
        return fail("invalid_usage", "usage is not an object")
    input_tokens = usage.get("input_tokens")
    output_tokens = usage.get("output_tokens")
    if (
        not isinstance(input_tokens, int)
        or isinstance(input_tokens, bool)
        or input_tokens < 0
        or not isinstance(output_tokens, int)
        or isinstance(output_tokens, bool)
        or output_tokens < 0
    ):
        return fail("invalid_usage", "invalid input_tokens/output_tokens")
    result.update(
        {
            "semantic_choice": choice,
            "probabilities": canonical_probabilities,
            "confidence": float(confidence),
            "max_probability": max_probability,
            "usage": {"input_tokens": input_tokens, "output_tokens": output_tokens},
            "validation_result": "ok",
            "validation_detail": None,
        }
    )
    return result


def prediction_base(job):
    return {
        "job_id": job["job_id"],
        "subset": job["subset"],
        "uid": job["uid"],
        "selection_rank": job["selection_rank"],
        "permutation_index": job["permutation_index"],
        "repeat_index": job["repeat_index"],
        "ordered_keys": job["ordered_keys"],
        "letter_map": job["letter_map"],
        "reference": job["reference"],
    }


def prediction_row(job, status, response_bytes, latency_ms, timestamp, failure_kind=None, failure_detail=None):
    row = prediction_base(job)
    row.update(
        {
            "timestamp": timestamp,
            "latency_ms": latency_ms,
            "http_status": status,
            "validation_detail": None,
            "error": None,
        }
    )
    outcome = validate_prediction_response(
        job, status, response_bytes, failure_kind=failure_kind, failure_detail=failure_detail
    )
    row.update(outcome)
    if outcome["validation_result"] != "ok":
        row["error"] = outcome["validation_detail"]
    return row


def missing_prediction_row(job):
    row = prediction_base(job)
    row.update(
        {
            "timestamp": None,
            "latency_ms": None,
            "http_status": None,
            "validation_result": "missing",
            "validation_detail": "no captured prediction for planned job",
            "error": "missing",
            "semantic_choice": None,
            "probabilities": None,
            "confidence": None,
            "max_probability": None,
            "usage": None,
        }
    )
    return row


def raw_row(job_id, timestamp, elapsed_ms, status, request_body, response_body, error=None):
    return {
        "job_id": job_id,
        "timestamp": timestamp,
        "elapsed_ms": elapsed_ms,
        "http_status": status,
        "request_b64": base64.b64encode(request_body).decode("ascii"),
        "response_b64": base64.b64encode(response_body).decode("ascii") if response_body is not None else None,
        "error": error,
    }


def append_gzip_json_line(path, row):
    line = json.dumps(row, ensure_ascii=False, separators=(",", ":")).encode("utf-8") + b"\n"
    with Path(path).open("ab") as handle:
        handle.write(gzip.compress(line, mtime=0))
        handle.flush()


def read_gzip_json_lines(path):
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def append_json_line(path, row):
    with Path(path).open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
        handle.flush()


def read_json_lines(path):
    rows = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {error}") from error
    return rows


def jsd_bits(p, q):
    keys = set(p) | set(q)
    total = 0.0
    for key in keys:
        pk = float(p.get(key, 0.0))
        qk = float(q.get(key, 0.0))
        midpoint = (pk + qk) / 2.0
        if pk > 0.0:
            total += 0.5 * pk * math.log2(pk / midpoint)
        if qk > 0.0:
            total += 0.5 * qk * math.log2(qk / midpoint)
    if total < 0.0 and total > -1e-12:
        return 0.0
    return total


def argmax_keys(probabilities):
    peak = max(probabilities.values())
    return [key for key, value in probabilities.items() if value == peak]


def argmax_choice(probabilities, canonical_keys):
    peak = max(probabilities.values())
    keys = [key for key in canonical_keys if probabilities[key] == peak]
    return keys[0], len(keys) > 1


def percentile(values, quantile):
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * quantile
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


def compute_metrics(samples):
    """Compute weighted classification/calibration metrics over prediction samples.

    Each sample is a dict with probabilities, choice, reference, weight, and optional confidence.
    """
    total_weight = sum(float(sample["weight"]) for sample in samples)
    bins = []
    for index in range(10):
        bins.append(
            {
                "lower": index / 10.0,
                "upper": (index + 1) / 10.0,
                "count": 0,
                "weight": 0.0,
                "correct_weight": 0.0,
                "probability_weight": 0.0,
            }
        )
    if total_weight <= 0.0:
        return {
            "sample_count": len(samples),
            "sample_weight": 0.0,
            "accuracy_old_label": None,
            "accuracy_majority_label": None,
            "accuracy_majority_label_non_tied": None,
            "brier_old_label": None,
            "nll_old_label": None,
            "jsd_label_dist_mean": None,
            "jsd_label_dist_max": None,
            "ece": {
                "value": None,
                "bins": [
                    {
                        "lower": row["lower"],
                        "upper": row["upper"],
                        "count": 0,
                        "weight": 0.0,
                        "mean_predicted_probability": None,
                        "empirical_accuracy": None,
                    }
                    for row in bins
                ],
            },
            "mean_reported_confidence": None,
            "mean_max_probability": None,
        }

    correct_old = 0.0
    correct_majority = 0.0
    non_tied_weight = 0.0
    correct_majority_non_tied = 0.0
    brier_total = 0.0
    nll_total = 0.0
    jsd_total = 0.0
    jsd_max = None
    confidence_total = 0.0
    confidence_weight = 0.0
    max_probability_total = 0.0

    for sample in samples:
        weight = float(sample["weight"])
        probabilities = sample["probabilities"]
        choice = sample["choice"]
        reference = sample["reference"]
        old_label = reference["old_label"]
        majority_label = reference["majority_label"]
        label_dist = reference["label_dist"]
        max_probability = max(float(value) for value in probabilities.values())
        correct = 1.0 if choice == old_label else 0.0
        if correct:
            correct_old += weight
        if choice == majority_label:
            correct_majority += weight
        if not reference.get("human_tie", False):
            non_tied_weight += weight
            if choice == majority_label:
                correct_majority_non_tied += weight
        brier = sum(
            (float(probabilities[key]) - (1.0 if key == old_label else 0.0)) ** 2
            for key in probabilities
        )
        brier_total += weight * brier
        old_probability = max(float(probabilities[old_label]), 1e-15)
        nll_total += weight * (-math.log(old_probability))
        jsd = jsd_bits(probabilities, label_dist)
        jsd_total += weight * jsd
        jsd_max = jsd if jsd_max is None else max(jsd_max, jsd)
        max_probability_total += weight * max_probability
        confidence = sample.get("confidence")
        if _numeric(confidence):
            confidence_total += weight * float(confidence)
            confidence_weight += weight
        bin_index = min(int(max_probability * 10.0), 9)
        bucket = bins[bin_index]
        bucket["count"] += 1
        bucket["weight"] += weight
        bucket["correct_weight"] += weight * correct
        bucket["probability_weight"] += weight * max_probability

    ece = 0.0
    bin_rows = []
    for bucket in bins:
        bucket_weight = bucket["weight"]
        if bucket_weight > 0.0:
            empirical = bucket["correct_weight"] / bucket_weight
            mean_probability = bucket["probability_weight"] / bucket_weight
            ece += (bucket_weight / total_weight) * abs(empirical - mean_probability)
            bin_rows.append(
                {
                    "lower": bucket["lower"],
                    "upper": bucket["upper"],
                    "count": bucket["count"],
                    "weight": bucket_weight,
                    "mean_predicted_probability": mean_probability,
                    "empirical_accuracy": empirical,
                }
            )
        else:
            bin_rows.append(
                {
                    "lower": bucket["lower"],
                    "upper": bucket["upper"],
                    "count": 0,
                    "weight": 0.0,
                    "mean_predicted_probability": None,
                    "empirical_accuracy": None,
                }
            )
    return {
        "sample_count": len(samples),
        "sample_weight": total_weight,
        "accuracy_old_label": correct_old / total_weight,
        "accuracy_majority_label": correct_majority / total_weight,
        "accuracy_majority_label_non_tied": (
            correct_majority_non_tied / non_tied_weight if non_tied_weight > 0.0 else None
        ),
        "brier_old_label": brier_total / total_weight,
        "nll_old_label": nll_total / total_weight,
        "jsd_label_dist_mean": jsd_total / total_weight,
        "jsd_label_dist_max": jsd_max,
        "ece": {"value": ece, "bins": bin_rows},
        "mean_reported_confidence": confidence_total / confidence_weight if confidence_weight > 0.0 else None,
        "mean_max_probability": max_probability_total / total_weight,
    }
