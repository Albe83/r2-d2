# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-smoke` | `issue2-cole-v1-smoke` |
| `prompt_profile` | `r2d2-v1` | `cole-v1` |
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
| snli | 2 | 1.0000 / 0.5000 / -0.5000 | [-1.0000, +0.0000] | 0.5000 / 0.0000 / -0.5000 | [-1.0000, +0.0000] | 0 / 1 | 0 / 1 |
| mnli_m | 2 | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| alphanli | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| overall | 6 | 0.8333 / 0.6667 / -0.1667 | [-0.5000, +0.0000] | 0.6667 / 0.5000 / -0.1667 | [-0.5000, +0.0000] | 0 / 1 | 0 / 1 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.0540 / 0.6557 / +0.6017 | 0.1386 / 0.8793 / +0.7407 | 0.1581 / 0.4173 / +0.2592 | 0.2439 / 0.6588 / +0.4149 | 0.1221 / 0.4477 / +0.3256 |
| mnli_m | 0.9045 / 0.8636 / -0.0408 | 1.5175 / 1.4972 / -0.0203 | 0.2630 / 0.2201 / -0.0429 | 0.4567 / 0.4157 / -0.0410 | 0.4707 / 0.3599 / -0.1109 |
| alphanli | 0.1969 / 0.0159 / -0.1810 | 0.2933 / 0.0673 / -0.2259 | 0.0228 / 0.0046 / -0.0182 | 0.0455 / 0.0092 / -0.0364 | 0.2219 / 0.0630 / -0.1589 |
| overall | 0.3851 / 0.5117 / +0.1266 | 0.6498 / 0.8146 / +0.1648 | 0.1480 / 0.2140 / +0.0660 | 0.4567 / 0.6588 / +0.2021 | 0.2685 / 0.2482 / -0.0203 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0.3912 / 0.3419 / -0.0493 | 0.9581 / 0.9279 / -0.0302 | 0.6667 / 0.6667 / +0.0000 |
| mnli_m | `order_sensitivity` | 2 | 0.0000 / 0.5000 / +0.5000 | [+0.0000, +1.0000] | 0.0340 / 0.1638 / +0.1297 | 0.1665 / 0.7786 / +0.6121 | 0.0000 / 0.2667 / +0.2667 |
| alphanli | `order_sensitivity` | 2 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.1269 / 0.0226 / -0.1042 | 0.2533 / 0.0452 / -0.2081 | 0.0000 / 0.0000 / +0.0000 |
| overall | `order_sensitivity` | 6 | 0.3333 / 0.5000 / +0.1667 | [+0.0000, +0.5000] | 0.1840 / 0.1761 / -0.0079 | 0.9581 / 0.9279 / -0.0302 | 0.2222 / 0.3111 / +0.0889 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 0 / 4 / 4 | 0.0000 / 0.3333 / +0.3333 |
| snli | B | 5 / 1 / -4 | 0.4167 / 0.0833 / -0.3333 |
| snli | C | 7 / 7 / 0 | 0.5833 / 0.5833 / +0.0000 |
| mnli_m | A | 4 / 3 / -1 | 0.3333 / 0.2500 / -0.0833 |
| mnli_m | B | 4 / 3 / -1 | 0.3333 / 0.2500 / -0.0833 |
| mnli_m | C | 4 / 6 / 2 | 0.3333 / 0.5000 / +0.1667 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 |
| overall | A | 6 / 9 / 3 | 0.2778 / 0.3611 / +0.0833 |
| overall | B | 11 / 6 / -5 | 0.4167 / 0.2778 / -0.1389 |
| overall | C | 11 / 13 / 2 | 0.3056 / 0.3611 / +0.0556 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.1627 / 0.4526 / +0.2899 |
| snli | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4937 / 0.1835 / -0.3102 |
| snli | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5975 / 0.6975 / +0.1000 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5207 / 0.4734 / -0.0473 |
| mnli_m | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6900 / 0.5259 / -0.1641 |
| mnli_m | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6098 / 0.9035 / +0.2937 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7777 / 0.9370 / +0.1592 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.9981 / 0.8331 / -0.1649 |
| overall | A | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5286 / 0.6661 / +0.1376 |
| overall | B | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7659 / 0.5597 / -0.2062 |
| overall | C | 8 / 8 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6036 / 0.8005 / +0.1969 |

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
| snli | 1686 / 1626 / -60 | 140.5000 / 135.5000 / -5.0000 | 12 / 12 / 0 | 312.6826 / 310.2203 / -2.4624 | 315.8577 / 315.0584 / -0.7993 | 316.0820 / 315.3760 / -0.7059 | 7.7460 / 7.7286 / -0.0174 |
| mnli_m | 1620 / 1560 / -60 | 135.0000 / 130.0000 / -5.0000 | 12 / 12 / 0 | 311.5333 / 312.5251 / +0.9918 | 320.7519 / 333.5724 / +12.8205 | 320.7972 / 344.2089 / +23.4117 | 8.6932 / 8.6695 / -0.0237 |
| alphanli | 478 / 458 / -20 | 119.5000 / 114.5000 / -5.0000 | 4 / 4 / 0 | 303.1488 / 297.3831 / -5.7657 | 305.4352 / 307.7014 / +2.2663 | 305.4794 / 308.3405 / +2.8611 | 4.9081 / 4.9204 / +0.0123 |
| overall | 3784 / 3644 / -140 | 135.1429 / 130.1429 / -5.0000 | 28 / 28 / 0 | 310.8657 / 308.6194 / -2.2463 | 320.1738 / 320.3402 / +0.1663 | 320.7807 / 340.3411 / +19.5603 | 8.6932 / 8.6695 / -0.0237 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.6017 (higher is worse; no CI)
  - nll_old_label: point delta +0.7407 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.2592 (higher is worse; no CI)
  - ece: point delta +0.3256 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]
  - accuracy_majority_label: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### mnli_m

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.2667 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.1297 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.6121 (higher is worse; no CI)
  - p50_ms: point delta +0.9918 (higher is worse; no CI)
  - p95_ms: point delta +12.8205 (higher is worse; no CI)
  - p99_ms: point delta +23.4117 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]

### alphanli

- Regressions:
  - p95_ms: point delta +2.2663 (higher is worse; no CI)
  - p99_ms: point delta +2.8611 (higher is worse; no CI)
  - wall_time_seconds: point delta +0.0123 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### overall

- Regressions:
  - brier_old_label: point delta +0.1266 (higher is worse; no CI)
  - nll_old_label: point delta +0.1648 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0660 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0889 (higher is worse; no CI)
  - p95_ms: point delta +0.1663 (higher is worse; no CI)
  - p99_ms: point delta +19.5603 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.1667, 95% bootstrap CI [-0.5000, +0.0000]
  - accuracy_majority_label: delta -0.1667, 95% bootstrap CI [-0.5000, +0.0000]
  - flip_rate: delta +0.1667, 95% bootstrap CI [+0.0000, +0.5000]
