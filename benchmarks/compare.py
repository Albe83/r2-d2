#!/usr/bin/env python3
"""Compare two saved ChaosNLI System One benchmark runs (A vs B) offline."""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

from benchlib import SUBSET_ORDER, iso_utc, percentile
import evaluate

SCHEMA_VERSION = 1
DEFAULT_BOOTSTRAP_SAMPLES = 5000
DEFAULT_BOOTSTRAP_SEED = 42


def _mean(values):
    return sum(values) / len(values) if values else None


def bootstrap_mean_ci(values, samples=DEFAULT_BOOTSTRAP_SAMPLES, seed=DEFAULT_BOOTSTRAP_SEED):
    """Paired bootstrap percentile CI for the mean of per-UID values."""
    count = len(values)
    if count == 0:
        return {
            "value": None,
            "ci95_low": None,
            "ci95_high": None,
            "units": 0,
            "samples": samples,
            "seed": seed,
        }
    rng = random.Random(seed)
    means = []
    for _ in range(samples):
        total = 0.0
        for _ in range(count):
            total += values[rng.randrange(count)]
        means.append(total / count)
    means.sort()
    return {
        "value": _mean(values),
        "ci95_low": percentile(means, 0.025),
        "ci95_high": percentile(means, 0.975),
        "units": count,
        "samples": samples,
        "seed": seed,
    }


def _paired_metric(a_values, b_values, samples, seed):
    deltas = [b - a for a, b in zip(a_values, b_values)]
    return {
        "a": _mean(a_values),
        "b": _mean(b_values),
        "delta_b_minus_a": _mean(deltas),
        "bootstrap": bootstrap_mean_ci(deltas, samples=samples, seed=seed),
    }


def _classify(bootstrap, higher_is_better):
    low = bootstrap["ci95_low"]
    high = bootstrap["ci95_high"]
    if low is None or high is None:
        return "uncertain"
    if low > 0.0:
        return "improvement" if higher_is_better else "regression"
    if high < 0.0:
        return "regression" if higher_is_better else "improvement"
    return "uncertain"


def _diff(a, b):
    delta = None if a is None or b is None else b - a
    return {"a": a, "b": b, "delta_b_minus_a": delta}


def _format_ci(bootstrap):
    low = bootstrap["ci95_low"]
    high = bootstrap["ci95_high"]
    if low is None or high is None:
        return "n/a"
    return f"[{low:+.4f}, {high:+.4f}]"


def load_run_groups(directory):
    directory = Path(directory)
    manifest, plan, _, predictions = evaluate.load_run(directory)
    groups = evaluate.build_item_rows(plan, predictions)
    return manifest, plan, groups


def verify_compatible_plans(plan_a, plan_b):
    if len(plan_a) != len(plan_b):
        raise ValueError(f"plan job counts differ: A={len(plan_a)} B={len(plan_b)}")
    by_id_a = {job["job_id"]: job for job in plan_a}
    by_id_b = {job["job_id"]: job for job in plan_b}
    if len(by_id_a) != len(plan_a) or len(by_id_b) != len(plan_b):
        raise ValueError("duplicate job_id in a plan")
    if set(by_id_a) != set(by_id_b):
        raise ValueError("plans contain different job IDs")
    fields = (
        "subset",
        "uid",
        "selection_rank",
        "permutation_index",
        "repeat_index",
        "ordered_keys",
        "letter_map",
    )
    for job_id in sorted(by_id_a):
        left = by_id_a[job_id]
        right = by_id_b[job_id]
        for field in fields:
            if left.get(field) != right.get(field):
                raise ValueError(f"plans differ at {job_id}.{field}")
    counts = {}
    for subset in SUBSET_ORDER:
        subset_jobs = [job for job in plan_a if job["subset"] == subset]
        if not subset_jobs:
            continue
        uids = sorted({job["uid"] for job in subset_jobs})
        per_uid = sorted({sum(1 for job in subset_jobs if job["uid"] == uid) for uid in uids})
        counts[subset] = {
            "items": len(uids),
            "jobs": len(subset_jobs),
            "jobs_per_item": per_uid,
        }
    return {
        "identical": True,
        "planned_jobs": len(plan_a),
        "subsets": counts,
        "checked_fields": list(fields),
    }


