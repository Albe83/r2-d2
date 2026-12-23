# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-colibri-v1-smoke` | `issue2-colibri-v2-smoke` |
| `prompt_profile` | `colibri-v1` | `colibri-v2` |
| `suite` | `smoke` | `smoke` |
| `seed` | `42` | `42` |
| `model` | `qwen4-35b` | `qwen4-35b` |
| `endpoint` | `http://127.0.0.1:8082/v1/systemone` | `http://127.0.0.1:8082/v1/systemone` |
| `template_version` | `systemone-choice-v1` | `systemone-choice-v1` |
| `backend_build` | `unknown` | `unknown` |
| `quantization` | `IQ3_XXS` | `IQ3_XXS` |
| `sampling` | `{'temperature': 1.0, 'top_k': 0, 'top_p': 1.0, 'min_p': 0.0, 'repeat_penalty': 1.0}` | `{'temperature': 1.0, 'top_k': 0, 'top_p': 1.0, 'min_p': 0.0, 'repeat_penalty': 1.0}` |
| `git_sha` | `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` | `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` |
| `git_dirty` | `False` | `False` |

## Plan compatibility

- Identical UIDs, orders, letter maps and repeat counts: `True`
- Planned jobs: `28`
- `snli`: `2` items, `12` jobs, jobs per item `[6]`
- `mnli_m`: `2` items, `12` jobs, jobs per item `[6]`
- `alphanli`: `2` items, `4` jobs, jobs per item `[2]`
- Paired bootstrap: `5000` resamples by UID, seed `42`, 95% percentile intervals

## Paired canonical accuracy

| Scope | Paired UIDs | Old A / B / delta | Old delta 95% CI | Majority A / B / delta | Majority delta 95% CI | Old corrected / regressed | Majority corrected / regressed |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| snli | 2 | 0.5000 / 1.0000 / +0.5000 | [+0.0000, +1.0000] | 0.0000 / 0.5000 / +0.5000 | [+0.0000, +1.0000] | 1 / 0 | 1 / 0 |
| mnli_m | 2 | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| alphanli | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| overall | 6 | 0.6667 / 0.8333 / +0.1667 | [+0.0000, +0.5000] | 0.5000 / 0.6667 / +0.1667 | [+0.0000, +0.5000] | 1 / 0 | 1 / 0 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7305 / 0.0822 / -0.6483 | 1.0085 / 0.2180 / -0.7905 | 0.1086 / 0.0872 / -0.0214 | 0.1223 / 0.1438 / +0.0215 | 0.3168 / 0.1933 / -0.1235 |
| mnli_m | 0.5014 / 0.5350 / +0.0336 | 0.7745 / 0.7730 / -0.0016 | 0.1144 / 0.1518 / +0.0375 | 0.2089 / 0.2306 / +0.0217 | 0.3696 / 0.3334 / -0.0363 |
| alphanli | 0.0002 / 0.0011 / +0.0008 | 0.0082 / 0.0165 / +0.0083 | 0.0571 / 0.0295 / -0.0276 | 0.1070 / 0.0589 / -0.0481 | 0.0081 / 0.0162 / +0.0081 |
| overall | 0.4107 / 0.2061 / -0.2046 | 0.5971 / 0.3358 / -0.2613 | 0.0933 / 0.0895 / -0.0039 | 0.2089 / 0.2306 / +0.0217 | 0.1905 / 0.1810 / -0.0095 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 2 | 0.5000 / 1.0000 / +0.5000 | [+0.0000, +1.0000] | 0.0950 / 0.1610 / +0.0660 | 0.4354 / 0.5181 / +0.0828 | 0.3000 / 0.4667 / +0.1667 |
| mnli_m | `order_sensitivity` | 2 | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0.0605 / 0.1093 / +0.0488 | 0.3041 / 0.6912 / +0.3871 | 0.1667 / 0.1667 / +0.0000 |
| alphanli | `order_sensitivity` | 2 | 0.5000 / 0.0000 / -0.5000 | [-1.0000, +0.0000] | 0.4626 / 0.0001 / -0.4624 | 0.9182 / 0.0002 / -0.9180 | 0.5000 / 0.0000 / -0.5000 |
| overall | `order_sensitivity` | 6 | 0.5000 / 0.5000 / +0.0000 | [-0.5000, +0.5000] | 0.2060 / 0.0901 / -0.1159 | 0.9182 / 0.6912 / -0.2270 | 0.3222 / 0.2111 / -0.1111 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 |
| snli | B | 3 / 5 / 2 | 0.2500 / 0.4167 / +0.1667 |
| snli | C | 5 / 3 / -2 | 0.4167 / 0.2500 / -0.1667 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 |
| mnli_m | B | 3 / 3 / 0 | 0.2500 / 0.2500 / +0.0000 |
| mnli_m | C | 5 / 5 / 0 | 0.4167 / 0.4167 / +0.0000 |
| alphanli | A | 3 / 2 / -1 | 0.7500 / 0.5000 / -0.2500 |
| alphanli | B | 1 / 2 / 1 | 0.2500 / 0.5000 / +0.2500 |
| overall | A | 11 / 10 / -1 | 0.4722 / 0.3889 / -0.0833 |
| overall | B | 7 / 10 / 3 | 0.2500 / 0.3889 / +0.1389 |
| overall | C | 10 / 8 / -2 | 0.2778 / 0.2222 / -0.0556 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.3457 / 0.2290 / -0.1167 |
| snli | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.1495 / 0.3980 / +0.2485 |
| snli | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.3599 / 0.3342 / -0.0257 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5599 / 0.5568 / -0.0030 |
| mnli_m | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6532 / 0.5628 / -0.0904 |
| mnli_m | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.7770 / 0.7206 / -0.0564 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.9990 / 0.9838 / -0.0153 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.5030 / 0.9868 / +0.4838 |
| overall | A | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6869 / 0.6461 / -0.0408 |
| overall | B | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.4449 / 0.6974 / +0.2525 |
| overall | C | 8 / 8 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.5685 / 0.5274 / -0.0411 |

