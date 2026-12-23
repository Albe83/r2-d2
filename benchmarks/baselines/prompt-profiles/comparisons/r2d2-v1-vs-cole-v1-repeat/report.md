# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-repeat` | `issue2-cole-v1-repeat` |
| `prompt_profile` | `r2d2-v1` | `cole-v1` |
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
| snli | 10 | 0.6000 / 0.7000 / +0.1000 | [-0.3000, +0.5000] | 0.9000 / 0.4000 / -0.5000 | [-0.8000, -0.2000] | 3 / 2 | 0 / 5 |
| mnli_m | 10 | 0.6000 / 0.5000 / -0.1000 | [-0.4000, +0.2000] | 0.5000 / 0.6000 / +0.1000 | [-0.2000, +0.4000] | 1 / 2 | 2 / 1 |
| alphanli | 10 | 0.8000 / 0.8000 / +0.0000 | [+0.0000, +0.0000] | 1.0000 / 1.0000 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| overall | 30 | 0.6667 / 0.6667 / +0.0000 | [-0.2000, +0.1667] | 0.8000 / 0.6667 / -0.1333 | [-0.3000, +0.0333] | 4 / 4 | 2 / 6 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7960 / 0.5408 / -0.2551 | 2.5975 / 0.9475 / -1.6500 | 0.0876 / 0.1911 / +0.1035 | 0.2344 / 0.5308 / +0.2964 | 0.4183 / 0.3012 / -0.1170 |
| mnli_m | 0.5596 / 0.8320 / +0.2724 | 1.7512 / 2.2236 / +0.4725 | 0.2059 / 0.2759 / +0.0700 | 0.5106 / 0.7310 / +0.2204 | 0.3633 / 0.3734 / +0.0101 |
| alphanli | 0.2544 / 0.4270 / +0.1726 | 0.4066 / 0.9251 / +0.5185 | 0.0327 / 0.0797 / +0.0470 | 0.1603 / 0.2528 / +0.0925 | 0.1707 / 0.2620 / +0.0913 |
| overall | 0.5367 / 0.5999 / +0.0633 | 1.5851 / 1.3654 / -0.2197 | 0.1087 / 0.1822 / +0.0735 | 0.5106 / 0.7310 / +0.2204 | 0.3174 / 0.2537 / -0.0638 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `repeat_noise` | 10 | 0.1000 / 0.5000 / +0.4000 | [+0.0000, +0.8000] | 0.0059 / 0.0287 / +0.0229 | 0.2419 / 0.5334 / +0.2915 | 0.0505 / 0.1674 / +0.1168 |
| mnli_m | `repeat_noise` | 10 | 0.2000 / 0.2000 / +0.0000 | [-0.3000, +0.3000] | 0.0217 / 0.0399 / +0.0181 | 0.2595 / 0.6383 / +0.3788 | 0.0458 / 0.0816 / +0.0358 |
| alphanli | `repeat_noise` | 10 | 0.2000 / 0.2000 / +0.0000 | [-0.3000, +0.3000] | 0.0174 / 0.0200 / +0.0026 | 0.5175 / 0.4357 / -0.0818 | 0.0916 / 0.0963 / +0.0047 |
| overall | `repeat_noise` | 30 | 0.1667 / 0.3000 / +0.1333 | [-0.0667, +0.3333] | 0.0150 / 0.0295 / +0.0145 | 0.5175 / 0.6383 / +0.1207 | 0.0626 / 0.1151 / +0.0525 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 20 / 8 / -12 | 0.1000 / 0.0400 / -0.0600 |
| snli | B | 168 / 90 / -78 | 0.8400 / 0.4500 / -0.3900 |
| snli | C | 12 / 102 / 90 | 0.0600 / 0.5100 / +0.4500 |
| mnli_m | A | 63 / 47 / -16 | 0.3150 / 0.2350 / -0.0800 |
| mnli_m | B | 99 / 76 / -23 | 0.4950 / 0.3800 / -0.1150 |
| mnli_m | C | 38 / 77 / 39 | 0.1900 / 0.3850 / +0.1950 |
| alphanli | A | 64 / 75 / 11 | 0.3200 / 0.3750 / +0.0550 |
| alphanli | B | 136 / 125 / -11 | 0.6800 / 0.6250 / -0.0550 |
| overall | A | 147 / 130 / -17 | 0.2450 / 0.2167 / -0.0283 |
| overall | B | 403 / 291 / -112 | 0.6717 / 0.4850 / -0.1867 |
| overall | C | 50 / 179 / 129 | 0.0833 / 0.2983 / +0.2150 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 20 / 20 / 0 | 0.1000 / 0.1000 / +0.0000 | 0.9953 / 0.4225 / -0.5728 |
| snli | B | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.9901 / 0.6616 / -0.3285 |
| snli | C | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.1261 / 0.5181 / +0.3920 |
| mnli_m | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.5872 / 0.3659 / -0.2213 |
| mnli_m | B | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.8702 / 0.8256 / -0.0446 |
| mnli_m | C | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.5509 / 0.4241 / -0.1268 |
| alphanli | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.6064 / 0.6081 / +0.0017 |
| alphanli | B | 120 / 120 / 0 | 0.6000 / 0.6000 / +0.0000 | 0.8851 / 0.7835 / -0.1016 |
| overall | A | 180 / 180 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.6411 / 0.4799 / -0.1613 |
| overall | B | 260 / 260 / 0 | 0.4333 / 0.4333 / +0.0000 | 0.9140 / 0.7557 / -0.1583 |
| overall | C | 160 / 160 / 0 | 0.2667 / 0.2667 / +0.0000 | 0.2854 / 0.4829 / +0.1974 |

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
| snli | 28060 / 27060 / -1000 | 140.3000 / 135.3000 / -5.0000 | 200 / 200 / 0 | 313.6956 / 311.4162 / -2.2794 | 320.6188 / 319.6849 / -0.9339 | 323.2392 / 328.0685 / +4.8293 | 167.1149 / 165.1565 / -1.9584 |
| mnli_m | 30200 / 29200 / -1000 | 151.0000 / 146.0000 / -5.0000 | 200 / 200 / 0 | 310.3651 / 305.1632 / -5.2019 | 323.5717 / 323.6016 / +0.0299 | 325.8226 / 327.2549 / +1.4323 | 167.0869 / 165.1423 / -1.9445 |
| alphanli | 22760 / 21760 / -1000 | 113.8000 / 108.8000 / -5.0000 | 200 / 200 / 0 | 295.0990 / 285.2904 / -9.8086 | 313.8878 / 306.9226 / -6.9652 | 316.3870 / 317.2147 / +0.8277 | 166.7163 / 164.5227 / -2.1937 |
| overall | 81020 / 78020 / -3000 | 135.0333 / 130.0333 / -5.0000 | 600 / 600 / 0 | 308.7931 / 302.7782 / -6.0149 | 321.5248 / 320.4003 / -1.1245 | 324.3206 / 326.8928 / +2.5722 | 168.6679 / 166.6744 / -1.9935 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - accuracy_majority_label: delta -0.5000, 95% bootstrap CI [-0.8000, -0.2000]
  - jsd_label_dist_mean: point delta +0.1035 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.1168 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0229 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.2915 (higher is worse; no CI)
  - p99_ms: point delta +4.8293 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [-0.3000, +0.5000]
  - flip_rate: delta +0.4000, 95% bootstrap CI [+0.0000, +0.8000]

