# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-smoke` | `issue2-colibri-v2-smoke` |
| `prompt_profile` | `r2d2-v1` | `colibri-v2` |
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
| snli | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| mnli_m | 2 | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| alphanli | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| overall | 6 | 0.8333 / 0.8333 / +0.0000 | [+0.0000, +0.0000] | 0.6667 / 0.6667 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.0540 / 0.0822 / +0.0282 | 0.1386 / 0.2180 / +0.0794 | 0.1581 / 0.0872 / -0.0709 | 0.2439 / 0.1438 / -0.1001 | 0.1221 / 0.1933 / +0.0713 |
| mnli_m | 0.9045 / 0.5350 / -0.3695 | 1.5175 / 0.7730 / -0.7445 | 0.2630 / 0.1518 / -0.1112 | 0.4567 / 0.2306 / -0.2261 | 0.4707 / 0.3334 / -0.1374 |
| alphanli | 0.1969 / 0.0011 / -0.1959 | 0.2933 / 0.0165 / -0.2768 | 0.0228 / 0.0295 / +0.0067 | 0.0455 / 0.0589 / +0.0134 | 0.2219 / 0.0162 / -0.2057 |
| overall | 0.3851 / 0.2061 / -0.1790 | 0.6498 / 0.3358 / -0.3140 | 0.1480 / 0.0895 / -0.0585 | 0.4567 / 0.2306 / -0.2261 | 0.2685 / 0.1810 / -0.0875 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 2 | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0.3912 / 0.1610 / -0.2302 | 0.9581 / 0.5181 / -0.4399 | 0.6667 / 0.4667 / -0.2000 |
| mnli_m | `order_sensitivity` | 2 | 0.0000 / 0.5000 / +0.5000 | [+0.0000, +1.0000] | 0.0340 / 0.1093 / +0.0752 | 0.1665 / 0.6912 / +0.5248 | 0.0000 / 0.1667 / +0.1667 |
| alphanli | `order_sensitivity` | 2 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.1269 / 0.0001 / -0.1267 | 0.2533 / 0.0002 / -0.2531 | 0.0000 / 0.0000 / +0.0000 |
| overall | `order_sensitivity` | 6 | 0.3333 / 0.5000 / +0.1667 | [+0.0000, +0.5000] | 0.1840 / 0.0901 / -0.0939 | 0.9581 / 0.6912 / -0.2668 | 0.2222 / 0.2111 / -0.0111 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 0 / 4 / 4 | 0.0000 / 0.3333 / +0.3333 |
| snli | B | 5 / 5 / 0 | 0.4167 / 0.4167 / +0.0000 |
| snli | C | 7 / 3 / -4 | 0.5833 / 0.2500 / -0.3333 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 |
| mnli_m | B | 4 / 3 / -1 | 0.3333 / 0.2500 / -0.0833 |
| mnli_m | C | 4 / 5 / 1 | 0.3333 / 0.4167 / +0.0833 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 |
| overall | A | 6 / 10 / 4 | 0.2778 / 0.3889 / +0.1111 |
| overall | B | 11 / 10 / -1 | 0.4167 / 0.3889 / -0.0278 |
| overall | C | 11 / 8 / -3 | 0.3056 / 0.2222 / -0.0833 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.1627 / 0.2290 / +0.0663 |
| snli | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4937 / 0.3980 / -0.0957 |
| snli | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5975 / 0.3342 / -0.2633 |
| mnli_m | A | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5207 / 0.5568 / +0.0361 |
| mnli_m | B | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6900 / 0.5628 / -0.1272 |
| mnli_m | C | 4 / 4 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6098 / 0.7206 / +0.1108 |
| alphanli | A | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7777 / 0.9838 / +0.2060 |
| alphanli | B | 2 / 2 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.9981 / 0.9868 / -0.0112 |
| overall | A | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5286 / 0.6461 / +0.1176 |
| overall | B | 10 / 10 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7659 / 0.6974 / -0.0685 |
| overall | C | 8 / 8 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6036 / 0.5274 / -0.0762 |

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
| snli | 1686 / 1614 / -72 | 140.5000 / 134.5000 / -6.0000 | 12 / 12 / 0 | 312.6826 / 316.8583 / +4.1756 | 315.8577 / 329.1549 / +13.2972 | 316.0820 / 329.3905 / +13.3085 | 7.7460 / 7.7278 / -0.0181 |
| mnli_m | 1620 / 1548 / -72 | 135.0000 / 129.0000 / -6.0000 | 12 / 12 / 0 | 311.5333 / 305.5228 / -6.0105 | 320.7519 / 316.4353 / -4.3166 | 320.7972 / 317.3406 / -3.4566 | 8.6932 / 8.6541 / -0.0391 |
| alphanli | 478 / 454 / -24 | 119.5000 / 113.5000 / -6.0000 | 4 / 4 / 0 | 303.1488 / 292.2967 / -10.8521 | 305.4352 / 298.6466 / -6.7886 | 305.4794 / 298.7932 / -6.6861 | 4.9081 / 4.8433 / -0.0648 |
| overall | 3784 / 3616 / -168 | 135.1429 / 129.1429 / -6.0000 | 28 / 28 / 0 | 310.8657 / 309.6248 / -1.2409 | 320.1738 / 328.6612 / +8.4873 | 320.7807 / 329.3048 / +8.5241 | 8.6932 / 8.6541 / -0.0391 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.0282 (higher is worse; no CI)
  - nll_old_label: point delta +0.0794 (higher is worse; no CI)
  - ece: point delta +0.0713 (higher is worse; no CI)
  - p50_ms: point delta +4.1756 (higher is worse; no CI)
  - p95_ms: point delta +13.2972 (higher is worse; no CI)
  - p99_ms: point delta +13.3085 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### mnli_m

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.1667 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0752 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.5248 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.5000, 95% bootstrap CI [+0.0000, +1.0000]

### alphanli

- Regressions:
  - jsd_label_dist_mean: point delta +0.0067 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### overall

- Regressions:
  - p95_ms: point delta +8.4873 (higher is worse; no CI)
  - p99_ms: point delta +8.5241 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.1667, 95% bootstrap CI [+0.0000, +0.5000]
