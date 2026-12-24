# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `h2o-lightning-4b-standard` | `h2o-lightning-4b-standard-c4` |
| `prompt_profile` | `h2o-lightning-4b` | `h2o-lightning-4b` |
| `suite` | `standard` | `standard` |
| `seed` | `42` | `42` |
| `model` | `h2o-lightning-4b` | `h2o-lightning-4b` |
| `endpoint` | `http://127.0.0.1:8083/v1/systemone` | `http://127.0.0.1:8083/v1/systemone` |
| `template_version` | `systemone-choice-v1` | `systemone-choice-v1` |
| `backend_build` | `llama.cpp` | `llama.cpp` |
| `quantization` | `Q8_0` | `Q8_0` |
| `sampling` | `unknown` | `unknown` |
| `git_sha` | `91c9033187f4797747fdcbf6fb3ff3745760ae37` | `91c9033187f4797747fdcbf6fb3ff3745760ae37` |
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
| snli | 100 | 0.7200 / 0.7200 / +0.0000 | [+0.0000, +0.0000] | 0.7400 / 0.7400 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| mnli_m | 100 | 0.6600 / 0.6600 / +0.0000 | [+0.0000, +0.0000] | 0.6700 / 0.6700 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| alphanli | 100 | 0.8200 / 0.8300 / +0.0100 | [+0.0000, +0.0300] | 0.8200 / 0.8100 / -0.0100 | [-0.0300, +0.0000] | 1 / 0 | 0 / 1 |
| overall | 300 | 0.7333 / 0.7367 / +0.0033 | [+0.0000, +0.0100] | 0.7433 / 0.7400 / -0.0033 | [-0.0100, +0.0000] | 1 / 0 | 0 / 1 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.4247 / 0.4252 / +0.0005 | 0.6874 / 0.6883 / +0.0010 | 0.0703 / 0.0705 / +0.0001 | 0.4505 / 0.4509 / +0.0004 | 0.1211 / 0.1213 / +0.0002 |
| mnli_m | 0.4239 / 0.4240 / +0.0001 | 0.7031 / 0.7037 / +0.0006 | 0.0748 / 0.0749 / +0.0002 | 0.5095 / 0.5095 / +0.0000 | 0.1384 / 0.1385 / +0.0001 |
| alphanli | 0.2448 / 0.2445 / -0.0003 | 0.3808 / 0.3804 / -0.0004 | 0.0636 / 0.0636 / -0.0000 | 0.5514 / 0.5514 / +0.0000 | 0.0900 / 0.0999 / +0.0099 |
| overall | 0.3645 / 0.3646 / +0.0001 | 0.5904 / 0.5908 / +0.0004 | 0.0696 / 0.0697 / +0.0001 | 0.5514 / 0.5514 / +0.0000 | 0.0703 / 0.0671 / -0.0033 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.0400 / 0.0400 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0010 / -0.0000 | 0.0239 / 0.0225 / -0.0014 | 0.0180 / 0.0180 / +0.0000 |
| mnli_m | `order_sensitivity` | 100 | 0.0600 / 0.0600 / +0.0000 | [+0.0000, +0.0000] | 0.0017 / 0.0017 / +0.0000 | 0.0323 / 0.0323 / +0.0000 | 0.0267 / 0.0267 / +0.0000 |
| alphanli | `order_sensitivity` | 100 | 0.0600 / 0.0500 / -0.0100 | [-0.0300, +0.0000] | 0.0083 / 0.0082 / -0.0001 | 0.1185 / 0.1161 / -0.0024 | 0.0600 / 0.0500 / -0.0100 |
| overall | `order_sensitivity` | 300 | 0.0533 / 0.0500 / -0.0033 | [-0.0100, +0.0000] | 0.0037 / 0.0036 / -0.0000 | 0.1185 / 0.1161 / -0.0024 | 0.0349 / 0.0316 / -0.0033 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 202 / 202 / 0 | 0.3367 / 0.3367 / +0.0000 |
| snli | B | 203 / 203 / 0 | 0.3383 / 0.3383 / +0.0000 |
| snli | C | 195 / 195 / 0 | 0.3250 / 0.3250 / +0.0000 |
| mnli_m | A | 202 / 202 / 0 | 0.3367 / 0.3367 / +0.0000 |
| mnli_m | B | 201 / 201 / 0 | 0.3350 / 0.3350 / +0.0000 |
| mnli_m | C | 197 / 197 / 0 | 0.3283 / 0.3283 / +0.0000 |
| alphanli | A | 98 / 99 / 1 | 0.4900 / 0.4950 / +0.0050 |
| alphanli | B | 102 / 101 / -1 | 0.5100 / 0.5050 / -0.0050 |
| overall | A | 502 / 503 / 1 | 0.3878 / 0.3894 / +0.0017 |
| overall | B | 506 / 505 / -1 | 0.3944 / 0.3928 / -0.0017 |
| overall | C | 392 / 392 / 0 | 0.2178 / 0.2178 / +0.0000 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6453 / 0.6452 / -0.0001 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6443 / 0.6443 / -0.0000 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6371 / 0.6371 / -0.0000 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5994 / 0.5994 / -0.0000 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6017 / 0.6017 / +0.0001 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5967 / 0.5966 / -0.0000 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7671 / 0.7672 / +0.0001 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7595 / 0.7595 / -0.0000 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6844 / 0.6844 / +0.0000 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6815 / 0.6815 / +0.0000 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6169 / 0.6169 / -0.0000 |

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
| snli | 87216 / 87216 / 0 | 145.3600 / 145.3600 / +0.0000 | 0 / 0 / 0 | 515.3791 / 2104.9700 / +1589.5909 | 582.3863 / 2323.4781 / +1741.0917 | 609.8596 / 2444.8245 / +1834.9650 | 731.8864 / 740.3240 / +8.4376 |
| mnli_m | 93048 / 93048 / 0 | 155.0800 / 155.0800 / +0.0000 | 0 / 0 / 0 | 538.3753 / 2134.2746 / +1595.8993 | 649.3962 / 2356.9674 / +1707.5713 | 788.6343 / 2457.9509 / +1669.3167 | 730.5164 / 738.1769 / +7.6605 |
| alphanli | 24856 / 24856 / 0 | 124.2800 / 124.2800 / +0.0000 | 0 / 0 / 0 | 448.7038 / 2042.5779 / +1593.8741 | 501.2112 / 2251.6945 / +1750.4834 | 538.3707 / 2322.7625 / +1784.3919 | 733.3405 / 741.3700 / +8.0295 |
| overall | 205120 / 205120 / 0 | 146.5143 / 146.5143 / +0.0000 | 0 / 0 / 0 | 520.4060 / 2107.6969 / +1587.2909 | 619.3111 / 2332.9788 / +1713.6677 | 716.6963 / 2444.8245 / +1728.1282 | 735.3137 / 742.4163 / +7.1026 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.0005 (higher is worse; no CI)
  - nll_old_label: point delta +0.0010 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0001 (higher is worse; no CI)
  - ece: point delta +0.0002 (higher is worse; no CI)
  - p50_ms: point delta +1589.5909 (higher is worse; no CI)
  - p95_ms: point delta +1741.0917 (higher is worse; no CI)
  - p99_ms: point delta +1834.9650 (higher is worse; no CI)
  - wall_time_seconds: point delta +8.4376 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### mnli_m