def _paired_accuracy(pairs, samples, seed):
    old_a, old_b = [], []
    majority_a, majority_b = [], []
    corrected_old = regressed_old = unchanged_correct_old = unchanged_wrong_old = 0
    corrected_majority = regressed_majority = unchanged_correct_majority = unchanged_wrong_majority = 0
    for group_a, group_b in pairs:
        prediction_a = group_a["predictions"][0]
        prediction_b = group_b["predictions"][0]
        if prediction_a.get("validation_result") != "ok" or prediction_b.get("validation_result") != "ok":
            continue
        reference = group_a["jobs"][0]["reference"]
        old_label = reference["old_label"]
        majority_label = reference["majority_label"]
        a_old = prediction_a["semantic_choice"] == old_label
        b_old = prediction_b["semantic_choice"] == old_label
        old_a.append(1.0 if a_old else 0.0)
        old_b.append(1.0 if b_old else 0.0)
        if not a_old and b_old:
            corrected_old += 1
        elif a_old and not b_old:
            regressed_old += 1
        elif a_old and b_old:
            unchanged_correct_old += 1
        else:
            unchanged_wrong_old += 1
        a_majority = prediction_a["semantic_choice"] == majority_label
        b_majority = prediction_b["semantic_choice"] == majority_label
        majority_a.append(1.0 if a_majority else 0.0)
        majority_b.append(1.0 if b_majority else 0.0)
        if not a_majority and b_majority:
            corrected_majority += 1
        elif a_majority and not b_majority:
            regressed_majority += 1
        elif a_majority and b_majority:
            unchanged_correct_majority += 1
        else:
            unchanged_wrong_majority += 1
    return {
        "paired_items": len(old_a),
        "accuracy_old_label": _paired_metric(old_a, old_b, samples, seed),
        "accuracy_majority_label": _paired_metric(majority_a, majority_b, samples, seed),
        "corrected_regressed": {
            "old_label": {
                "corrected": corrected_old,
                "regressed": regressed_old,
                "unchanged_correct": unchanged_correct_old,
                "unchanged_wrong": unchanged_wrong_old,
            },
            "majority_label": {
                "corrected": corrected_majority,
                "regressed": regressed_majority,
                "unchanged_correct": unchanged_correct_majority,
                "unchanged_wrong": unchanged_wrong_majority,
            },
        },
    }


def _paired_flip(pairs, samples, seed):
    a_values, b_values = [], []
    a_flips = b_flips = 0
    for group_a, group_b in pairs:
        if not group_a["item"]["complete"] or not group_b["item"]["complete"]:
            continue
        a_flip = bool(group_a["item"]["winner_changed"])
        b_flip = bool(group_b["item"]["winner_changed"])
        a_flips += int(a_flip)
        b_flips += int(b_flip)
        a_values.append(1.0 if a_flip else 0.0)
        b_values.append(1.0 if b_flip else 0.0)
    metric = _paired_metric(a_values, b_values, samples, seed)
    metric["paired_complete_groups"] = len(a_values)
    metric["a_flip_count"] = a_flips
    metric["b_flip_count"] = b_flips
    return metric


def _stability_key(suite):
    return "repeat_noise" if suite == "repeat" else "order_sensitivity"


