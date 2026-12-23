#!/usr/bin/env python3
"""Evaluate a saved ChaosNLI System One benchmark run entirely offline."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

from benchlib import (
    SCHEMA_VERSION,
    SUBSET_ORDER,
    argmax_choice,
    argmax_keys,
    compute_metrics,
    iso_utc,
    jsd_bits,
    missing_prediction_row,
    parse_iso_utc,
    percentile,
    read_json_lines,
)

FAILURE_KINDS = {"http_error", "timeout", "transport_error"}


def load_run(input_dir):
    input_dir = Path(input_dir)
    manifest = json.loads((input_dir / "manifest.json").read_text(encoding="utf-8"))
    plan = read_json_lines(input_dir / "plan.jsonl")
    prediction_rows = read_json_lines(input_dir / "predictions.jsonl") if (input_dir / "predictions.jsonl").exists() else []
    plan_by_id = {}
    duplicates = []
    for job in plan:
        if job["job_id"] in plan_by_id:
            duplicates.append(job["job_id"])
        plan_by_id[job["job_id"]] = job
    if duplicates:
        raise ValueError(f"duplicate planned job ids: {duplicates[:5]}")
    predictions = {}
    for row in prediction_rows:
        job_id = row.get("job_id")
        if job_id not in plan_by_id:
            raise ValueError(f"prediction has unknown job_id {job_id!r}")
        if job_id in predictions:
            raise ValueError(f"duplicate prediction row for {job_id!r}")
        predictions[job_id] = row
    for job in plan:
        job_id = job["job_id"]
        if job_id not in predictions:
            predictions[job_id] = missing_prediction_row(job)
    return manifest, plan, plan_by_id, predictions


def _pairwise_stats(valid_observations):
    if len(valid_observations) < 2:
        return None, None, None, None
    jsd_values = []
    winning_pairs = 0
    total_pairs = 0
    worst = None
    for left_index in range(len(valid_observations)):
        left = valid_observations[left_index]
        for right_index in range(left_index + 1, len(valid_observations)):
            right = valid_observations[right_index]
            value = jsd_bits(left["probabilities"], right["probabilities"])
            jsd_values.append(value)
            total_pairs += 1
            if left["choice"] != right["choice"]:
                winning_pairs += 1
            if worst is None or value > worst["jsd_bits"]:
                worst = {
                    "left": left["index"],
                    "right": right["index"],
                    "left_order": left["ordered_keys"],
                    "right_order": right["ordered_keys"],
                    "jsd_bits": value,
                }
    return (
        sum(jsd_values) / len(jsd_values),
        max(jsd_values),
        worst,
        winning_pairs / total_pairs if total_pairs else None,
    )


def build_item_rows(plan, predictions):
    grouped = defaultdict(list)
    for job in plan:
        grouped[(job["subset"], job["uid"])].append(job)
    groups = []
    for (subset, uid), jobs in sorted(grouped.items(), key=lambda entry: (SUBSET_ORDER.index(entry[0][0]), entry[0][1])):
        repeat = any(job["repeat_index"] is not None for job in jobs)
        if repeat:
            jobs = sorted(jobs, key=lambda job: job["repeat_index"])
        else:
            jobs = sorted(jobs, key=lambda job: job["permutation_index"])
        reference = jobs[0]["reference"]
        canonical_keys = reference["canonical_keys"]
        observation_slots = []
        valid_observations = []
        missing_count = 0
        for position, job in enumerate(jobs):
            if repeat:
                index = job["repeat_index"]
            else:
                index = job["permutation_index"]
            prediction = predictions[job["job_id"]]
            valid = prediction.get("validation_result") == "ok"
            if prediction.get("validation_result") == "missing":
                missing_count += 1
            slot = None
            if valid:
                probabilities = {key: float(prediction["probabilities"][key]) for key in canonical_keys}
                slot = {
                    "index": index,
                    "job": job,
                    "probabilities": probabilities,
                    "choice": prediction["semantic_choice"],
                    "ordered_keys": job["ordered_keys"],
                    "confidence": prediction.get("confidence"),
                }
                valid_observations.append(slot)
            observation_slots.append(
                {
                    "index": index,
                    "job": job,
                    "valid": valid,
                    "winner": slot["choice"] if slot else None,
                    "probabilities": slot["probabilities"] if slot else None,
                }
            )
        by_index = {slot["index"]: slot for slot in observation_slots}
        max_index = max(by_index) if by_index else -1
        ordered_winners = []
        for index in range(max_index + 1):
            slot = by_index.get(index)
            ordered_winners.append(slot["winner"] if slot else None)
        canonical_slot = by_index.get(0)
        canonical_winner = canonical_slot["winner"] if canonical_slot else None
        win_counts = {key: 0 for key in canonical_keys}
        for observation in valid_observations:
            if observation["choice"] in win_counts:
                win_counts[observation["choice"]] += 1
        winner_changed = len({observation["choice"] for observation in valid_observations}) > 1
        if valid_observations:
            means = {}
            for key in canonical_keys:
                values = [observation["probabilities"][key] for observation in valid_observations]
                mean = sum(values) / len(values)
                variance = sum((value - mean) ** 2 for value in values) / len(values)
                means[key] = {
                    "mean": mean,
                    "population_stddev": math.sqrt(variance),
                    "min": min(values),
                    "max": max(values),
                }
        else:
            means = {key: None for key in canonical_keys}
        pairwise_mean, pairwise_max, worst_pair, disagreement_fraction = _pairwise_stats(valid_observations)
        if worst_pair is not None:
            if repeat:
                worst_pair = {
                    "left_repeat_index": worst_pair["left"],
                    "right_repeat_index": worst_pair["right"],
                    "jsd_bits": worst_pair["jsd_bits"],
                }
            else:
                worst_pair = {
                    "left_order_index": worst_pair["left"],
                    "right_order_index": worst_pair["right"],
                    "left_order": worst_pair["left_order"],
                    "right_order": worst_pair["right_order"],
                    "jsd_bits": worst_pair["jsd_bits"],
                }
        item_row = {
            "subset": subset,
            "uid": uid,
            "selection_rank": jobs[0]["selection_rank"],
            "group_type": "repeat" if repeat else "permutation",
            "planned_count": len(jobs),
            "valid_count": len(valid_observations),
            "complete": len(valid_observations) == len(jobs),
            "canonical_winner": canonical_winner,
            "win_counts": win_counts,
            "winner_changed": winner_changed,
            "winner_disagreement_fraction": disagreement_fraction,
            "probabilities": means,
            "pairwise_jsd_mean": pairwise_mean,
            "pairwise_jsd_max": pairwise_max,
            "worst_pair": worst_pair,
            "old_label": reference["old_label"],
            "majority_label": reference["majority_label"],
            "human_tie": reference.get("human_tie", False),
        }
        if repeat:
            item_row["winners_by_repeat"] = ordered_winners
        else:
            item_row["winners_by_order"] = ordered_winners
        groups.append(
            {
                "subset": subset,
                "uid": uid,
                "selection_rank": jobs[0]["selection_rank"],
                "jobs": jobs,
                "predictions": [predictions[job["job_id"]] for job in jobs],
                "item": item_row,
                "repeat": repeat,
                "reference": reference,
            }
        )
    return groups


def _stability_metrics(groups):
    complete = [group for group in groups if group["item"]["complete"]]
    count = len(complete)
    if count == 0:
        return {
            "complete_groups": 0,
            "flip_count": 0,
            "flip_rate": None,
            "winner_disagreement_fraction_mean": None,
            "pairwise_jsd_mean": None,
            "pairwise_jsd_max": None,
            "winner_frequency_by_displayed_position": {},
            "mean_probability_old_label_by_position": {},
        }
    flip_count = sum(1 for group in complete if group["item"]["winner_changed"])
    disagreement_values = [
        group["item"]["winner_disagreement_fraction"]
        for group in complete
        if group["item"]["winner_disagreement_fraction"] is not None
    ]
    pairwise_means = [
        group["item"]["pairwise_jsd_mean"]
        for group in complete
        if group["item"]["pairwise_jsd_mean"] is not None
    ]
    pairwise_maxes = [
        group["item"]["pairwise_jsd_max"]
        for group in complete
        if group["item"]["pairwise_jsd_max"] is not None
    ]
    winner_counts = Counter()
    winner_weights = defaultdict(float)
    old_counts = Counter()
    old_weights = defaultdict(float)
    old_probability_weights = defaultdict(float)
    all_positions = set()
    for group in complete:
        observations = []
        for job, prediction in zip(group["jobs"], group["predictions"]):
            if prediction.get("validation_result") != "ok":
                continue
            observations.append((job, prediction))
        if not observations:
            continue
        weight = 1.0 / (count * len(observations))
        for job, prediction in observations:
            ordered_keys = job["ordered_keys"]
            winner = prediction["semantic_choice"]
            winner_position = ordered_keys.index(winner)
            old_label = job["reference"]["old_label"]
            old_position = ordered_keys.index(old_label)
            all_positions.add(winner_position)
            all_positions.add(old_position)
            winner_key = chr(ord("A") + winner_position)
            old_key = chr(ord("A") + old_position)
            winner_counts[winner_key] += 1
            winner_weights[winner_key] += weight
            old_counts[old_key] += 1
            old_weights[old_key] += weight
            old_probability_weights[old_key] += weight * prediction["probabilities"][old_label]
    position_keys = [chr(ord("A") + index) for index in range(max(all_positions) + 1)] if all_positions else []
    winner_frequency = {
        key: {"count": winner_counts[key], "fraction": winner_weights[key]} for key in position_keys
    }
    old_probability = {
        key: {
            "count": old_counts[key],
            "weight": old_weights[key],
            "mean_probability": old_probability_weights[key] / old_weights[key]
            if old_weights[key] > 0
            else None,
        }
        for key in position_keys
        if old_weights[key] > 0
    }
    return {
        "complete_groups": count,
        "flip_count": flip_count,
        "flip_rate": flip_count / count,
        "winner_disagreement_fraction_mean": sum(disagreement_values) / len(disagreement_values)
        if disagreement_values
        else None,
        "pairwise_jsd_mean": sum(pairwise_means) / len(pairwise_means) if pairwise_means else None,
        "pairwise_jsd_max": max(pairwise_maxes) if pairwise_maxes else None,
        "winner_frequency_by_displayed_position": winner_frequency,
        "mean_probability_old_label_by_position": old_probability,
    }


def _valid_samples(groups, prediction_getter):
    samples = []
    for group in groups:
        for job, prediction in zip(group["jobs"], group["predictions"]):
            if prediction.get("validation_result") != "ok":
                continue
            samples.append(prediction_getter(group, job, prediction))
    return samples


def _scope_summary(groups):
    selected_items = len(groups)
    jobs = [job for group in groups for job in group["jobs"]]
    predictions = [prediction for group in groups for prediction in group["predictions"]]
    valid_predictions = [prediction for prediction in predictions if prediction.get("validation_result") == "ok"]
    missing_predictions = sum(1 for prediction in predictions if prediction.get("validation_result") == "missing")
    invalid_predictions = sum(
        1
        for prediction in predictions
        if prediction.get("validation_result") not in ("ok", "missing")
    )
    http_failures = sum(
        1 for prediction in predictions if prediction.get("validation_result") in FAILURE_KINDS
    )
    invalid_responses = invalid_predictions - http_failures
    complete_groups = [group for group in groups if group["item"]["complete"]]
    incomplete_groups = selected_items - len(complete_groups)

    canonical_samples = []
    for group in groups:
        job = group["jobs"][0]
        prediction = group["predictions"][0]
        if prediction.get("validation_result") == "ok":
            canonical_samples.append(
                {
                    "probabilities": prediction["probabilities"],
                    "choice": prediction["semantic_choice"],
                    "reference": job["reference"],
                    "confidence": prediction.get("confidence"),
                    "weight": 1.0,
                }
            )
    canonical_metrics = compute_metrics(canonical_samples)
    canonical_metrics.update(
        {
            "selected_items": selected_items,
            "evaluated_items": len(canonical_samples),
            "coverage": len(canonical_samples) / selected_items if selected_items else None,
        }
    )

    average_metrics = None
    average_key = None
    if complete_groups:
        average_key = "all_repeats" if complete_groups[0]["repeat"] else "all_orders"
        average_samples = []
        for group in complete_groups:
            weight = 1.0 / (len(complete_groups) * len(group["jobs"]))
            for job, prediction in zip(group["jobs"], group["predictions"]):
                average_samples.append(
                    {
                        "probabilities": prediction["probabilities"],
                        "choice": prediction["semantic_choice"],
                        "reference": job["reference"],
                        "confidence": prediction.get("confidence"),
                        "weight": weight,
                    }
                )
        average_metrics = compute_metrics(average_samples)
        average_metrics.update(
            {
                "complete_groups": len(complete_groups),
                "predictions_used": len(average_samples),
                "coverage_complete_groups": len(complete_groups) / selected_items if selected_items else None,
            }
        )

    mean_samples = []
    tie_count = 0
    for group in complete_groups:
        observation_count = len(group["jobs"])
        canonical_keys = group["reference"]["canonical_keys"]
        mean_probabilities = {}
        for key in canonical_keys:
            mean_probabilities[key] = sum(
                prediction["probabilities"][key] for prediction in group["predictions"]
            ) / observation_count
        choice, tied = argmax_choice(mean_probabilities, canonical_keys)
        if tied:
            tie_count += 1
        mean_samples.append(
            {
                "probabilities": mean_probabilities,
                "choice": choice,
                "reference": group["reference"],
                "confidence": None,
                "weight": 1.0,
            }
        )
    mean_metrics = compute_metrics(mean_samples)
    mean_metrics.update(
        {
            "complete_groups": len(complete_groups),
            "tie_count": tie_count,
            "coverage_complete_groups": len(complete_groups) / selected_items if selected_items else None,
        }
    )

    stability_key = "repeat_noise" if (groups and groups[0]["repeat"]) else "order_sensitivity"
    if groups and groups[0]["repeat"]:
        repeat_stability = _stability_metrics(groups)
    else:
        repeat_stability = None
    order_stability = None if repeat_stability is not None else _stability_metrics(groups)

    latencies = sorted(
        float(prediction["latency_ms"])
        for prediction in valid_predictions
        if prediction.get("latency_ms") is not None
    )
    input_tokens = 0
    output_tokens = 0
    usage_predictions = 0
    for prediction in valid_predictions:
        usage = prediction.get("usage")
        if isinstance(usage, dict):
            input_tokens += int(usage.get("input_tokens", 0))
            output_tokens += int(usage.get("output_tokens", 0))
            usage_predictions += 1
    wall_start = None
    wall_end = None
    for prediction in predictions:
        timestamp = prediction.get("timestamp")
        latency = prediction.get("latency_ms")
        if not timestamp or latency is None:
            continue
        try:
            start = parse_iso_utc(timestamp).timestamp()
        except ValueError:
            continue
        end = start + float(latency) / 1000.0
        wall_start = start if wall_start is None else min(wall_start, start)
        wall_end = end if wall_end is None else max(wall_end, end)
    wall_time = wall_end - wall_start if wall_start is not None and wall_end is not None else None

    prediction_ties = sum(
        1
        for prediction in valid_predictions
        if prediction.get("probabilities") and len(argmax_keys(prediction["probabilities"])) > 1
    )
    human_tie_items = sum(1 for group in groups if group["reference"].get("human_tie", False))
    counts = {
        "selected_items": selected_items,
        "planned_jobs": len(jobs),
        "valid_predictions": len(valid_predictions),
        "invalid_predictions": invalid_predictions,
        "missing_predictions": missing_predictions,
        "http_failures": http_failures,
        "invalid_responses": invalid_responses,
        "failure_rate": (invalid_predictions + missing_predictions) / len(jobs) if jobs else None,
        "complete_groups": len(complete_groups),
        "incomplete_groups": incomplete_groups,
        "coverage_complete_groups": len(complete_groups) / selected_items if selected_items else None,
        "valid_job_coverage": len(valid_predictions) / len(jobs) if jobs else None,
        "human_tie_items": human_tie_items,
        "prediction_ties": prediction_ties,
        "validation_results": dict(Counter(
            prediction.get("validation_result", "unknown") for prediction in predictions
        )),
    }
    result = {
        "counts": counts,
        "canonical": canonical_metrics,
        "mean_probability_argmax": mean_metrics,
        "latency_ms": {
            "successful_predictions": len(latencies),
            "p50": percentile(latencies, 0.50),
            "p95": percentile(latencies, 0.95),
            "p99": percentile(latencies, 0.99),
        },
        "tokens": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
            "predictions_with_usage": usage_predictions,
        },
        "wall_time_seconds": wall_time,
    }
    if average_metrics is not None:
        result[average_key] = average_metrics
    else:
        result[average_key or ("all_repeats" if groups and groups[0]["repeat"] else "all_orders")] = None
    if repeat_stability is not None:
        result["repeat_noise"] = repeat_stability
    else:
        result["order_sensitivity"] = order_stability
    return result


def summarize(groups, manifest):
    subsets = {}
    overall_groups = sorted(
        groups, key=lambda group: (SUBSET_ORDER.index(group["subset"]), group["uid"])
    )
    for subset in SUBSET_ORDER:
        subset_groups = [group for group in overall_groups if group["subset"] == subset]
        if subset_groups:
            subsets[subset] = _scope_summary(subset_groups)
    summary = {
        "schema_version": SCHEMA_VERSION,
        "run_id": manifest.get("run_id"),
        "suite": manifest.get("suite"),
        "seed": manifest.get("seed"),
        "model": manifest.get("model"),
        "endpoint": manifest.get("endpoint"),
        "template_version": manifest.get("template_version"),
        "prompt_profile": manifest.get("prompt_profile", "r2d2-v1"),
        "git_sha": manifest.get("git_sha"),
        "git_dirty": manifest.get("git_dirty"),
        "dataset": manifest.get("dataset"),
        "subsets": subsets,
        "overall": _scope_summary(overall_groups),
    }
    if manifest.get("suite") in ("standard", "full"):
        overlap_groups = [group for group in overall_groups if group["selection_rank"] < 10]
        summary["repeat_overlap"] = {
            "item_count": len(overlap_groups),
            "subsets": {
                subset: _stability_metrics([group for group in overlap_groups if group["subset"] == subset])
                for subset in SUBSET_ORDER
                if any(group["subset"] == subset for group in overlap_groups)
            },
            "overall": _stability_metrics(overlap_groups),
        }
    else:
        summary["repeat_overlap"] = None
    return summary


def _fmt(value, digits=4):
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def _highest_confidence_errors(groups, limit=20):
    errors = []
    for group in groups:
        job = group["jobs"][0]
        prediction = group["predictions"][0]
        if prediction.get("validation_result") != "ok":
            continue
        old_label = job["reference"]["old_label"]
        if prediction["semantic_choice"] == old_label:
            continue
        errors.append(
            {
                "subset": group["subset"],
                "uid": group["uid"],
                "predicted": prediction["semantic_choice"],
                "old_label": old_label,
                "max_probability": prediction["max_probability"],
                "confidence": prediction.get("confidence"),
                "majority_label": job["reference"]["majority_label"],
                "human_tie": job["reference"].get("human_tie", False),
            }
        )
    errors.sort(
        key=lambda row: (-row["max_probability"], row["subset"], row["uid"])
    )
    return errors[:limit]


def _unstable_items(groups, limit=20):
    rows = [
        group for group in groups if group["item"]["complete"] and group["item"]["pairwise_jsd_max"] is not None
    ]
    rows.sort(
        key=lambda group: (
            -(group["item"]["pairwise_jsd_max"] or 0.0),
            -(group["item"]["winner_disagreement_fraction"] or 0.0),
            group["subset"],
            group["uid"],
        )
    )
    output = []
    for group in rows[:limit]:
        item = group["item"]
        output.append(
            {
                "subset": group["subset"],
                "uid": group["uid"],
                "winner_changed": item["winner_changed"],
                "win_counts": item["win_counts"],
                "pairwise_jsd_mean": item["pairwise_jsd_mean"],
                "pairwise_jsd_max": item["pairwise_jsd_max"],
                "worst_pair": item["worst_pair"],
            }
        )
    return output


def write_report(path, manifest, summary, groups):
    lines = []
    lines.append(f"# ChaosNLI System One benchmark report: {manifest.get('run_id')}")
    lines.append("")
    lines.append(f"- Suite: `{manifest.get('suite')}`")
    lines.append(f"- Seed: `{manifest.get('seed')}`")
    lines.append(f"- Model: `{manifest.get('model')}`")
    lines.append(f"- Endpoint: `{manifest.get('endpoint')}`")
    lines.append(f"- Template version: `{manifest.get('template_version')}`")
    lines.append(f"- Prompt profile: `{manifest.get('prompt_profile', 'r2d2-v1')}`")
    lines.append(f"- Git SHA: `{manifest.get('git_sha')}` (dirty={manifest.get('git_dirty')})")
    lines.append(f"- Started: `{manifest.get('started_at')}`; finished: `{manifest.get('finished_at')}`")
    lines.append(f"- Planned jobs: `{manifest.get('planned_count')}`")
    lines.append("")
    lines.append("## Coverage and failures")
    lines.append("")
    lines.append("| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    scopes = list(summary["subsets"].items()) + [("overall", summary["overall"])]
    for name, scope in scopes:
        counts = scope["counts"]
        lines.append(
            f"| {name} | {counts['selected_items']} | {counts['planned_jobs']} | "
            f"{counts['valid_predictions']} | {counts['invalid_predictions']} | "
            f"{counts['missing_predictions']} | {_fmt(counts['failure_rate'])} | "
            f"{counts['complete_groups']} | {counts['incomplete_groups']} | {counts['human_tie_items']} |"
        )
    lines.append("")
    lines.append("## Canonical order results")
    lines.append("")
    lines.append("| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope["canonical"]
        lines.append(
            f"| {name} | {metrics['evaluated_items']}/{metrics['selected_items']} | "
            f"{_fmt(metrics['accuracy_old_label'])} | {_fmt(metrics['accuracy_majority_label'])} | "
            f"{_fmt(metrics['accuracy_majority_label_non_tied'])} | {_fmt(metrics['brier_old_label'])} | "
            f"{_fmt(metrics['nll_old_label'])} | {_fmt(metrics['jsd_label_dist_mean'])} | "
            f"{_fmt(metrics['ece']['value'])} |"
        )
    average_key = "all_repeats" if manifest.get("suite") == "repeat" else "all_orders"
    lines.append("")
    lines.append(f"## {average_key} results (complete groups only)")
    lines.append("")
    lines.append("| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope.get(average_key)
        if metrics is None:
            lines.append(f"| {name} | n/a | n/a | n/a | n/a | n/a | n/a | n/a |")
            continue
        lines.append(
            f"| {name} | {metrics['complete_groups']}/{scope['counts']['selected_items']} | "
            f"{_fmt(metrics['accuracy_old_label'])} | {_fmt(metrics['accuracy_majority_label'])} | "
            f"{_fmt(metrics['brier_old_label'])} | {_fmt(metrics['nll_old_label'])} | "
            f"{_fmt(metrics['jsd_label_dist_mean'])} | {_fmt(metrics['ece']['value'])} |"
        )
    lines.append("")
    lines.append("## Mean probability vector argmax (offline experiment)")
    lines.append("")
    lines.append("| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope["mean_probability_argmax"]
        lines.append(
            f"| {name} | {metrics['complete_groups']} | {metrics['tie_count']} | "
            f"{_fmt(metrics['accuracy_old_label'])} | {_fmt(metrics['accuracy_majority_label'])} | "
            f"{_fmt(metrics['brier_old_label'])} | {_fmt(metrics['nll_old_label'])} | "
            f"{_fmt(metrics['jsd_label_dist_mean'])} | {_fmt(metrics['ece']['value'])} |"
        )
    stability_key = "repeat_noise" if manifest.get("suite") == "repeat" else "order_sensitivity"
    lines.append("")
    lines.append(f"## {stability_key}")
    lines.append("")
    lines.append("| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope.get(stability_key)
        lines.append(
            f"| {name} | {metrics['complete_groups']} | {metrics['flip_count']} | "
            f"{_fmt(metrics['flip_rate'])} | {_fmt(metrics['winner_disagreement_fraction_mean'])} | "
            f"{_fmt(metrics['pairwise_jsd_mean'])} | {_fmt(metrics['pairwise_jsd_max'])} |"
        )
    lines.append("")
    lines.append("### Winner frequency by displayed position")
    lines.append("")
    lines.append("| Scope | Position | Count | Weighted fraction |")
    lines.append("| --- | --- | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope.get(stability_key)
        for position, row in metrics["winner_frequency_by_displayed_position"].items():
            lines.append(f"| {name} | {position} | {row['count']} | {_fmt(row['fraction'])} |")
    lines.append("")
    lines.append("### Mean probability assigned to old_label by displayed position")
    lines.append("")
    lines.append("| Scope | Position | Count | Weighted mean probability |")
    lines.append("| --- | --- | ---: | ---: |")
    for name, scope in scopes:
        metrics = scope.get(stability_key)
        for position, row in metrics["mean_probability_old_label_by_position"].items():
            lines.append(
                f"| {name} | {position} | {row['count']} | {_fmt(row['mean_probability'])} |"
            )
    if summary.get("repeat_overlap"):
        lines.append("")
        lines.append("## Order sensitivity on repeat-overlap UIDs (first 10 per subset)")
        lines.append("")
        overlap = summary["repeat_overlap"]
        lines.append("| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |")
        lines.append("| --- | ---: | ---: | ---: | ---: | ---: |")
        for name, metrics in list(overlap["subsets"].items()) + [("overall", overlap["overall"])]:
            lines.append(
                f"| {name} | {metrics['complete_groups']} | {_fmt(metrics['flip_rate'])} | "
                f"{_fmt(metrics['winner_disagreement_fraction_mean'])} | "
                f"{_fmt(metrics['pairwise_jsd_mean'])} | {_fmt(metrics['pairwise_jsd_max'])} |"
            )
    lines.append("")
    lines.append("## Latency, tokens and wall time")
    lines.append("")
    lines.append("| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for name, scope in scopes:
        latency = scope["latency_ms"]
        tokens = scope["tokens"]
        lines.append(
            f"| {name} | {latency['successful_predictions']} | {_fmt(latency['p50'], 3)} | "
            f"{_fmt(latency['p95'], 3)} | {_fmt(latency['p99'], 3)} | {tokens['input_tokens']} | "
            f"{tokens['output_tokens']} | {tokens['total_tokens']} | {_fmt(scope['wall_time_seconds'], 3)} |"
        )
    lines.append("")
    lines.append("## ECE bins (canonical order)")
    lines.append("")
    lines.append("| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |")
    lines.append("| --- | --- | ---: | ---: | ---: |")
    for name, scope in scopes:
        for index, row in enumerate(scope["canonical"]["ece"]["bins"]):
            lines.append(
                f"| {name} | [{row['lower']:.1f}, {row['upper']:.1f}] | {row['count']} | "
                f"{_fmt(row['mean_predicted_probability'])} | {_fmt(row['empirical_accuracy'])} |"
            )
    lines.append("")
    lines.append("## 20 most unstable UIDs")
    lines.append("")
    lines.append("| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |")
    lines.append("| --- | --- | --- | --- | ---: | ---: | --- |")
    for row in _unstable_items(groups):
        counts = ", ".join(f"{key}={value}" for key, value in row["win_counts"].items())
        worst = row["worst_pair"]
        if worst is None:
            worst_text = "n/a"
        elif "left_repeat_index" in worst:
            worst_text = f"{worst['left_repeat_index']} vs {worst['right_repeat_index']}: {worst['jsd_bits']:.4f}"
        else:
            worst_text = (
                f"{worst['left_order_index']} vs {worst['right_order_index']}: {worst['jsd_bits']:.4f}"
            )
        lines.append(
            f"| {row['subset']} | `{row['uid']}` | {row['winner_changed']} | {counts} | "
            f"{_fmt(row['pairwise_jsd_mean'])} | {_fmt(row['pairwise_jsd_max'])} | {worst_text} |"
        )
    lines.append("")
    lines.append("## Highest-confidence canonical errors")
    lines.append("")
    lines.append("| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |")
    lines.append("| --- | --- | --- | --- | ---: | ---: | --- |")
    for row in _highest_confidence_errors(groups):
        lines.append(
            f"| {row['subset']} | `{row['uid']}` | {row['predicted']} | {row['old_label']} | "
            f"{_fmt(row['max_probability'])} | {_fmt(row['confidence'])} | {row['human_tie']} |"
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def evaluate_directory(input_dir):
    input_dir = Path(input_dir)
    manifest, plan, _, predictions = load_run(input_dir)
    groups = build_item_rows(plan, predictions)
    items = [group["item"] for group in groups]
    with (input_dir / "items.jsonl").open("w", encoding="utf-8") as handle:
        for item in items:
            handle.write(json.dumps(item, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")
    summary = summarize(groups, manifest)
    (input_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8"
    )
    write_report(input_dir / "report.md", manifest, summary, groups)
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Saved benchmark results directory")
    args = parser.parse_args(argv)
    try:
        evaluate_directory(args.input)
    except (OSError, ValueError, KeyError) as error:
        print(f"evaluate failed: {error}", file=sys.stderr)
        return 1
    print(f"evaluated {args.input}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
