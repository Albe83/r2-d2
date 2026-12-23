# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-repeat` | `issue2-colibri-v2-repeat` |
| `prompt_profile` | `r2d2-v1` | `colibri-v2` |
| `suite` | `repeat` | `repeat` |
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
- Planned jobs: `600`
- `snli`: `10` items, `200` jobs, jobs per item `[20]`
- `mnli_m`: `10` items, `200` jobs, jobs per item `[20]`
- `alphanli`: `10` items, `200` jobs, jobs per item `[20]`
- Paired bootstrap: `5000` resamples by UID, seed `42`, 95% percentile intervals

## Paired canonical accuracy

| Scope | Paired UIDs | Old A / B / delta | Old delta 95% CI | Majority A / B / delta | Majority delta 95% CI | Old corrected / regressed | Majority corrected / regressed |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| snli | 10 | 0.6000 / 0.6000 / +0.0000 | [+0.0000, +0.0000] | 0.9000 / 0.9000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| mnli_m | 10 | 0.6000 / 0.8000 / +0.2000 | [+0.0000, +0.5000] | 0.5000 / 0.7000 / +0.2000 | [+0.0000, +0.5000] | 2 / 0 | 2 / 0 |
| alphanli | 10 | 0.8000 / 0.9000 / +0.1000 | [+0.0000, +0.3000] | 1.0000 / 0.9000 / -0.1000 | [-0.3000, +0.0000] | 1 / 0 | 0 / 1 |
| overall | 30 | 0.6667 / 0.7667 / +0.1000 | [+0.0000, +0.2000] | 0.8000 / 0.8333 / +0.0333 | [-0.0667, +0.1333] | 3 / 0 | 2 / 1 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7960 / 0.7705 / -0.0254 | 2.5975 / 2.2669 / -0.3306 | 0.0876 / 0.0851 / -0.0024 | 0.2344 / 0.2019 / -0.0326 | 0.4183 / 0.3615 / -0.0568 |
| mnli_m | 0.5596 / 0.3606 / -0.1990 | 1.7512 / 1.2502 / -0.5010 | 0.2059 / 0.1893 / -0.0165 | 0.5106 / 0.5020 / -0.0087 | 0.3633 / 0.2361 / -0.1272 |
| alphanli | 0.2544 / 0.2436 / -0.0108 | 0.4066 / 0.3871 / -0.0195 | 0.0327 / 0.0540 / +0.0213 | 0.1603 / 0.1828 / +0.0225 | 0.1707 / 0.1875 / +0.0168 |
| overall | 0.5367 / 0.4582 / -0.0784 | 1.5851 / 1.3014 / -0.2837 | 0.1087 / 0.1095 / +0.0008 | 0.5106 / 0.5020 / -0.0087 | 0.3174 / 0.2462 / -0.0712 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `repeat_noise` | 10 | 0.1000 / 0.0000 / -0.1000 | [-0.3000, +0.0000] | 0.0059 / 0.0026 / -0.0033 | 0.2419 / 0.0591 / -0.1828 | 0.0505 / 0.0000 / -0.0505 |
| mnli_m | `repeat_noise` | 10 | 0.2000 / 0.1000 / -0.1000 | [-0.3000, +0.0000] | 0.0217 / 0.0121 / -0.0096 | 0.2595 / 0.2838 / +0.0244 | 0.0458 / 0.0189 / -0.0268 |
| alphanli | `repeat_noise` | 10 | 0.2000 / 0.3000 / +0.1000 | [-0.2000, +0.4000] | 0.0174 / 0.0234 / +0.0060 | 0.5175 / 0.4274 / -0.0901 | 0.0916 / 0.1105 / +0.0189 |
| overall | `repeat_noise` | 30 | 0.1667 / 0.1333 / -0.0333 | [-0.1667, +0.1000] | 0.0150 / 0.0127 / -0.0023 | 0.5175 / 0.4274 / -0.0901 | 0.0626 / 0.0432 / -0.0195 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 20 / 20 / 0 | 0.1000 / 0.1000 / +0.0000 |
| snli | B | 168 / 160 / -8 | 0.8400 / 0.8000 / -0.0400 |
| snli | C | 12 / 20 / 8 | 0.0600 / 0.1000 / +0.0400 |
| mnli_m | A | 63 / 80 / 17 | 0.3150 / 0.4000 / +0.0850 |
| mnli_m | B | 99 / 82 / -17 | 0.4950 / 0.4100 / -0.0850 |
| mnli_m | C | 38 / 38 / 0 | 0.1900 / 0.1900 / +0.0000 |
| alphanli | A | 64 / 58 / -6 | 0.3200 / 0.2900 / -0.0300 |
| alphanli | B | 136 / 142 / 6 | 0.6800 / 0.7100 / +0.0300 |
| overall | A | 147 / 158 / 11 | 0.2450 / 0.2633 / +0.0183 |
| overall | B | 403 / 384 / -19 | 0.6717 / 0.6400 / -0.0317 |
| overall | C | 50 / 58 / 8 | 0.0833 / 0.0967 / +0.0133 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 20 / 20 / 0 | 0.1000 / 0.1000 / +0.0000 | 0.9953 / 0.9999 / +0.0046 |
| snli | B | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.9901 / 0.9632 / -0.0269 |
| snli | C | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.1261 / 0.1727 / +0.0466 |
| mnli_m | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.5872 / 0.7717 / +0.1845 |
| mnli_m | B | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.8702 / 0.9325 / +0.0624 |
| mnli_m | C | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.5509 / 0.5465 / -0.0044 |
| alphanli | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.6064 / 0.5435 / -0.0630 |
| alphanli | B | 120 / 120 / 0 | 0.6000 / 0.6000 / +0.0000 | 0.8851 / 0.9054 / +0.0203 |
| overall | A | 180 / 180 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.6411 / 0.6956 / +0.0545 |
| overall | B | 260 / 260 / 0 | 0.4333 / 0.4333 / +0.0000 | 0.9140 / 0.9294 / +0.0155 |
| overall | C | 160 / 160 / 0 | 0.2667 / 0.2667 / +0.0000 | 0.2854 / 0.3129 / +0.0274 |