def _scope_comparison(groups_a, groups_b, suite, samples, seed):
    summary_a = evaluate._scope_summary(groups_a)
    summary_b = evaluate._scope_summary(groups_b)
    pairs = list(zip(groups_a, groups_b))
    assert len(pairs) == len(groups_a) == len(groups_b)

    paired_accuracy = _paired_accuracy(pairs, samples, seed)
    paired_flip = _paired_flip(pairs, samples, seed)

    canonical_a = summary_a["canonical"]
    canonical_b = summary_b["canonical"]
    canonical = {
        "accuracy_old_label": _diff(
            canonical_a["accuracy_old_label"], canonical_b["accuracy_old_label"]
        ),
        "accuracy_majority_label": _diff(
            canonical_a["accuracy_majority_label"], canonical_b["accuracy_majority_label"]
        ),
        "accuracy_majority_label_non_tied": _diff(
            canonical_a["accuracy_majority_label_non_tied"],
            canonical_b["accuracy_majority_label_non_tied"],
        ),
        "brier_old_label": _diff(
            canonical_a["brier_old_label"], canonical_b["brier_old_label"]
        ),
        "nll_old_label": _diff(canonical_a["nll_old_label"], canonical_b["nll_old_label"]),
        "jsd_label_dist_mean": _diff(
            canonical_a["jsd_label_dist_mean"], canonical_b["jsd_label_dist_mean"]
        ),
        "jsd_label_dist_max": _diff(
            canonical_a["jsd_label_dist_max"], canonical_b["jsd_label_dist_max"]
        ),
        "ece": _diff(canonical_a["ece"]["value"], canonical_b["ece"]["value"]),
    }

    stability_key = _stability_key(suite)
    stability_a = summary_a[stability_key]
    stability_b = summary_b[stability_key]
    stability = {
        "metric": stability_key,
        "flip_count": _diff(stability_a["flip_count"], stability_b["flip_count"]),
        "flip_rate": _diff(stability_a["flip_rate"], stability_b["flip_rate"]),
        "winner_disagreement_fraction_mean": _diff(
            stability_a["winner_disagreement_fraction_mean"],
            stability_b["winner_disagreement_fraction_mean"],
        ),
        "pairwise_jsd_mean": _diff(
            stability_a["pairwise_jsd_mean"], stability_b["pairwise_jsd_mean"]
        ),
        "pairwise_jsd_max": _diff(
            stability_a["pairwise_jsd_max"], stability_b["pairwise_jsd_max"]
        ),
    }
    winner_frequency = {}
    winner_a = stability_a["winner_frequency_by_displayed_position"]
    winner_b = stability_b["winner_frequency_by_displayed_position"]
    for position in sorted(set(winner_a) | set(winner_b)):
        row_a = winner_a.get(position, {"count": 0, "fraction": 0.0})
        row_b = winner_b.get(position, {"count": 0, "fraction": 0.0})
        winner_frequency[position] = {
            "count": _diff(row_a["count"], row_b["count"]),
            "fraction": _diff(row_a["fraction"], row_b["fraction"]),
        }
    old_probability = {}
    old_a = stability_a["mean_probability_old_label_by_position"]
    old_b = stability_b["mean_probability_old_label_by_position"]
    for position in sorted(set(old_a) | set(old_b)):
        row_a = old_a.get(position)
        row_b = old_b.get(position)
        old_probability[position] = {
            "count": _diff(
                row_a["count"] if row_a else 0,
                row_b["count"] if row_b else 0,
            ),
            "weighted_fraction": _diff(
                row_a["weight"] if row_a else 0.0,
                row_b["weight"] if row_b else 0.0,
            ),
            "mean_probability": _diff(
                row_a["mean_probability"] if row_a else None,
                row_b["mean_probability"] if row_b else None,
            ),
        }
    stability["winner_frequency_by_displayed_position"] = winner_frequency
    stability["mean_probability_old_label_by_position"] = old_probability

    failures = {
        "valid_predictions": _diff(
            summary_a["counts"]["valid_predictions"], summary_b["counts"]["valid_predictions"]
        ),
        "invalid_predictions": _diff(
            summary_a["counts"]["invalid_predictions"],
            summary_b["counts"]["invalid_predictions"],
        ),
        "missing_predictions": _diff(
            summary_a["counts"]["missing_predictions"],
            summary_b["counts"]["missing_predictions"],
        ),
        "http_failures": _diff(
            summary_a["counts"]["http_failures"], summary_b["counts"]["http_failures"]
        ),
        "invalid_responses": _diff(
            summary_a["counts"]["invalid_responses"], summary_b["counts"]["invalid_responses"]
        ),
        "failure_rate": _diff(
            summary_a["counts"]["failure_rate"], summary_b["counts"]["failure_rate"]
        ),
        "complete_groups": _diff(
            summary_a["counts"]["complete_groups"], summary_b["counts"]["complete_groups"]
        ),
        "incomplete_groups": _diff(
            summary_a["counts"]["incomplete_groups"], summary_b["counts"]["incomplete_groups"]
        ),
    }

    tokens_a = summary_a["tokens"]
    tokens_b = summary_b["tokens"]
    valid_a = summary_a["counts"]["valid_predictions"]
    valid_b = summary_b["counts"]["valid_predictions"]
    tokens = {
        "prompt_input_tokens": _diff(tokens_a["input_tokens"], tokens_b["input_tokens"]),
        "prompt_input_tokens_per_valid_prediction": _diff(
            tokens_a["input_tokens"] / valid_a if valid_a else None,
            tokens_b["input_tokens"] / valid_b if valid_b else None,
        ),
        "output_tokens": _diff(tokens_a["output_tokens"], tokens_b["output_tokens"]),
        "total_tokens": _diff(tokens_a["total_tokens"], tokens_b["total_tokens"]),
    }

    latency_a = summary_a["latency_ms"]
    latency_b = summary_b["latency_ms"]
    latency = {
        "p50_ms": _diff(latency_a["p50"], latency_b["p50"]),
        "p95_ms": _diff(latency_a["p95"], latency_b["p95"]),
        "p99_ms": _diff(latency_a["p99"], latency_b["p99"]),
    }
    wall_time = _diff(summary_a["wall_time_seconds"], summary_b["wall_time_seconds"])

    regressions, improvements, uncertain = [], [], []
    for name, metric, higher_is_better in (
        ("accuracy_old_label", paired_accuracy["accuracy_old_label"], True),
        ("accuracy_majority_label", paired_accuracy["accuracy_majority_label"], True),
        ("flip_rate", paired_flip, False),
    ):
        status = _classify(metric["bootstrap"], higher_is_better)
        text = (
            f"{name}: delta {metric['delta_b_minus_a']:+.4f}, "
            f"95% bootstrap CI {_format_ci(metric['bootstrap'])}"
        )
        if status == "regression":
            regressions.append(text)
        elif status == "improvement":
            improvements.append(text)
        else:
            uncertain.append(text)

    point_lower_is_better = [
        ("brier_old_label", canonical["brier_old_label"]),
        ("nll_old_label", canonical["nll_old_label"]),
        ("jsd_label_dist_mean", canonical["jsd_label_dist_mean"]),
        ("ece", canonical["ece"]),
        ("winner_disagreement_fraction_mean", stability["winner_disagreement_fraction_mean"]),
        ("pairwise_jsd_mean", stability["pairwise_jsd_mean"]),
        ("pairwise_jsd_max", stability["pairwise_jsd_max"]),
        ("failure_rate", failures["failure_rate"]),
        ("prompt_input_tokens", tokens["prompt_input_tokens"]),
        ("prompt_input_tokens_per_valid_prediction", tokens["prompt_input_tokens_per_valid_prediction"]),
        ("p50_ms", latency["p50_ms"]),
        ("p95_ms", latency["p95_ms"]),
        ("p99_ms", latency["p99_ms"]),
        ("wall_time_seconds", wall_time),
    ]
    for name, metric in point_lower_is_better:
        delta = metric["delta_b_minus_a"]
        if delta is not None and delta > 0.0:
            regressions.append(f"{name}: point delta {delta:+.4f} (higher is worse; no CI)")

    return {
        "counts": {
            "selected_items": summary_a["counts"]["selected_items"],
            "planned_jobs": summary_a["counts"]["planned_jobs"],
        },
        "paired_accuracy": paired_accuracy,
        "paired_flip": paired_flip,
        "canonical": canonical,
        "stability": stability,
        "failures": failures,
        "tokens": tokens,
        "latency": latency,
        "wall_time_seconds": wall_time,
        "flags": {
            "regressions": regressions,
            "improvements": improvements,
            "uncertain": uncertain,
        },
    }


