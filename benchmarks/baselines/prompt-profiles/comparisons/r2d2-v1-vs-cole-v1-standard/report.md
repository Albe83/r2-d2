# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-standard` | `issue2-cole-v1-standard` |
| `prompt_profile` | `r2d2-v1` | `cole-v1` |
| `suite` | `standard` | `standard` |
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
- Planned jobs: `1400`
- `snli`: `100` items, `600` jobs, jobs per item `[6]`
- `mnli_m`: `100` items, `600` jobs, jobs per item `[6]`
- `alphanli`: `100` items, `200` jobs, jobs per item `[2]`
- Paired bootstrap: `5000` resamples by UID, seed `42`, 95% percentile intervals

## Paired canonical accuracy

| Scope | Paired UIDs | Old A / B / delta | Old delta 95% CI | Majority A / B / delta | Majority delta 95% CI | Old corrected / regressed | Majority corrected / regressed |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| snli | 100 | 0.6000 / 0.6000 / +0.0000 | [-0.1000, +0.1000] | 0.7700 / 0.7100 / -0.0600 | [-0.1700, +0.0500] | 13 / 13 | 13 / 19 |
| mnli_m | 100 | 0.6400 / 0.5400 / -0.1000 | [-0.2100, +0.0100] | 0.6300 / 0.5500 / -0.0800 | [-0.1900, +0.0300] | 12 / 22 | 12 / 20 |
| alphanli | 100 | 0.7200 / 0.7400 / +0.0200 | [-0.0600, +0.1000] | 0.7800 / 0.8000 / +0.0200 | [-0.0600, +0.1000] | 10 / 8 | 10 / 8 |
| overall | 300 | 0.6533 / 0.6267 / -0.0267 | [-0.0867, +0.0300] | 0.7267 / 0.6867 / -0.0400 | [-0.1000, +0.0167] | 35 / 43 | 35 / 47 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7431 / 0.6604 / -0.0826 | 2.1465 / 1.6467 / -0.4998 | 0.1427 / 0.1655 / +0.0228 | 0.6994 / 0.9553 / +0.2558 | 0.3369 / 0.2125 / -0.1244 |
| mnli_m | 0.5642 / 0.7464 / +0.1822 | 1.2032 / 1.8941 / +0.6909 | 0.1648 / 0.2433 / +0.0785 | 0.5065 / 0.8572 / +0.3507 | 0.2171 / 0.3116 / +0.0946 |
| alphanli | 0.4405 / 0.4582 / +0.0177 | 0.8409 / 1.1268 / +0.2860 | 0.1251 / 0.1263 / +0.0012 | 0.8665 / 0.8774 / +0.0109 | 0.2141 / 0.2453 / +0.0312 |
| overall | 0.5826 / 0.6217 / +0.0391 | 1.3969 / 1.5559 / +0.1590 | 0.1442 / 0.1784 / +0.0342 | 0.8665 / 0.9553 / +0.0888 | 0.2454 / 0.2535 / +0.0081 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.3400 / 0.5600 / +0.2200 | [+0.1100, +0.3300] | 0.1033 / 0.1985 / +0.0952 | 0.9682 / 0.9865 / +0.0183 | 0.1633 / 0.2893 / +0.1260 |
| mnli_m | `order_sensitivity` | 100 | 0.4400 / 0.7300 / +0.2900 | [+0.2000, +0.3800] | 0.1106 / 0.2850 / +0.1744 | 0.8933 / 0.9918 / +0.0985 | 0.1967 / 0.4007 / +0.2040 |
| alphanli | `order_sensitivity` | 100 | 0.3100 / 0.2000 / -0.1100 | [-0.2100, -0.0100] | 0.2105 / 0.1607 / -0.0498 | 0.9275 / 0.9267 / -0.0008 | 0.3100 / 0.2000 / -0.1100 |
| overall | `order_sensitivity` | 300 | 0.3633 / 0.4967 / +0.1333 | [+0.0700, +0.1967] | 0.1415 / 0.2147 / +0.0733 | 0.9682 / 0.9918 / +0.0236 | 0.2233 / 0.2967 / +0.0733 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 165 / 148 / -17 | 0.2750 / 0.2467 / -0.0283 |
| snli | B | 204 / 154 / -50 | 0.3400 / 0.2567 / -0.0833 |
| snli | C | 231 / 298 / 67 | 0.3850 / 0.4967 / +0.1117 |
| mnli_m | A | 169 / 133 / -36 | 0.2817 / 0.2217 / -0.0600 |
| mnli_m | B | 198 / 157 / -41 | 0.3300 / 0.2617 / -0.0683 |
| mnli_m | C | 233 / 310 / 77 | 0.3883 / 0.5167 / +0.1283 |
| alphanli | A | 81 / 94 / 13 | 0.4050 / 0.4700 / +0.0650 |
| alphanli | B | 119 / 106 / -13 | 0.5950 / 0.5300 / -0.0650 |
| overall | A | 415 / 375 / -40 | 0.3206 / 0.3128 / -0.0078 |
| overall | B | 521 / 417 / -104 | 0.4217 / 0.3494 / -0.0722 |
| overall | C | 464 / 608 / 144 | 0.2578 / 0.3378 / +0.0800 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4783 / 0.4388 / -0.0395 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5999 / 0.4952 / -0.1048 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6339 / 0.7370 / +0.1031 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5294 / 0.4315 / -0.0979 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6200 / 0.4326 / -0.1874 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.7110 / 0.7632 / +0.0522 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.6300 / 0.7442 / +0.1142 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.8477 / 0.8102 / -0.0375 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5579 / 0.5676 / +0.0097 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7118 / 0.6123 / -0.0995 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6724 / 0.7501 / +0.0776 |

