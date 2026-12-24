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
| `git_sha` | `9831b36ac938f73dc102eccca0f96d1ed96310f4` | `9831b36ac938f73dc102eccca0f96d1ed96310f4` |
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
| mnli_m | 100 | 0.6500 / 0.6500 / +0.0000 | [+0.0000, +0.0000] | 0.6800 / 0.6800 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| alphanli | 100 | 0.8300 / 0.8300 / +0.0000 | [+0.0000, +0.0000] | 0.8100 / 0.8100 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |
| overall | 300 | 0.7333 / 0.7333 / +0.0000 | [+0.0000, +0.0000] | 0.7433 / 0.7433 / +0.0000 | [+0.0000, +0.0000] | 0 / 0 | 0 / 0 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.4258 / 0.4235 / -0.0023 | 0.6901 / 0.6857 / -0.0044 | 0.0710 / 0.0707 / -0.0003 | 0.4537 / 0.4527 / -0.0010 | 0.1223 / 0.1075 / -0.0148 |
| mnli_m | 0.4248 / 0.4241 / -0.0007 | 0.7047 / 0.7039 / -0.0008 | 0.0747 / 0.0748 / +0.0001 | 0.5095 / 0.5074 / -0.0021 | 0.1532 / 0.1504 / -0.0028 |
| alphanli | 0.2442 / 0.2453 / +0.0011 | 0.3800 / 0.3808 / +0.0008 | 0.0639 / 0.0640 / +0.0001 | 0.5497 / 0.5497 / +0.0000 | 0.0917 / 0.1003 / +0.0086 |
| overall | 0.3650 / 0.3643 / -0.0007 | 0.5916 / 0.5901 / -0.0015 | 0.0699 / 0.0698 / -0.0000 | 0.5497 / 0.5497 / +0.0000 | 0.0689 / 0.0663 / -0.0026 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `order_sensitivity` | 100 | 0.0400 / 0.0400 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0010 / -0.0000 | 0.0237 / 0.0219 / -0.0018 | 0.0180 / 0.0180 / +0.0000 |
| mnli_m | `order_sensitivity` | 100 | 0.0700 / 0.0700 / +0.0000 | [-0.0300, +0.0300] | 0.0017 / 0.0017 / +0.0000 | 0.0301 / 0.0327 / +0.0026 | 0.0327 / 0.0327 / +0.0000 |
| alphanli | `order_sensitivity` | 100 | 0.0500 / 0.0500 / +0.0000 | [+0.0000, +0.0000] | 0.0084 / 0.0083 / -0.0002 | 0.1162 / 0.1152 / -0.0009 | 0.0500 / 0.0500 / +0.0000 |
| overall | `order_sensitivity` | 300 | 0.0533 / 0.0533 / +0.0000 | [-0.0100, +0.0100] | 0.0037 / 0.0036 / -0.0001 | 0.1162 / 0.1152 / -0.0009 | 0.0336 / 0.0336 / +0.0000 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 202 / 202 / 0 | 0.3367 / 0.3367 / +0.0000 |
| snli | B | 203 / 203 / 0 | 0.3383 / 0.3383 / +0.0000 |
| snli | C | 195 / 195 / 0 | 0.3250 / 0.3250 / +0.0000 |
| mnli_m | A | 202 / 203 / 1 | 0.3367 / 0.3383 / +0.0017 |
| mnli_m | B | 201 / 202 / 1 | 0.3350 / 0.3367 / +0.0017 |
| mnli_m | C | 197 / 195 / -2 | 0.3283 / 0.3250 / -0.0033 |
| alphanli | A | 99 / 99 / 0 | 0.4950 / 0.4950 / +0.0000 |
| alphanli | B | 101 / 101 / 0 | 0.5050 / 0.5050 / +0.0000 |
| overall | A | 503 / 504 / 1 | 0.3894 / 0.3900 / +0.0006 |
| overall | B | 505 / 506 / 1 | 0.3928 / 0.3933 / +0.0006 |
| overall | C | 392 / 390 / -2 | 0.2178 / 0.2167 / -0.0011 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6450 / 0.6454 / +0.0004 |
| snli | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6443 / 0.6447 / +0.0004 |
| snli | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6367 / 0.6369 / +0.0002 |
| mnli_m | A | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5991 / 0.5995 / +0.0004 |
| mnli_m | B | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.6012 / 0.6012 / -0.0000 |
| mnli_m | C | 200 / 200 / 0 | 0.3333 / 0.3333 / +0.0000 | 0.5960 / 0.5962 / +0.0002 |
| alphanli | A | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7669 / 0.7668 / -0.0001 |
| alphanli | B | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.7587 / 0.7593 / +0.0006 |
| overall | A | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6841 / 0.6843 / +0.0002 |
| overall | B | 500 / 500 / 0 | 0.3889 / 0.3889 / +0.0000 | 0.6810 / 0.6814 / +0.0004 |
| overall | C | 400 / 400 / 0 | 0.2222 / 0.2222 / +0.0000 | 0.6163 / 0.6165 / +0.0002 |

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
| snli | 87216 / 87216 / 0 | 145.3600 / 145.3600 / +0.0000 | 0 / 0 / 0 | 83.0218 / 330.3596 / +247.3379 | 88.2070 / 373.5762 / +285.3692 | 94.8244 / 685.1728 / +590.3484 | 116.8346 / 118.3030 / +1.4684 |
| mnli_m | 93048 / 93048 / 0 | 155.0800 / 155.0800 / +0.0000 | 0 / 0 / 0 | 83.8055 / 336.0737 / +252.2682 | 94.8941 / 375.9474 / +281.0533 | 106.9643 / 593.1578 / +486.1935 | 116.7048 / 118.7342 / +2.0295 |
| alphanli | 24856 / 24856 / 0 | 124.2800 / 124.2800 / +0.0000 | 0 / 0 / 0 | 76.9455 / 326.7674 / +249.8219 | 86.9282 / 376.6412 / +289.7130 | 92.8243 / 927.8146 / +834.9903 | 117.0889 / 118.3034 / +1.2144 |
| overall | 205120 / 205120 / 0 | 146.5143 / 146.5143 / +0.0000 | 0 / 0 / 0 | 83.1627 / 332.1094 / +248.9467 | 92.2588 / 375.0473 / +282.7885 | 99.4678 / 685.1728 / +585.7050 | 117.4568 / 119.4022 / +1.9454 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - p50_ms: point delta +247.3379 (higher is worse; no CI)
  - p95_ms: point delta +285.3692 (higher is worse; no CI)
  - p99_ms: point delta +590.3484 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.4684 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### mnli_m