## Failures (A / B / delta)

| Scope | Valid | Invalid | Missing | HTTP failures | Invalid responses | Failure rate | Complete / incomplete groups |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 12 / 12 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 2/2, 0/0 |
| mnli_m | 12 / 12 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 2/2, 0/0 |
| alphanli | 4 / 4 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 2/2, 0/0 |
| overall | 28 / 28 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 6/6, 0/0 |

## Tokens, latency and wall time (A / B / delta)

| Scope | Prompt tokens | Prompt tokens / valid | Output tokens | p50 ms | p95 ms | p99 ms | Wall time s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 1530 / 1614 / 84 | 127.5000 / 134.5000 / +7.0000 | 12 / 12 / 0 | 311.0571 / 316.8583 / +5.8011 | 313.0396 / 329.1549 / +16.1153 | 313.2496 / 329.3905 / +16.1408 | 7.5803 / 7.7278 / +0.1476 |
| mnli_m | 1464 / 1548 / 84 | 122.0000 / 129.0000 / +7.0000 | 12 / 12 / 0 | 301.7738 / 305.5228 / +3.7490 | 314.0696 / 316.4353 / +2.3657 | 315.3290 / 317.3406 / +2.0116 | 8.5031 / 8.6541 / +0.1511 |
| alphanli | 426 / 454 / 28 | 106.5000 / 113.5000 / +7.0000 | 4 / 4 / 0 | 282.6719 / 292.2967 / +9.6248 | 294.1210 / 298.6466 / +4.5257 | 295.6117 / 298.7932 / +3.1815 | 4.7813 / 4.8433 / +0.0620 |
| overall | 3420 / 3616 / 196 | 122.1429 / 129.1429 / +7.0000 | 28 / 28 / 0 | 309.1816 / 309.6248 / +0.4432 | 313.1351 / 328.6612 / +15.5261 | 315.0116 / 329.3048 / +14.2932 | 8.5031 / 8.6541 / +0.1511 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.1667 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0660 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0828 (higher is worse; no CI)
  - prompt_input_tokens: point delta +84.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +5.8011 (higher is worse; no CI)
  - p95_ms: point delta +16.1153 (higher is worse; no CI)
  - p99_ms: point delta +16.1408 (higher is worse; no CI)
  - wall_time_seconds: point delta +0.1476 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]
  - accuracy_majority_label: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]
  - flip_rate: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]

### mnli_m

- Regressions:
  - brier_old_label: point delta +0.0336 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0375 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0488 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.3871 (higher is worse; no CI)
  - prompt_input_tokens: point delta +84.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +3.7490 (higher is worse; no CI)
  - p95_ms: point delta +2.3657 (higher is worse; no CI)
  - p99_ms: point delta +2.0116 (higher is worse; no CI)
  - wall_time_seconds: point delta +0.1511 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### alphanli

- Regressions:
  - brier_old_label: point delta +0.0008 (higher is worse; no CI)
  - nll_old_label: point delta +0.0083 (higher is worse; no CI)
  - ece: point delta +0.0081 (higher is worse; no CI)
  - prompt_input_tokens: point delta +28.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +9.6248 (higher is worse; no CI)
  - p95_ms: point delta +4.5257 (higher is worse; no CI)
  - p99_ms: point delta +3.1815 (higher is worse; no CI)
  - wall_time_seconds: point delta +0.0620 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]

### overall

- Regressions:
  - prompt_input_tokens: point delta +196.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +0.4432 (higher is worse; no CI)
  - p95_ms: point delta +15.5261 (higher is worse; no CI)
  - p99_ms: point delta +14.2932 (higher is worse; no CI)
  - wall_time_seconds: point delta +0.1511 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1667, 95% bootstrap CI [+0.0000, +0.5000]
  - accuracy_majority_label: delta +0.1667, 95% bootstrap CI [+0.0000, +0.5000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.5000, +0.5000]