## Failures (A / B / delta)

| Scope | Valid | Invalid | Missing | HTTP failures | Invalid responses | Failure rate | Complete / incomplete groups |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 600 / 600 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 100/100, 0/0 |
| mnli_m | 600 / 600 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 100/100, 0/0 |
| alphanli | 200 / 200 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 100/100, 0/0 |
| overall | 1400 / 1400 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 / 0.0000 / +0.0000 | 300/300, 0/0 |

## Tokens, latency and wall time (A / B / delta)

| Scope | Prompt tokens | Prompt tokens / valid | Output tokens | p50 ms | p95 ms | p99 ms | Wall time s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snli | 84216 / 81216 / -3000 | 140.3600 / 135.3600 / -5.0000 | 600 / 600 / 0 | 312.7333 / 310.6251 / -2.1082 | 320.8798 / 319.2098 / -1.6700 | 323.7926 / 328.8794 / +5.0868 | 422.7548 / 424.6269 / +1.8721 |
| mnli_m | 90048 / 87048 / -3000 | 150.0800 / 145.0800 / -5.0000 | 600 / 600 / 0 | 296.5015 / 306.7476 / +10.2461 | 321.2136 / 323.4388 / +2.2252 | 324.3405 / 367.3246 / +42.9841 | 422.1457 / 424.0824 / +1.9367 |
| alphanli | 23656 / 22656 / -1000 | 118.2800 / 113.2800 / -5.0000 | 200 / 200 / 0 | 310.3416 / 302.1817 / -8.1599 | 334.9556 / 329.4438 / -5.5118 | 339.0647 / 335.9990 / -3.0657 | 423.7089 / 425.5571 / +1.8482 |
| overall | 197920 / 190920 / -7000 | 141.3714 / 136.3714 / -5.0000 | 1400 / 1400 / 0 | 310.0236 / 309.0188 / -1.0048 | 321.6774 / 322.8591 / +1.1816 | 334.0629 / 336.0653 / +2.0024 | 424.9194 / 426.7995 / +1.8801 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - flip_rate: delta +0.2200, 95% bootstrap CI [+0.1100, +0.3300]
  - jsd_label_dist_mean: point delta +0.0228 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.1260 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0952 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0183 (higher is worse; no CI)
  - p99_ms: point delta +5.0868 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.8721 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [-0.1000, +0.1000]
  - accuracy_majority_label: delta -0.0600, 95% bootstrap CI [-0.1700, +0.0500]

### mnli_m

- Regressions:
  - flip_rate: delta +0.2900, 95% bootstrap CI [+0.2000, +0.3800]
  - brier_old_label: point delta +0.1822 (higher is worse; no CI)
  - nll_old_label: point delta +0.6909 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0785 (higher is worse; no CI)
  - ece: point delta +0.0946 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.2040 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.1744 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0985 (higher is worse; no CI)
  - p50_ms: point delta +10.2461 (higher is worse; no CI)
  - p95_ms: point delta +2.2252 (higher is worse; no CI)
  - p99_ms: point delta +42.9841 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.9367 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.1000, 95% bootstrap CI [-0.2100, +0.0100]
  - accuracy_majority_label: delta -0.0800, 95% bootstrap CI [-0.1900, +0.0300]

### alphanli

- Regressions:
  - brier_old_label: point delta +0.0177 (higher is worse; no CI)
  - nll_old_label: point delta +0.2860 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0012 (higher is worse; no CI)
  - ece: point delta +0.0312 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.8482 (higher is worse; no CI)
- Improvements:
  - flip_rate: delta -0.1100, 95% bootstrap CI [-0.2100, -0.0100]
- Uncertain:
  - accuracy_old_label: delta +0.0200, 95% bootstrap CI [-0.0600, +0.1000]
  - accuracy_majority_label: delta +0.0200, 95% bootstrap CI [-0.0600, +0.1000]

### overall

- Regressions:
  - flip_rate: delta +0.1333, 95% bootstrap CI [+0.0700, +0.1967]
  - brier_old_label: point delta +0.0391 (higher is worse; no CI)
  - nll_old_label: point delta +0.1590 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0342 (higher is worse; no CI)
  - ece: point delta +0.0081 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0733 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0733 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0236 (higher is worse; no CI)
  - p95_ms: point delta +1.1816 (higher is worse; no CI)
  - p99_ms: point delta +2.0024 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.8801 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.0267, 95% bootstrap CI [-0.0867, +0.0300]
  - accuracy_majority_label: delta -0.0400, 95% bootstrap CI [-0.1000, +0.0167]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.2000 / 0.5000 / +0.3000 | [+0.0975, +0.6000] | 0.0754 / 0.1967 / +0.1213 | 0.8926 / 0.9317 / +0.0391 | 0.1200 / 0.2533 / +0.1333 |
| mnli_m | 10 | 0.5000 / 0.7000 / +0.2000 | [+0.0000, +0.5000] | 0.1196 / 0.2563 / +0.1368 | 0.7053 / 0.9464 / +0.2411 | 0.2333 / 0.3600 / +0.1267 |
| alphanli | 10 | 0.2000 / 0.3000 / +0.1000 | [-0.2000, +0.4000] | 0.0979 / 0.2766 / +0.1787 | 0.4225 / 0.8436 / +0.4211 | 0.2000 / 0.3000 / +0.1000 |
| overall | 30 | 0.3000 / 0.5000 / +0.2000 | [+0.0333, +0.3667] | 0.0976 / 0.2432 / +0.1456 | 0.8926 / 0.9464 / +0.0537 | 0.1844 / 0.3044 / +0.1200 |
