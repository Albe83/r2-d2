# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-repeat` | `issue2-colibri-v1-repeat` |
| `prompt_profile` | `r2d2-v1` | `colibri-v1` |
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
| snli | 10 | 0.6000 / 0.4000 / -0.2000 | [-0.5000, +0.0000] | 0.9000 / 0.7000 / -0.2000 | [-0.5000, +0.0000] | 0 / 2 | 0 / 2 |
| mnli_m | 10 | 0.6000 / 0.7000 / +0.1000 | [-0.2000, +0.4000] | 0.5000 / 0.8000 / +0.3000 | [+0.0000, +0.6000] | 2 / 1 | 3 / 0 |
| alphanli | 10 | 0.8000 / 0.8000 / +0.0000 | [-0.3000, +0.3000] | 1.0000 / 0.8000 / -0.2000 | [-0.5000, +0.0000] | 1 / 1 | 0 / 2 |
| overall | 30 | 0.6667 / 0.6333 / -0.0333 | [-0.2000, +0.1333] | 0.8000 / 0.7667 / -0.0333 | [-0.2000, +0.1333] | 3 / 4 | 3 / 4 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7960 / 0.7372 / -0.0588 | 2.5975 / 1.2067 / -1.3908 | 0.0876 / 0.1102 / +0.0227 | 0.2344 / 0.3638 / +0.1294 | 0.4183 / 0.4018 / -0.0164 |
| mnli_m | 0.5596 / 0.4824 / -0.0771 | 1.7512 / 1.4234 / -0.3277 | 0.2059 / 0.1229 / -0.0830 | 0.5106 / 0.3044 / -0.2062 | 0.3633 / 0.2549 / -0.1084 |
| alphanli | 0.2544 / 0.3929 / +0.1385 | 0.4066 / 1.1870 / +0.7804 | 0.0327 / 0.1163 / +0.0836 | 0.1603 / 0.5488 / +0.3885 | 0.1707 / 0.2109 / +0.0401 |
| overall | 0.5367 / 0.5375 / +0.0008 | 1.5851 / 1.2724 / -0.3127 | 0.1087 / 0.1165 / +0.0078 | 0.5106 / 0.5488 / +0.0382 | 0.3174 / 0.1874 / -0.1301 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `repeat_noise` | 10 | 0.1000 / 0.3000 / +0.2000 | [-0.2000, +0.6000] | 0.0059 / 0.0267 / +0.0208 | 0.2419 / 0.4027 / +0.1608 | 0.0505 / 0.1084 / +0.0579 |
| mnli_m | `repeat_noise` | 10 | 0.2000 / 0.1000 / -0.1000 | [-0.4000, +0.2000] | 0.0217 / 0.0179 / -0.0038 | 0.2595 / 0.3924 / +0.1329 | 0.0458 / 0.0358 / -0.0100 |
| alphanli | `repeat_noise` | 10 | 0.2000 / 0.4000 / +0.2000 | [-0.3000, +0.6000] | 0.0174 / 0.0338 / +0.0163 | 0.5175 / 0.6411 / +0.1235 | 0.0916 / 0.0895 / -0.0021 |
| overall | `repeat_noise` | 30 | 0.1667 / 0.2667 / +0.1000 | [-0.1333, +0.3333] | 0.0150 / 0.0261 / +0.0111 | 0.5175 / 0.6411 / +0.1235 | 0.0626 / 0.0779 / +0.0153 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 20 / 47 / 27 | 0.1000 / 0.2350 / +0.1350 |
| snli | B | 168 / 124 / -44 | 0.8400 / 0.6200 / -0.2200 |
| snli | C | 12 / 29 / 17 | 0.0600 / 0.1450 / +0.0850 |
| mnli_m | A | 63 / 102 / 39 | 0.3150 / 0.5100 / +0.1950 |
| mnli_m | B | 99 / 56 / -43 | 0.4950 / 0.2800 / -0.2150 |
| mnli_m | C | 38 / 42 / 4 | 0.1900 / 0.2100 / +0.0200 |
| alphanli | A | 64 / 126 / 62 | 0.3200 / 0.6300 / +0.3100 |
| alphanli | B | 136 / 74 / -62 | 0.6800 / 0.3700 / -0.3100 |
| overall | A | 147 / 275 / 128 | 0.2450 / 0.4583 / +0.2133 |
| overall | B | 403 / 254 / -149 | 0.6717 / 0.4233 / -0.2483 |
| overall | C | 50 / 71 / 21 | 0.0833 / 0.1183 / +0.0350 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 20 / 20 / 0 | 0.1000 / 0.1000 / +0.0000 | 0.9953 / 1.0000 / +0.0047 |
| snli | B | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.9901 / 0.7202 / -0.2699 |
| snli | C | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.1261 / 0.2996 / +0.1735 |
| mnli_m | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.5872 / 0.6506 / +0.0633 |
| mnli_m | B | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.8702 / 0.5701 / -0.3001 |
| mnli_m | C | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.5509 / 0.6197 / +0.0687 |
| alphanli | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.6064 / 0.9292 / +0.3228 |
| alphanli | B | 120 / 120 / 0 | 0.6000 / 0.6000 / +0.0000 | 0.8851 / 0.5738 / -0.3112 |
| overall | A | 180 / 180 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.6411 / 0.8132 / +0.1721 |
| overall | B | 260 / 260 / 0 | 0.4333 / 0.4333 / +0.0000 | 0.9140 / 0.6180 / -0.2960 |
| overall | C | 160 / 160 / 0 | 0.2667 / 0.2667 / +0.0000 | 0.2854 / 0.4196 / +0.1342 |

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
| snli | 28060 / 25460 / -2600 | 140.3000 / 127.3000 / -13.0000 | 200 / 200 / 0 | 313.6956 / 309.3267 / -4.3689 | 320.6188 / 316.4161 / -4.2026 | 323.2392 / 321.8715 / -1.3677 | 167.1149 / 164.4594 / -2.6555 |
| mnli_m | 30200 / 27600 / -2600 | 151.0000 / 138.0000 / -13.0000 | 200 / 200 / 0 | 310.3651 / 308.8675 / -1.4975 | 323.5717 / 318.9764 / -4.5953 | 325.8226 / 320.5298 / -5.2928 | 167.0869 / 164.4447 / -2.6421 |
| alphanli | 22760 / 20160 / -2600 | 113.8000 / 100.8000 / -13.0000 | 200 / 200 / 0 | 295.0990 / 280.1152 / -14.9838 | 313.8878 / 296.9087 / -16.9791 | 316.3870 / 299.2893 / -17.0977 | 166.7163 / 163.8465 / -2.8699 |
| overall | 81020 / 73220 / -7800 | 135.0333 / 122.0333 / -13.0000 | 600 / 600 / 0 | 308.7931 / 300.0237 / -8.7694 | 321.5248 / 317.4472 / -4.0776 | 324.3206 / 320.0044 / -4.3163 | 168.6679 / 165.9453 / -2.7226 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - jsd_label_dist_mean: point delta +0.0227 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0579 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0208 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.1608 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.2000, 95% bootstrap CI [-0.5000, +0.0000]
  - accuracy_majority_label: delta -0.2000, 95% bootstrap CI [-0.5000, +0.0000]
  - flip_rate: delta +0.2000, 95% bootstrap CI [-0.2000, +0.6000]

### mnli_m

- Regressions:
  - pairwise_jsd_max: point delta +0.1329 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [-0.2000, +0.4000]
  - accuracy_majority_label: delta +0.3000, 95% bootstrap CI [+0.0000, +0.6000]
  - flip_rate: delta -0.1000, 95% bootstrap CI [-0.4000, +0.2000]

### alphanli

- Regressions:
  - brier_old_label: point delta +0.1385 (higher is worse; no CI)
  - nll_old_label: point delta +0.7804 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0836 (higher is worse; no CI)
  - ece: point delta +0.0401 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0163 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.1235 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [-0.3000, +0.3000]
  - accuracy_majority_label: delta -0.2000, 95% bootstrap CI [-0.5000, +0.0000]
  - flip_rate: delta +0.2000, 95% bootstrap CI [-0.3000, +0.6000]

### overall

- Regressions:
  - brier_old_label: point delta +0.0008 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0078 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0153 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0111 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.1235 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.0333, 95% bootstrap CI [-0.2000, +0.1333]
  - accuracy_majority_label: delta -0.0333, 95% bootstrap CI [-0.2000, +0.1333]
  - flip_rate: delta +0.1000, 95% bootstrap CI [-0.1333, +0.3333]