def _repeat_overlap_comparison(groups_a, groups_b, samples, seed):
    overlap_a = [group for group in groups_a if group["selection_rank"] < 10]
    overlap_b = [group for group in groups_b if group["selection_rank"] < 10]
    by_key_a = {(group["subset"], group["uid"]): group for group in overlap_a}
    by_key_b = {(group["subset"], group["uid"]): group for group in overlap_b}
    if set(by_key_a) != set(by_key_b):
        raise ValueError("repeat-overlap UID sets differ")

    def build(keys):
        pairs = [(by_key_a[key], by_key_b[key]) for key in keys]
        ga = [pair[0] for pair in pairs]
        gb = [pair[1] for pair in pairs]
        stability_a = evaluate._stability_metrics(ga)
        stability_b = evaluate._stability_metrics(gb)
        return {
            "item_count": len(pairs),
            "paired_flip": _paired_flip(pairs, samples, seed),
            "flip_rate": _diff(stability_a["flip_rate"], stability_b["flip_rate"]),
            "winner_disagreement_fraction_mean": _diff(
                stability_a["winner_disagreement_fraction_mean"],
                stability_b["winner_disagreement_fraction_mean"],
            ),
            "pairwise_jsd_mean": _diff(
                stability_a["pairwise_jsd_mean"], stability_b["pairwise_jsd_mean"]
            ),
            "pairwise_jsd_max": _diff(
                stability_a["pairwise_jsd_max"], stability_b["pairwise_jsd_max"]
            ),
        }

    ordered_keys = sorted(
        by_key_a, key=lambda key: (SUBSET_ORDER.index(key[0]), key[1])
    )
    subsets = {}
    for subset in SUBSET_ORDER:
        subset_keys = [key for key in ordered_keys if key[0] == subset]
        if subset_keys:
            subsets[subset] = build(subset_keys)
    return {"overall": build(ordered_keys), "subsets": subsets}