### mnli_m

- Regressions:
  - brier_old_label: point delta +0.2724 (higher is worse; no CI)
  - nll_old_label: point delta +0.4725 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0700 (higher is worse; no CI)
  - ece: point delta +0.0101 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0358 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0181 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.3788 (higher is worse; no CI)
  - p95_ms: point delta +0.0299 (higher is worse; no CI)
  - p99_ms: point delta +1.4323 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.1000, 95% bootstrap CI [-0.4000, +0.2000]
  - accuracy_majority_label: delta +0.1000, 95% bootstrap CI [-0.2000, +0.4000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.3000, +0.3000]

### alphanli

- Regressions:
  - brier_old_label: point delta +0.1726 (higher is worse; no CI)
  - nll_old_label: point delta +0.5185 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0470 (higher is worse; no CI)
  - ece: point delta +0.0913 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0047 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0026 (higher is worse; no CI)
  - p99_ms: point delta +0.8277 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.3000, +0.3000]

### overall

- Regressions:
  - brier_old_label: point delta +0.0633 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0735 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0525 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0145 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.1207 (higher is worse; no CI)
  - p99_ms: point delta +2.5722 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [-0.2000, +0.1667]
  - accuracy_majority_label: delta -0.1333, 95% bootstrap CI [-0.3000, +0.0333]
  - flip_rate: delta +0.1333, 95% bootstrap CI [-0.0667, +0.3333]