## Failures (A / B / delta)

| Scope | Valid | Invalid | Missing | HTTP failures | Invalid responses | Failure rate | Complete / incomplete groups |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 200 / 200 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 10/10, 0/0 |
| mnli_m | 200 / 200 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 10/10, 0/0 |
| alphanli | 200 / 200 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 10/10, 0/0 |
| overall | 600 / 600 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 30/30, 0/0 |

## Tokens, latency and wall time (A / B / delta)

| Scope | Prompt tokens | Prompt tokens / valid | Output tokens | p50 ms | p95 ms | p99 ms | Wall time s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 28060 / 26860 / -1200 | 140.3000 / 134.3000 / -6.0000 | 200 / 200 / 0 | 313.6956 / 311.7518 / -1.9438 | 320.6188 / 319.7372 / -0.8815 | 323.2392 / 328.3505 / +5.1114 | 167.1149 / 164.2505 / -2.8644 |
| mnli_m | 30200 / 29000 / -1200 | 151.0000 / 145.0000 / -6.0000 | 200 / 200 / 0 | 310.3651 / 305.2040 / -5.1611 | 323.5717 / 319.1350 / -4.4366 | 325.8226 / 334.6261 / +8.8036 | 167.0869 / 164.2196 / -2.8673 |
| alphanli | 22760 / 21560 / -1200 | 113.8000 / 107.8000 / -6.0000 | 200 / 200 / 0 | 295.0990 / 283.2236 / -11.8754 | 313.8878 / 303.9442 / -9.9436 | 316.3870 / 306.5702 / -9.8168 | 166.7163 / 163.6074 / -3.1089 |
| overall | 81020 / 77420 / -3600 | 135.0333 / 129.0333 / -6.0000 | 600 / 600 / 0 | 308.7931 / 302.5839 / -6.2093 | 321.5248 / 318.6608 / -2.8640 | 324.3206 / 329.2024 / +4.8818 | 168.6679 / 165.7594 / -2.9085 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - p99_ms: point delta +5.1114 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta -0.1000, 95% bootstrap CI [-0.3000, +0.0000]

### mnli_m

- Regressions:
  - pairwise_jsd_max: point delta +0.0244 (higher is worse; no CI)
  - p99_ms: point delta +8.8036 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.2000, 95% bootstrap CI [+0.0000, +0.5000]
  - accuracy_majority_label: delta +0.2000, 95% bootstrap CI [+0.0000, +0.5000]
  - flip_rate: delta -0.1000, 95% bootstrap CI [-0.3000, +0.0000]

### alphanli

- Regressions:
  - jsd_label_dist_mean: point delta +0.0213 (higher is worse; no CI)
  - ece: point delta +0.0168 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0189 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0060 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [+0.0000, +0.3000]
  - accuracy_majority_label: delta -0.1000, 95% bootstrap CI [-0.3000, +0.0000]
  - flip_rate: delta +0.1000, 95% bootstrap CI [-0.2000, +0.4000]

### overall

- Regressions:
  - jsd_label_dist_mean: point delta +0.0008 (higher is worse; no CI)
  - p99_ms: point delta +4.8818 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [+0.0000, +0.2000]
  - accuracy_majority_label: delta +0.0333, 95% bootstrap CI [-0.0667, +0.1333]
  - flip_rate: delta -0.0333, 95% bootstrap CI [-0.1667, +0.1000]