def _metadata(directory, manifest):
    return {
        "directory": str(directory),
        "run_id": manifest.get("run_id"),
        "suite": manifest.get("suite"),
        "seed": manifest.get("seed"),
        "model": manifest.get("model"),
        "endpoint": manifest.get("endpoint"),
        "template_version": manifest.get("template_version"),
        "prompt_profile": manifest.get("prompt_profile", "r2d2-v1"),
        "backend_build": manifest.get("backend_build"),
        "quantization": manifest.get("quantization"),
        "sampling": manifest.get("sampling"),
        "git_sha": manifest.get("git_sha"),
        "git_dirty": manifest.get("git_dirty"),
        "started_at": manifest.get("started_at"),
        "finished_at": manifest.get("finished_at"),
        "plan_sha256": manifest.get("plan_sha256"),
    }


def compare_runs(a_dir, b_dir, bootstrap_samples=DEFAULT_BOOTSTRAP_SAMPLES, bootstrap_seed=DEFAULT_BOOTSTRAP_SEED):
    a_dir = Path(a_dir)
    b_dir = Path(b_dir)
    manifest_a, plan_a, groups_a = load_run_groups(a_dir)
    manifest_b, plan_b, groups_b = load_run_groups(b_dir)
    plan_check = verify_compatible_plans(plan_a, plan_b)
    for field in ("suite", "seed", "model", "dataset"):
        if manifest_a.get(field) != manifest_b.get(field):
            raise ValueError(f"manifests differ in {field}: A={manifest_a.get(field)!r} B={manifest_b.get(field)!r}")

    suite = manifest_a.get("suite")
    groups_by_subset_a = {subset: [] for subset in SUBSET_ORDER}
    groups_by_subset_b = {subset: [] for subset in SUBSET_ORDER}
    for group in groups_a:
        groups_by_subset_a.setdefault(group["subset"], []).append(group)
    for group in groups_b:
        groups_by_subset_b.setdefault(group["subset"], []).append(group)
    for subset in SUBSET_ORDER:
        keys_a = [(group["subset"], group["uid"]) for group in groups_by_subset_a[subset]]
        keys_b = [(group["subset"], group["uid"]) for group in groups_by_subset_b[subset]]
        if keys_a != keys_b:
            raise ValueError(f"UID sets or order differ for subset {subset}")

    scopes = {}
    for subset in SUBSET_ORDER:
        if not groups_by_subset_a[subset]:
            continue
        scopes[subset] = _scope_comparison(
            groups_by_subset_a[subset],
            groups_by_subset_b[subset],
            suite,
            bootstrap_samples,
            bootstrap_seed,
        )
    scopes["overall"] = _scope_comparison(
        groups_a, groups_b, suite, bootstrap_samples, bootstrap_seed
    )

    repeat_overlap = None
    if suite in ("standard", "full"):
        repeat_overlap = _repeat_overlap_comparison(
            groups_a, groups_b, bootstrap_samples, bootstrap_seed
        )

    return {
        "schema_version": SCHEMA_VERSION,
        "created_at": iso_utc(),
        "a": _metadata(a_dir, manifest_a),
        "b": _metadata(b_dir, manifest_b),
        "compatibility": {
            "suite": suite,
            "plan": plan_check,
            "prompt_profile_a": manifest_a.get("prompt_profile", "r2d2-v1"),
            "prompt_profile_b": manifest_b.get("prompt_profile", "r2d2-v1"),
        },
        "bootstrap": {
            "method": "paired resampling by UID, percentile interval",
            "samples": bootstrap_samples,
            "seed": bootstrap_seed,
        },
        "scopes": scopes,
        "repeat_overlap": repeat_overlap,
    }