- Regressions:
  - brier_old_label: point delta +0.0001 (higher is worse; no CI)
  - nll_old_label: point delta +0.0006 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0002 (higher is worse; no CI)
  - ece: point delta +0.0001 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0000 (higher is worse; no CI)
  - p50_ms: point delta +1595.8993 (higher is worse; no CI)
  - p95_ms: point delta +1707.5713 (higher is worse; no CI)
  - p99_ms: point delta +1669.3167 (higher is worse; no CI)
  - wall_time_seconds: point delta +7.6605 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### alphanli

- Regressions:
  - ece: point delta +0.0099 (higher is worse; no CI)
  - p50_ms: point delta +1593.8741 (higher is worse; no CI)
  - p95_ms: point delta +1750.4834 (higher is worse; no CI)
  - p99_ms: point delta +1784.3919 (higher is worse; no CI)
  - wall_time_seconds: point delta +8.0295 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0100, 95% bootstrap CI [+0.0000, +0.0300]
  - accuracy_majority_label: delta -0.0100, 95% bootstrap CI [-0.0300, +0.0000]
  - flip_rate: delta -0.0100, 95% bootstrap CI [-0.0300, +0.0000]

### overall

- Regressions:
  - brier_old_label: point delta +0.0001 (higher is worse; no CI)
  - nll_old_label: point delta +0.0004 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0001 (higher is worse; no CI)
  - p50_ms: point delta +1587.2909 (higher is worse; no CI)
  - p95_ms: point delta +1713.6677 (higher is worse; no CI)
  - p99_ms: point delta +1728.1282 (higher is worse; no CI)
  - wall_time_seconds: point delta +7.1026 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0033, 95% bootstrap CI [+0.0000, +0.0100]
  - accuracy_majority_label: delta -0.0033, 95% bootstrap CI [-0.0100, +0.0000]
  - flip_rate: delta -0.0033, 95% bootstrap CI [-0.0100, +0.0000]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.2000 / 0.2000 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0010 / -0.0000 | 0.0120 / 0.0118 / -0.0002 | 0.0867 / 0.0867 / +0.0000 |
| mnli_m | 10 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0009 / -0.0000 | 0.0084 / 0.0091 / +0.0007 | 0.0000 / 0.0000 / +0.0000 |
| alphanli | 10 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.0094 / 0.0094 / -0.0000 | 0.0567 / 0.0567 / +0.0000 | 0.0000 / 0.0000 / +0.0000 |
| overall | 30 | 0.0667 / 0.0667 / +0.0000 | [+0.0000, +0.0000] | 0.0038 / 0.0038 / -0.0000 | 0.0567 / 0.0567 / +0.0000 | 0.0289 / 0.0289 / +0.0000 |
