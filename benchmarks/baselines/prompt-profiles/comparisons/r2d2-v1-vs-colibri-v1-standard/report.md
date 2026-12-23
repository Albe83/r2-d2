# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-r2d2-v1-standard` | `issue2-colibri-v1-standard` |
| `prompt_profile` | `r2d2-v1` | `colibri-v1` |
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
| snli | 100 | 0.6000 / 0.6400 / +0.0400 | [-0.0500, +0.1300] | 0.7700 / 0.7100 / -0.0600 | [-0.1500, +0.0300] | 12 / 8 | 8 / 14 |
| mnli_m | 100 | 0.6400 / 0.6200 / -0.0200 | [-0.1200, +0.0900] | 0.6300 / 0.6300 / +0.0000 | [-0.1100, +0.1100] | 14 / 16 | 15 / 15 |
| alphanli | 100 | 0.7200 / 0.7700 / +0.0500 | [-0.0600, +0.1600] | 0.7800 / 0.7900 / +0.0100 | [-0.0900, +0.1100] | 17 / 12 | 15 / 14 |
| overall | 300 | 0.6533 / 0.6767 / +0.0233 | [-0.0333, +0.0800] | 0.7267 / 0.7100 / -0.0167 | [-0.0733, +0.0433] | 43 / 36 | 38 / 43 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7431 / 0.5519 / -0.1912 | 2.1465 / 1.2034 / -0.9431 | 0.1427 / 0.0917 / -0.0510 | 0.6994 / 0.6639 / -0.0355 | 0.3369 / 0.2064 / -0.1305 |
| mnli_m | 0.5642 / 0.5508 / -0.0134 | 1.2032 / 1.1309 / -0.0723 | 0.1648 / 0.1429 / -0.0219 | 0.5065 / 0.6643 / +0.1578 | 0.2171 / 0.1520 / -0.0651 |
| alphanli | 0.4405 / 0.3661 / -0.0744 | 0.8409 / 0.7699 / -0.0710 | 0.1251 / 0.1064 / -0.0187 | 0.8665 / 0.8822 / +0.0156 | 0.2141 / 0.1504 / -0.0636 |
| overall | 0.5826 / 0.4896 / -0.0930 | 1.3969 / 1.0348 / -0.3621 | 0.1442 / 0.1137 / -0.0305 | 0.8665 / 0.8822 / +0.0156 | 0.2454 / 0.1587 / -0.0867 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.3400 / 0.4200 / +0.0800 | [-0.0300, +0.1900] | 0.1033 / 0.1230 / +0.0197 | 0.9682 / 0.8785 / -0.0897 | 0.1633 / 0.2060 / +0.0427 |
| mnli_m | `order_sensitivity` | 100 | 0.4400 / 0.6000 / +0.1600 | [+0.0600, +0.2600] | 0.1106 / 0.1657 / +0.0551 | 0.8933 / 0.9872 / +0.0939 | 0.1967 / 0.3073 / +0.1107 |
| alphanli | `order_sensitivity` | 100 | 0.3100 / 0.2700 / -0.0400 | [-0.1500, +0.0700] | 0.2105 / 0.1990 / -0.0115 | 0.9275 / 0.9915 / +0.0640 | 0.3100 / 0.2700 / -0.0400 |
| overall | `order_sensitivity` | 300 | 0.3633 / 0.4300 / +0.0667 | [+0.0033, +0.1267] | 0.1415 / 0.1626 / +0.0211 | 0.9682 / 0.9915 / +0.0233 | 0.2233 / 0.2611 / +0.0378 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 165 / 168 / 3 | 0.2750 / 0.2800 / +0.0050 |
| snli | B | 204 / 177 / -27 | 0.3400 / 0.2950 / -0.0450 |
| snli | C | 231 / 255 / 24 | 0.3850 / 0.4250 / +0.0400 |
| mnli_m | A | 169 / 170 / 1 | 0.2817 / 0.2833 / +0.0017 |
| mnli_m | B | 198 / 154 / -44 | 0.3300 / 0.2567 / -0.0733 |
| mnli_m | C | 233 / 276 / 43 | 0.3883 / 0.4600 / +0.0717 |
| alphanli | A | 81 / 123 / 42 | 0.4050 / 0.6150 / +0.2100 |
| alphanli | B | 119 / 77 / -42 | 0.5950 / 0.3850 / -0.2100 |
| overall | A | 415 / 461 / 46 | 0.3206 / 0.3928 / +0.0722 |
| overall | B | 521 / 408 / -113 | 0.4217 / 0.3122 / -0.1094 |
| overall | C | 464 / 531 / 67 | 0.2578 / 0.2950 / +0.0372 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.4783 / 0.4930 / +0.0147 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5999 / 0.5272 / -0.0727 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6339 / 0.6932 / +0.0593 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5294 / 0.4901 / -0.0393 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6200 / 0.4993 / -0.1207 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.7110 / 0.7290 / +0.0180 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.6300 / 0.8804 / +0.2504 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.8477 / 0.6662 / -0.1815 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.5579 / 0.6582 / +0.1003 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.7118 / 0.5788 / -0.1330 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6724 / 0.7111 / +0.0387 |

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
| snli | 84216 / 76416 / -7800 | 140.3600 / 127.3600 / -13.0000 | 600 / 600 / 0 | 312.7333 / 307.9429 / -4.7905 | 320.8798 / 317.6390 / -3.2408 | 323.7926 / 320.7667 / -3.0259 | 422.7548 / 419.2519 / -3.5029 |
| mnli_m | 90048 / 82248 / -7800 | 150.0800 / 137.0800 / -13.0000 | 600 / 600 / 0 | 296.5015 / 306.4140 / +9.9125 | 321.2136 / 318.6534 / -2.5602 | 324.3405 / 324.6269 / +0.2864 | 422.1457 / 418.6625 / -3.4832 |
| alphanli | 23656 / 21056 / -2600 | 118.2800 / 105.2800 / -13.0000 | 200 / 200 / 0 | 310.3416 / 284.7484 / -25.5932 | 334.9556 / 310.2505 / -24.7050 | 339.0647 / 321.3102 / -17.7546 | 423.7089 / 420.1507 / -3.5582 |
| overall | 197920 / 179720 / -18200 | 141.3714 / 128.3714 / -13.0000 | 1400 / 1400 / 0 | 310.0236 / 305.8711 / -4.1525 | 321.6774 / 317.7609 / -3.9165 | 334.0629 / 323.3280 / -10.7349 | 424.9194 / 421.3991 / -3.5204 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.0427 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0197 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0400, 95% bootstrap CI [-0.0500, +0.1300]
  - accuracy_majority_label: delta -0.0600, 95% bootstrap CI [-0.1500, +0.0300]
  - flip_rate: delta +0.0800, 95% bootstrap CI [-0.0300, +0.1900]

