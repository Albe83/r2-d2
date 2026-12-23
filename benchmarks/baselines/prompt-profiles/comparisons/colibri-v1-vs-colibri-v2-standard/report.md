# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-colibri-v1-standard` | `issue2-colibri-v2-standard` |
| `prompt_profile` | `colibri-v1` | `colibri-v2` |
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
| snli | 100 | 0.6400 / 0.6100 / -0.0300 | [-0.1100, +0.0500] | 0.7100 / 0.8100 / +0.1000 | [+0.0200, +0.1800] | 7 / 10 | 14 / 4 |
| mnli_m | 100 | 0.6200 / 0.6200 / +0.0000 | [-0.1000, +0.1100] | 0.6300 / 0.5500 / -0.0800 | [-0.1900, +0.0200] | 15 / 15 | 11 / 19 |
| alphanli | 100 | 0.7700 / 0.7900 / +0.0200 | [-0.0700, +0.1100] | 0.7900 / 0.8100 / +0.0200 | [-0.0700, +0.1100] | 11 / 9 | 11 / 9 |
| overall | 300 | 0.6767 / 0.6733 / -0.0033 | [-0.0567, +0.0500] | 0.7100 / 0.7233 / +0.0133 | [-0.0400, +0.0667] | 33 / 34 | 36 / 32 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.5519 / 0.6276 / +0.0756 | 1.2034 / 1.6023 / +0.3988 | 0.0917 / 0.1022 / +0.0105 | 0.6639 / 0.6308 / -0.0331 | 0.2064 / 0.2819 / +0.0755 |
| mnli_m | 0.5508 / 0.5628 / +0.0120 | 1.1309 / 1.3490 / +0.2181 | 0.1429 / 0.1874 / +0.0445 | 0.6643 / 0.5566 / -0.1078 | 0.1520 / 0.2197 / +0.0677 |
| alphanli | 0.3661 / 0.3283 / -0.0378 | 0.7699 / 0.8106 / +0.0407 | 0.1064 / 0.0982 / -0.0082 | 0.8822 / 0.8776 / -0.0045 | 0.1504 / 0.1370 / -0.0135 |
| overall | 0.4896 / 0.5062 / +0.0166 | 1.0348 / 1.2540 / +0.2192 | 0.1137 / 0.1293 / +0.0156 | 0.8822 / 0.8776 / -0.0045 | 0.1587 / 0.2065 / +0.0478 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.4200 / 0.3300 / -0.0900 | [-0.1800, +0.0000] | 0.1230 / 0.0826 / -0.0404 | 0.8785 / 0.9059 / +0.0274 | 0.2060 / 0.1433 / -0.0627 |
| mnli_m | `order_sensitivity` | 100 | 0.6000 / 0.5600 / -0.0400 | [-0.1400, +0.0600] | 0.1657 / 0.1742 / +0.0085 | 0.9872 / 0.9851 / -0.0021 | 0.3073 / 0.2713 / -0.0360 |
| alphanli | `order_sensitivity` | 100 | 0.2700 / 0.1900 / -0.0800 | [-0.1700, +0.0200] | 0.1990 / 0.1353 / -0.0637 | 0.9915 / 0.9479 / -0.0436 | 0.2700 / 0.1900 / -0.0800 |
| overall | `order_sensitivity` | 300 | 0.4300 / 0.3600 / -0.0700 | [-0.1234, -0.0133] | 0.1626 / 0.1307 / -0.0319 | 0.9915 / 0.9851 / -0.0064 | 0.2611 / 0.2016 / -0.0596 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 168 / 196 / 28 | 0.2800 / 0.3267 / +0.0467 |
| snli | B | 177 / 204 / 27 | 0.2950 / 0.3400 / +0.0450 |
| snli | C | 255 / 200 / -55 | 0.4250 / 0.3333 / -0.0917 |
| mnli_m | A | 170 / 138 / -32 | 0.2833 / 0.2300 / -0.0533 |
| mnli_m | B | 154 / 214 / 60 | 0.2567 / 0.3567 / +0.1000 |
| mnli_m | C | 276 / 248 / -28 | 0.4600 / 0.4133 / -0.0467 |
| alphanli | A | 123 / 89 / -34 | 0.6150 / 0.4450 / -0.1700 |
| alphanli | B | 77 / 111 / 34 | 0.3850 / 0.5550 / +0.1700 |
| overall | A | 461 / 423 / -38 | 0.3928 / 0.3339 / -0.0589 |
| overall | B | 408 / 529 / 121 | 0.3122 / 0.4172 / +0.1050 |
| overall | C | 531 / 448 / -83 | 0.2950 / 0.2489 / -0.0461 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4930 / 0.5566 / +0.0636 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5272 / 0.6027 / +0.0755 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6932 / 0.5853 / -0.1079 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4901 / 0.4383 / -0.0518 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4993 / 0.6369 / +0.1377 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.7290 / 0.7048 / -0.0243 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.8804 / 0.7330 / -0.1475 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.6662 / 0.8452 / +0.1790 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6582 / 0.5984 / -0.0598 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5788 / 0.7164 / +0.1376 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.7111 / 0.6450 / -0.0661 |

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
| snli | 76416 / 80616 / 4200 | 127.3600 / 134.3600 / +7.0000 | 600 / 600 / 0 | 307.9429 / 311.5852 / +3.6423 | 317.6390 / 321.1462 / +3.5072 | 320.7667 / 332.6391 / +11.8724 | 419.2519 / 424.2576 / +5.0056 |
| mnli_m | 82248 / 86448 / 4200 | 137.0800 / 144.0800 / +7.0000 | 600 / 600 / 0 | 306.4140 / 308.9657 / +2.5516 | 318.6534 / 322.8254 / +4.1719 | 324.6269 / 333.0920 / +8.4652 | 418.6625 / 423.7145 / +5.0521 |
| alphanli | 21056 / 22456 / 1400 | 105.2800 / 112.2800 / +7.0000 | 200 / 200 / 0 | 284.7484 / 293.6136 / +8.8652 | 310.2505 / 322.6600 / +12.4095 | 321.3102 / 334.2213 / +12.9112 | 420.1507 / 425.1959 / +5.0453 |
| overall | 179720 / 189520 / 9800 | 128.3714 / 135.3714 / +7.0000 | 1400 / 1400 / 0 | 305.8711 / 309.7698 / +3.8987 | 317.7609 / 322.5348 / +4.7738 | 323.3280 / 333.0920 / +9.7640 | 421.3991 / 426.4072 / +5.0081 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.0756 (higher is worse; no CI)
  - nll_old_label: point delta +0.3988 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0105 (higher is worse; no CI)
  - ece: point delta +0.0755 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0274 (higher is worse; no CI)
  - prompt_input_tokens: point delta +4200.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +3.6423 (higher is worse; no CI)
  - p95_ms: point delta +3.5072 (higher is worse; no CI)
  - p99_ms: point delta +11.8724 (higher is worse; no CI)
  - wall_time_seconds: point delta +5.0056 (higher is worse; no CI)