- Regressions:
  - jsd_label_dist_mean: point delta +0.0001 (higher is worse; no CI)
  - pairwise_jsd_mean: point delta +0.0000 (higher is worse; no CI)
  - pairwise_jsd_max: point delta +0.0026 (higher is worse; no CI)
  - p50_ms: point delta +252.2682 (higher is worse; no CI)
  - p95_ms: point delta +281.0533 (higher is worse; no CI)
  - p99_ms: point delta +486.1935 (higher is worse; no CI)
  - wall_time_seconds: point delta +2.0295 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.0300, +0.0300]

### alphanli

- Regressions:
  - brier_old_label: point delta +0.0011 (higher is worse; no CI)
  - nll_old_label: point delta +0.0008 (higher is worse; no CI)
  - jsd_label_dist_mean: point delta +0.0001 (higher is worse; no CI)
  - ece: point delta +0.0086 (higher is worse; no CI)
  - p50_ms: point delta +249.8219 (higher is worse; no CI)
  - p95_ms: point delta +289.7130 (higher is worse; no CI)
  - p99_ms: point delta +834.9903 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.2144 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]

### overall

- Regressions:
  - p50_ms: point delta +248.9467 (higher is worse; no CI)
  - p95_ms: point delta +282.7885 (higher is worse; no CI)
  - p99_ms: point delta +585.7050 (higher is worse; no CI)
  - wall_time_seconds: point delta +1.9454 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - accuracy_majority_label: delta +0.0000, 95% bootstrap CI [+0.0000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.0100, +0.0100]

## Repeat-overlap order sensitivity (first 10 UIDs per subset)

| Scope | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | ---: | --- | --- | --- | --- | --- |
| snli | 10 | 0.2000 / 0.2000 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0010 / +0.0000 | 0.0118 / 0.0123 / +0.0004 | 0.0867 / 0.0867 / +0.0000 |
| mnli_m | 10 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.0010 / 0.0010 / +0.0000 | 0.0111 / 0.0090 / -0.0021 | 0.0000 / 0.0000 / +0.0000 |
| alphanli | 10 | 0.0000 / 0.0000 / +0.0000 | [+0.0000, +0.0000] | 0.0094 / 0.0089 / -0.0004 | 0.0540 / 0.0489 / -0.0051 | 0.0000 / 0.0000 / +0.0000 |
| overall | 30 | 0.0667 / 0.0667 / +0.0000 | [+0.0000, +0.0000] | 0.0038 / 0.0037 / -0.0001 | 0.0540 / 0.0489 / -0.0051 | 0.0289 / 0.0289 / +0.0000 |
