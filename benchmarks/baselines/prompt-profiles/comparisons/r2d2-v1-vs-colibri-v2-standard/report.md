# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-standard` | `issue2-colibri-v2-standard` |
| `prompt_profile` | `r2d2-v1` | `colibri-v2` |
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
| snli | 100 | 0.6000 / 0.6100 / +0.0100 | [-0.0600, +0.0800] | 0.7700 / 0.8100 / +0.0400 | [-0.0300, +0.1100] | 7 / 6 | 9 / 5 |
| mnli_m | 100 | 0.6400 / 0.6200 / -0.0200 | [-0.1100, +0.0800] | 0.6300 / 0.5500 / -0.0800 | [-0.1700, +0.0100] | 11 / 13 | 8 / 16 |
| alphanli | 100 | 0.7200 / 0.7900 / +0.0700 | [-0.0100, +0.1500] | 0.7800 / 0.8100 / +0.0300 | [-0.0500, +0.1200] | 13 / 6 | 11 / 8 |
| overall | 300 | 0.6533 / 0.6733 / +0.0200 | [-0.0300, +0.0667] | 0.7267 / 0.7233 / -0.0033 | [-0.0533, +0.0433] | 31 / 25 | 28 / 29 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7431 / 0.6276 / -0.1155 | 2.1465 / 1.6023 / -0.5443 | 0.1427 / 0.1022 / -0.0405 | 0.6994 / 0.6308 / -0.0687 | 0.3369 / 0.2819 / -0.0549 |
| mnli_m | 0.5642 / 0.5628 / -0.0014 | 1.2032 / 1.3490 / +0.1458 | 0.1648 / 0.1874 / +0.0226 | 0.5065 / 0.5566 / +0.0501 | 0.2171 / 0.2197 / +0.0026 |
| alphanli | 0.4405 / 0.3283 / -0.1122 | 0.8409 / 0.8106 / -0.0303 | 0.1251 / 0.0982 / -0.0269 | 0.8665 / 0.8776 / +0.0111 | 0.2141 / 0.1370 / -0.0771 |
| overall | 0.5826 / 0.5062 / -0.0764 | 1.3969 / 1.2540 / -0.1429 | 0.1442 / 0.1293 / -0.0149 | 0.8665 / 0.8776 / +0.0111 | 0.2454 / 0.2065 / -0.0389 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.3400 / 0.3300 / -0.0100 | [-0.1100, +0.0900] | 0.1033 / 0.0826 / -0.0207 | 0.9682 / 0.9059 / -0.0623 | 0.1633 / 0.1433 / -0.0200 |
| mnli_m | `order_sensitivity` | 100 | 0.4400 / 0.5600 / +0.1200 | [+0.0200, +0.2200] | 0.1106 / 0.1742 / +0.0636 | 0.8933 / 0.9851 / +0.0918 | 0.1967 / 0.2713 / +0.0747 |
| alphanli | `order_sensitivity` | 100 | 0.3100 / 0.1900 / -0.1200 | [-0.2200, -0.0200] | 0.2105 / 0.1353 / -0.0752 | 0.9275 / 0.9479 / +0.0204 | 0.3100 / 0.1900 / -0.1200 |
| overall | `order_sensitivity` | 300 | 0.3633 / 0.3600 / -0.0033 | [-0.0633, +0.0567] | 0.1415 / 0.1307 / -0.0108 | 0.9682 / 0.9851 / +0.0169 | 0.2233 / 0.2016 / -0.0218 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 165 / 196 / 31 | 0.2750 / 0.3267 / +0.0517 |
| snli | B | 204 / 204 / 0 | 0.3400 / 0.3400 / +0.0000 |
| snli | C | 231 / 200 / -31 | 0.3850 / 0.3333 / -0.0517 |
| mnli_m | A | 169 / 138 / -31 | 0.2817 / 0.2300 / -0.0517 |
| mnli_m | B | 198 / 214 / 16 | 0.3300 / 0.3567 / +0.0267 |
| mnli_m | C | 233 / 248 / 15 | 0.3883 / 0.4133 / +0.0250 |
| alphanli | A | 81 / 89 / 8 | 0.4050 / 0.4450 / +0.0400 |
| alphanli | B | 119 / 111 / -8 | 0.5950 / 0.5550 / -0.0400 |
| overall | A | 415 / 423 / 8 | 0.3206 / 0.3339 / +0.0133 |
| overall | B | 521 / 529 / 8 | 0.4217 / 0.4172 / -0.0044 |
| overall | C | 464 / 448 / -16 | 0.2578 / 0.2489 / -0.0089 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4783 / 0.5566 / +0.0783 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5999 / 0.6027 / +0.0027 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6339 / 0.5853 / -0.0486 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5294 / 0.4383 / -0.0911 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6200 / 0.6369 / +0.0170 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.7110 / 0.7048 / -0.0062 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.6300 / 0.7330 / +0.1030 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.8477 / 0.8452 / -0.0025 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5579 / 0.5984 / +0.0405 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7118 / 0.7164 / +0.0046 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6724 / 0.6450 / -0.0274 |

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
| snli | 84216 / 80616 / -3600 | 140.3600 / 134.3600 / -6.0000 | 600 / 600 / 0 | 312.7333 / 311.5852 / -1.1482 | 320.8798 / 321.1462 / +0.2664 | 323.7926 / 332.6391 / +8.8465 | 422.7548 / 424.2576 / +1.5028 |
| mnli_m | 90048 / 86448 / -3600 | 150.0800 / 144.0800 / -6.0000 | 600 / 600 / 0 | 296.5015 / 308.9657 / +12.4641 | 321.2136 / 322.8254 / +1.6117 | 324.3405 / 333.0920 / +8.7515 | 422.1457 / 423.7145 / +1.5689 |
| alphanli | 23656 / 22456 / -1200 | 118.2800 / 112.2800 / -6.0000 | 200 / 200 / 0 | 310.3416 / 293.6136 / -16.7280 | 334.9556 / 322.6600 / -12.2955 | 339.0647 / 334.2213 / -4.8434 | 423.7089 / 425.1959 / +1.4870 |
| overall | 197920 / 189520 / -8400 | 141.3714 / 135.3714 / -6.0000 | 1400 / 1400 / 0 | 310.0236 / 309.7698 / -0.2538 | 321.6774 / 322.5348 / +0.8573 | 334.0629 / 333.0920 / -0.9709 | 424.9194 / 426.4072 / +1.4878 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - p95_ms: point delta +0.2664 (higher is worse; no CI)
  - p99_ms: point delta +8.8465 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.5028 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0100, 95% bootstrap CI [-0.0600, +0.0800]
  - accuracy_majority_label: delta +0.0400, 95% bootstrap CI [-0.0300, +0.1100]
  - flip_rate: delta -0.0100, 95% bootstrap CI [-0.1100, +0.0900]