- Improvements:
  - accuracy_majority_label: delta +0.1000, 95% bootstrap CI [+0.0200, +0.1800]
- Uncertain:
  - accuracy_old_label: delta -0.0300, 95% bootstrap CI [-0.1100, +0.0500]
  - flip_rate: delta -0.0900, 95% bootstrap CI [-0.1800, +0.0000]

### mnli_m

- Regressions:
  - brier_old_label: point delta +0.0120 (higher is worse; no CI)
  - nll_old_label: point delta +0.2181 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0445 (higher is worse; no CI)
  - ece: point delta +0.0677 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0085 (higher is worse; no CI)
  - prompt_input_tokens: point delta +4200.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +2.5516 (higher is worse; no CI)
  - p95_ms: point delta +4.1719 (higher is worse; no CI)
  - p99_ms: point delta +8.4652 (higher is worse; no CI)
  - wall_time_seconds: point delta +5.0521 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [-0.1000, +0.1100]
  - accuracy_majority_label: delta -0.0800, 95% bootstrap CI [-0.1900, +0.0200]
  - flip_rate: delta -0.0400, 95% bootstrap CI [-0.1400, +0.0600]

### alphanli

- Regressions:
  - nll_old_label: point delta +0.0407 (higher is worse; no CI)
  - prompt_input_tokens: point delta +1400.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +8.8652 (higher is worse; no CI)
  - p95_ms: point delta +12.4095 (higher is worse; no CI)
  - p99_ms: point delta +12.9112 (higher is worse; no CI)
  - wall_time_seconds: point delta +5.0453 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0200, 95% bootstrap CI [-0.0700, +0.1100]
  - accuracy_majority_label: delta +0.0200, 95% bootstrap CI [-0.0700, +0.1100]
  - flip_rate: delta -0.0800, 95% bootstrap CI [-0.1700, +0.0200]

### overall

- Regressions:
  - brier_old_label: point delta +0.0166 (higher is worse; no CI)
  - nll_old_label: point delta +0.2192 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0156 (higher is worse; no CI)
  - ece: point delta +0.0478 (higher is worse; no CI)
  - prompt_input_tokens: point delta +9800.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +3.8987 (higher is worse; no CI)
  - p95_ms: point delta +4.7738 (higher is worse; no CI)
  - p99_ms: point delta +9.7640 (higher is worse; no CI)
  - wall_time_seconds: point delta +5.0081 (higher is worse; no CI)
- Improvements:
  - flip_rate: delta -0.0700, 95% bootstrap CI [-0.1234, -0.0133]
- Uncertain:
  - accuracy_old_label: delta -0.0033, 95% bootstrap CI [-0.0567, +0.0500]
  - accuracy_majority_label: delta +0.0133, 95% bootstrap CI [-0.0400, +0.0667]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.3000 / 0.2000 / -0.1000 | [-0.4000, +0.2000] | 0.0811 / 0.0442 / -0.0369 | 0.7124 / 0.4557 / -0.2567 | 0.1200 / 0.0867 / -0.0333 |
| mnli_m | 10 | 0.5000 / 0.5000 / +0.0000 | [+0.0000, +0.0000] | 0.1198 / 0.1583 / +0.0385 | 0.7374 / 0.8285 / +0.0911 | 0.2333 / 0.2600 / +0.0267 |
| alphanli | 10 | 0.3000 / 0.2000 / -0.1000 | [-0.5000, +0.2000] | 0.2273 / 0.0980 / -0.1293 | 0.9915 / 0.3378 / -0.6536 | 0.3000 / 0.2000 / -0.1000 |
| overall | 30 | 0.3667 / 0.3000 / -0.0667 | [-0.2333, +0.1000] | 0.1427 / 0.1002 / -0.0426 | 0.9915 / 0.8285 / -0.1630 | 0.2178 / 0.1822 / -0.0356 |