### mnli_m

- Regressions:
  - flip_rate: delta +0.1600, 95% bootstrap CI [+0.0600, +0.2600]
  - winner_disagreement_fraction_mean: point delta +0.1107 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0551 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0939 (higher is worse; no CI)
  - p50_ms: point delta +9.9125 (higher is worse; no CI)
  - p99_ms: point delta +0.2864 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta -0.0200, 95% bootstrap CI [-0.1200, +0.0900]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [-0.1100, +0.1100]

### alphanli

- Regressions:
  - pairwise_jsd_max: point delta +0.0640 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0500, 95% bootstrap CI [-0.0600, +0.1600]
  - accuracy_majority_label: delta +0.0100, 95% bootstrap CI [-0.0900, +0.1100]
  - flip_rate: delta -0.0400, 95% bootstrap CI [-0.1500, +0.0700]

### overall

- Regressions:
  - flip_rate: delta +0.0667, 95% bootstrap CI [+0.0033, +0.1267]
  - winner_disagreement_fraction_mean: point delta +0.0378 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0211 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0233 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0233, 95% bootstrap CI [-0.0333, +0.0800]
  - accuracy_majority_label: delta -0.0167, 95% bootstrap CI [-0.0733, +0.0433]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.2000 / 0.3000 / +0.1000 | [-0.2000, +0.4000] | 0.0754 / 0.0811 / +0.0057 | 0.8926 / 0.7124 / -0.1802 | 0.1200 / 0.1200 / +0.0000 |
| mnli_m | 10 | 0.5000 / 0.5000 / +0.0000 | [-0.3000, +0.3000] | 0.1196 / 0.1198 / +0.0002 | 0.7053 / 0.7374 / +0.0321 | 0.2333 / 0.2333 / +0.0000 |
| alphanli | 10 | 0.2000 / 0.3000 / +0.1000 | [-0.2000, +0.4000] | 0.0979 / 0.2273 / +0.1293 | 0.4225 / 0.9915 / +0.5690 | 0.2000 / 0.3000 / +0.1000 |
| overall | 30 | 0.3000 / 0.3667 / +0.0667 | [-0.1333, +0.2667] | 0.0976 / 0.1427 / +0.0451 | 0.8926 / 0.9915 / +0.0989 | 0.1844 / 0.2178 / +0.0333 |