### mnli_m

- Regressions:
  - flip_rate: delta +0.1200, 95% bootstrap CI [+0.0200, +0.2200]
  - nll_old_label: point delta +0.1458 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0226 (higher is worse; no CI)
  - ece: point delta +0.0026 (higher is worse; no CI)
  - winner_disagreement_fraction_mean: point delta +0.0747 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0636 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0918 (higher is worse; no CI)
  - p50_ms: point delta +12.4641 (higher is worse; no CI)
  - p95_ms: point delta +1.6117 (higher is worse; no CI)
  - p99_ms: point delta +8.7515 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.5689 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.0200, 95% bootstrap CI [-0.1100, +0.0800]
  - accuracy_majority_label: delta -0.0800, 95% bootstrap CI [-0.1700, +0.0100]

### alphanli

- Regressions:
  - pairwise_jsd_max: point delta +0.0204 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.4870 (higher is worse; no CI)
- Improvements:
  - flip_rate: delta -0.1200, 95% bootstrap CI [-0.2200, -0.0200]
- Uncertain:
  - accuracy_old_label: delta +0.0700, 95% bootstrap CI [-0.0100, +0.1500]
  - accuracy_majority_label: delta +0.0300, 95% bootstrap CI [-0.0500, +0.1200]

### overall

- Regressions:
  - pairwise_jsd_max: point delta +0.0169 (higher is worse; no CI)
  - p95_ms: point delta +0.8573 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.4878 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0200, 95% bootstrap CI [-0.0300, +0.0667]
  - accuracy_majority_label: delta -0.0033, 95% bootstrap CI [-0.0533, +0.0433]
  - flip_rate: delta -0.0033, 95% bootstrap CI [-0.0633, +0.0567]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.2000 / 0.2000 / +0.0000 | [+0.0000, +0.0000] | 0.0754 / 0.0442 / -0.0312 | 0.8926 / 0.4557 / -0.4369 | 0.1200 / 0.0867 / -0.0333 |
| mnli_m | 10 | 0.5000 / 0.5000 / +0.0000 | [-0.3000, +0.3000] | 0.1196 / 0.1583 / +0.0387 | 0.7053 / 0.8285 / +0.1232 | 0.2333 / 0.2600 / +0.0267 |
| alphanli | 10 | 0.2000 / 0.2000 / +0.0000 | [-0.4000, +0.4000] | 0.0979 / 0.0980 / +0.0001 | 0.4225 / 0.3378 / -0.0846 | 0.2000 / 0.2000 / +0.0000 |
| overall | 30 | 0.3000 / 0.3000 / +0.0000 | [-0.1667, +0.1667] | 0.0976 / 0.1002 / +0.0025 | 0.8926 / 0.8285 / -0.0641 | 0.1844 / 0.1822 / -0.0022 |