def _fmt(value, digits=4, signed=False):
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:+.{digits}f}" if signed else f"{value:.{digits}f}"
    return str(value)


def _metric_delta(metric):
    return _fmt(metric["delta_b_minus_a"], signed=True)


def _metric_pair(metric):
    return f"{_fmt(metric['a'])} / {_fmt(metric['b'])} / {_metric_delta(metric)}"


def write_report(path, comparison):
    path = Path(path)
    a = comparison["a"]
    b = comparison["b"]
    lines = ["# ChaosNLI System One prompt comparison (A vs B)", ""]
    lines.append("## Runs")
    lines.append("")
    lines.append("| Field | A | B |")
    lines.append("| --- | --- | --- |")
    for field in (
        "run_id",
        "prompt_profile",
        "suite",
        "seed",
        "model",
        "endpoint",
        "template_version",
        "backend_build",
        "quantization",
        "sampling",
        "git_sha",
        "git_dirty",
    ):
        lines.append(f"| `{field}` | `{a.get(field)}` | `{b.get(field)}` |")
    lines.append("")
    plan_check = comparison["compatibility"]["plan"]
    lines.append("## Plan compatibility")
    lines.append("")
    lines.append(
        f"- Identical UIDs, orders, letter maps and repeat counts: `{plan_check['identical']}`"
    )
    lines.append(f"- Planned jobs: `{plan_check['planned_jobs']}`")
    for subset, row in plan_check["subsets"].items():
        lines.append(
            f"- `{subset}`: `{row['items']}` items, `{row['jobs']}` jobs, "
            f"jobs per item `{row['jobs_per_item']}`"
        )
    lines.append(
        f"- Paired bootstrap: `{comparison['bootstrap']['samples']}` resamples by UID, "
        f"seed `{comparison['bootstrap']['seed']}`, 95% percentile intervals"
    )
    lines.append("")

    scopes = comparison["scopes"]
    lines.append("## Paired canonical accuracy")
    lines.append("")
    lines.append("| Scope | Paired UIDs | Old A / B / delta | Old delta 95% CI | Majority A / B / delta | Majority delta 95% CI | Old corrected / regressed | Majority corrected / regressed |")
    lines.append("| --- | ---: | --- | --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        paired = scope["paired_accuracy"]
        old = paired["accuracy_old_label"]
        majority = paired["accuracy_majority_label"]
        corrected = paired["corrected_regressed"]
        lines.append(
            f"| {name} | {paired['paired_items']} | "
            f"{_metric_pair(old)} | {_format_ci(old['bootstrap'])} | "
            f"{_metric_pair(majority)} | {_format_ci(majority['bootstrap'])} | "
            f"{corrected['old_label']['corrected']} / {corrected['old_label']['regressed']} | "
            f"{corrected['majority_label']['corrected']} / {corrected['majority_label']['regressed']} |"
        )

    lines.append("")
    lines.append("## Canonical quality (A / B / delta)")
    lines.append("")
    lines.append("| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        canonical = scope["canonical"]
        lines.append(
            f"| {name} | {_metric_pair(canonical['brier_old_label'])} | "
            f"{_metric_pair(canonical['nll_old_label'])} | "
            f"{_metric_pair(canonical['jsd_label_dist_mean'])} | "
            f"{_metric_pair(canonical['jsd_label_dist_max'])} | "
            f"{_metric_pair(canonical['ece'])} |"
        )

    lines.append("")
    lines.append("## Stability and paired flip rate")
    lines.append("")
    lines.append("| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |")
    lines.append("| --- | --- | ---: | --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        flip = scope["paired_flip"]
        stability = scope["stability"]
        lines.append(
            f"| {name} | `{stability['metric']}` | {flip['paired_complete_groups']} | "
            f"{_metric_pair(flip)} | {_format_ci(flip['bootstrap'])} | "
            f"{_metric_pair(stability['pairwise_jsd_mean'])} | "
            f"{_metric_pair(stability['pairwise_jsd_max'])} | "
            f"{_metric_pair(stability['winner_disagreement_fraction_mean'])} |"
        )

    lines.append("")
    lines.append("## Winner frequency by displayed position and subset (A / B / delta)")
    lines.append("")
    lines.append("Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.")
    lines.append("")
    lines.append("| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |")
    lines.append("| --- | --- | --- | --- |")
    for name, scope in scopes.items():
        positions = scope["stability"]["winner_frequency_by_displayed_position"]
        for position, row in positions.items():
            lines.append(
                f"| {name} | {position} | {_metric_pair(row['count'])} | "
                f"{_metric_pair(row['fraction'])} |"
            )

    lines.append("")
    lines.append("## Mean probability of old_label by displayed position and subset (A / B / delta)")
    lines.append("")
    lines.append("| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |")
    lines.append("| --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        positions = scope["stability"]["mean_probability_old_label_by_position"]
        for position, row in positions.items():
            lines.append(
                f"| {name} | {position} | {_metric_pair(row['count'])} | "
                f"{_metric_pair(row['weighted_fraction'])} | "
                f"{_metric_pair(row['mean_probability'])} |"
            )

    lines.append("")
    lines.append("## Failures (A / B / delta)")
    lines.append("")
    lines.append("| Scope | Valid | Invalid | Missing | HTTP failures | Invalid responses | Failure rate | Complete / incomplete groups |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        failures = scope["failures"]
        complete = failures["complete_groups"]
        incomplete = failures["incomplete_groups"]
        lines.append(
            f"| {name} | {_metric_pair(failures['valid_predictions'])} | "
            f"{_metric_pair(failures['invalid_predictions'])} | "
            f"{_metric_pair(failures['missing_predictions'])} | "
            f"{_metric_pair(failures['http_failures'])} | "
            f"{_metric_pair(failures['invalid_responses'])} | "
            f"{_metric_pair(failures['failure_rate'])} | "
            f"{complete['a']}/{complete['b']}, {incomplete['a']}/{incomplete['b']} |"
        )

    lines.append("")
    lines.append("## Tokens, latency and wall time (A / B / delta)")
    lines.append("")
    lines.append("| Scope | Prompt tokens | Prompt tokens / valid | Output tokens | p50 ms | p95 ms | p99 ms | Wall time s |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for name, scope in scopes.items():
        tokens = scope["tokens"]
        latency = scope["latency"]
        lines.append(
            f"| {name} | {_metric_pair(tokens['prompt_input_tokens'])} | "
            f"{_metric_pair(tokens['prompt_input_tokens_per_valid_prediction'])} | "
            f"{_metric_pair(tokens['output_tokens'])} | "
            f"{_metric_pair(latency['p50_ms'])} | "
            f"{_metric_pair(latency['p95_ms'])} | "
            f"{_metric_pair(latency['p99_ms'])} | "
            f"{_metric_pair(scope['wall_time_seconds'])} |"
        )

    lines.append("")
    lines.append("## Flags: regressions, improvements and uncertainty")
    lines.append("")
    for name, scope in scopes.items():
        flags = scope["flags"]
        lines.append(f"### {name}")
        lines.append("")
        for label, key in (
            ("Regressions", "regressions"),
            ("Improvements", "improvements"),
            ("Uncertain", "uncertain"),
        ):
            if flags[key]:
                lines.append(f"- {label}:")
                for item in flags[key]:
                    lines.append(f"  - {item}")
        if not any(flags.values()):
            lines.append("- No flags.")
        lines.append("")

    repeat_overlap = comparison.get("repeat_overlap")
    if repeat_overlap:
        lines.append("## Repeat-overlap order sensitivity (first 10 UIDs per subset)")
        lines.append("")
        lines.append("| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |")
        lines.append("| --- | ---: | --- | --- | --- | --- | --- |")
        rows = list(repeat_overlap["subsets"].items()) + [("overall", repeat_overlap["overall"])]
        for name, row in rows:
            flip = row["paired_flip"]
            lines.append(
                f"| {name} | {flip['paired_complete_groups']} | {_metric_pair(flip)} | "
                f"{_format_ci(flip['bootstrap'])} | "
                f"{_metric_pair(row['pairwise_jsd_mean'])} | "
                f"{_metric_pair(row['pairwise_jsd_max'])} | "
                f"{_metric_pair(row['winner_disagreement_fraction_mean'])} |"
            )
        lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def compare_directories(a_dir, b_dir, output_dir=None, bootstrap_samples=DEFAULT_BOOTSTRAP_SAMPLES, bootstrap_seed=DEFAULT_BOOTSTRAP_SEED):
    comparison = compare_runs(
        a_dir,
        b_dir,
        bootstrap_samples=bootstrap_samples,
        bootstrap_seed=bootstrap_seed,
    )
    if output_dir is not None:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "comparison.json").write_text(
            json.dumps(comparison, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
            encoding="utf-8",
        )
        write_report(output_dir / "report.md", comparison)
    return comparison


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", required=True, help="Saved benchmark results directory for control A")
    parser.add_argument("--b", required=True, help="Saved benchmark results directory for experimental B")
    parser.add_argument("--output", default=None, help="Directory for comparison.json and report.md")
    parser.add_argument("--bootstrap-samples", type=int, default=DEFAULT_BOOTSTRAP_SAMPLES)
    parser.add_argument("--bootstrap-seed", type=int, default=DEFAULT_BOOTSTRAP_SEED)
    args = parser.parse_args(argv)
    try:
        compare_directories(
            args.a,
            args.b,
            output_dir=args.output,
            bootstrap_samples=args.bootstrap_samples,
            bootstrap_seed=args.bootstrap_seed,
        )
    except (OSError, ValueError, KeyError) as error:
        print(f"compare failed: {error}", file=sys.stderr)
        return 1
    if args.output:
        print(f"comparison written to {args.output}")
    else:
        print("comparison complete (no --output requested)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
