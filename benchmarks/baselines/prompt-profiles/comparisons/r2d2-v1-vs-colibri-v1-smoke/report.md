# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-smoke` | `issue2-colibri-v1-smoke` |
| `prompt_profile` | `r2d2-v1` | `colibri-v1` |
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
| snli | 0.0540 / 0.7305 / +0.6765 | 0.1386 / 1.0085 / +0.8699 | 0.1581 / 0.1086 / -0.0495 | 0.2439 / 0.1223 / -0.1216 | 0.1221 / 0.3168 / +0.1948 |
| mnli_m | 0.9045 / 0.5014 / -0.4030 | 1.5175 / 0.7745 / -0.7429 | 0.2630 / 0.1144 / -0.1487 | 0.4567 / 0.2089 / -0.2478 | 0.4707 / 0.3696 / -0.1011 |
| alphanli | 0.1969 / 0.0002 / -0.1967 | 0.2933 / 0.0082 / -0.2851 | 0.0228 / 0.0571 / +0.0343 | 0.0455 / 0.1070 / +0.0615 | 0.2219 / 0.0081 / -0.2138 |
| overall | 0.3851 / 0.4107 / +0.0256 | 0.6498 / 0.5971 / -0.0527 | 0.1480 / 0.0933 / -0.0546 | 0.4567 / 0.2089 / -0.2478 | 0.2685 / 0.1905 / -0.0780 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 2 | 1.0000 / 0.5000 / -0.5000 | [-1.0000, +0.0000] | 0.3912 / 0.0950 / -0.2961 | 0.9581 / 0.4354 / -0.5227 | 0.6667 / 0.3000 / -0.3667 |
| mnli_m | `order_sensitivity` | 2 | 0.0000 / 0.5000 / +0.5000 | [+0.0000, +1.0000] | 0.0340 / 0.0605 / +0.0264 | 0.1665 / 0.3041 / +0.1377 | 0.0000 / 0.1667 / +0.1667 |
| alphanli | `order_sensitivity` | 2 | 0.0000 / 0.5000 / +0.5000 | [+0.0000, +1.0000] | 0.1269 / 0.4626 / +0.3357 | 0.2533 / 0.9182 / +0.6649 | 0.0000 / 0.5000 / +0.5000 |
| overall | `order_sensitivity` | 6 | 0.3333 / 0.5000 / +0.1667 | [-0.3333, +0.6667] | 0.1840 / 0.2060 / +0.0220 | 0.9581 / 0.9182 / -0.0398 | 0.2222 / 0.3222 / +0.1000 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 0 / 4 / 4 | 0.0000 / 0.3333 / +0.3333 |
| snli | B | 5 / 3 / -2 | 0.4167 / 0.2500 / -0.1667 |
| snli | C | 7 / 5 / -2 | 0.5833 / 0.4167 / -0.1667 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 |
| mnli_m | B | 4 / 3 / -1 | 0.3333 / 0.2500 / -0.0833 |
| mnli_m | C | 4 / 5 / 1 | 0.3333 / 0.4167 / +0.0833 |
| alphanli | A | 2 / 3 / 1 | 0.5000 / 0.7500 / +0.2500 |
| alphanli | B | 2 / 1 / -1 | 0.5000 / 0.2500 / -0.2500 |
| overall | A | 6 / 11 / 5 | 0.2778 / 0.4722 / +0.1944 |
| overall | B | 11 / 7 / -4 | 0.4167 / 0.2500 / -0.1667 |
| overall | C | 11 / 10 / -1 | 0.3056 / 0.2778 / -0.0278 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.1627 / 0.3457 / +0.1830 |
| snli | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4937 / 0.1495 / -0.3441 |
| snli | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5975 / 0.3599 / -0.2376 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5207 / 0.5599 / +0.0392 |
| mnli_m | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6900 / 0.6532 / -0.0368 |
| mnli_m | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6098 / 0.7770 / +0.1672 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7777 / 0.9990 / +0.2213 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.9981 / 0.5030 / -0.4951 |
| overall | A | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5286 / 0.6869 / +0.1583 |
| overall | B | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7659 / 0.4449 / -0.3210 |
| overall | C | 8 / 8 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6036 / 0.5685 / -0.0352 |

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
| snli | 1686 / 1530 / -156 | 140.5000 / 127.5000 / -13.0000 | 12 / 12 / 0 | 312.6826 / 311.0571 / -1.6255 | 315.8577 / 313.0396 / -2.8181 | 316.0820 / 313.2496 / -2.8323 | 7.7460 / 7.5803 / -0.1657 |
| mnli_m | 1620 / 1464 / -156 | 135.0000 / 122.0000 / -13.0000 | 12 / 12 / 0 | 311.5333 / 301.7738 / -9.7595 | 320.7519 / 314.0696 / -6.6823 | 320.7972 / 315.3290 / -5.4682 | 8.6932 / 8.5031 / -0.1902 |
| alphanli | 478 / 426 / -52 | 119.5000 / 106.5000 / -13.0000 | 4 / 4 / 0 | 303.1488 / 282.6719 / -20.4769 | 305.4352 / 294.1210 / -11.3142 | 305.4794 / 295.6117 / -9.8677 | 4.9081 / 4.7813 / -0.1268 |
| overall | 3784 / 3420 / -364 | 135.1429 / 122.1429 / -13.0000 | 28 / 28 / 0 | 310.8657 / 309.1816 / -1.6841 | 320.1738 / 313.1351 / -7.0388 | 320.7807 / 315.0116 / -5.7691 | 8.6932 / 8.5031 / -0.1902 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.6765 (higher is worse; no CI)
  - nll_old_label: point delta +0.8699 (higher is worse; no CI)
  - ece: point delta +0.1948 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]
  - accuracy_majority_label: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]
  - flip_rate: delta -0.5000, 95% bootstrap CI [-1.0000, +0.0000]

### mnli_m

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.1667 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0264 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.1377 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]

### alphanli

- Regressions:
  - jsd_label_dist_mean: point delta +0.0343 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.5000 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.3357 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.6649 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]

### overall

- Regressions:
  - brier_old_label: point delta +0.0256 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.1000 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0220 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.1667, 95% bootstrap CI [-0.5000, +0.0000]
  - accuracy_majority_label: delta -0.1667, 95% bootstrap CI [-0.5000, +0.0000]
  - flip_rate: delta +0.1667, 95% bootstrap CI [-0.3333, +0.6667]
