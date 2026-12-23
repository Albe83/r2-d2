# ChaosNLI System One prompt comparison (A vs B)

## Runs

| Field | A | B |
| --- | --- | --- |
| `run_id` | `issue2-colibri-v1-repeat` | `issue2-colibri-v2-repeat` |
| `prompt_profile` | `colibri-v1` | `colibri-v2` |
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
| snli | 10 | 0.4000 / 0.6000 / +0.2000 | [+0.0000, +0.5000] | 0.7000 / 0.9000 / +0.2000 | [+0.0000, +0.5000] | 2 / 0 | 2 / 0 |
| mnli_m | 10 | 0.7000 / 0.8000 / +0.1000 | [+0.0000, +0.3000] | 0.8000 / 0.7000 / -0.1000 | [-0.3000, +0.0000] | 1 / 0 | 0 / 1 |
| alphanli | 10 | 0.8000 / 0.9000 / +0.1000 | [-0.2000, +0.4000] | 0.8000 / 0.9000 / +0.1000 | [-0.2000, +0.4000] | 2 / 1 | 2 / 1 |
| overall | 30 | 0.6333 / 0.7667 / +0.1333 | [+0.0000, +0.3000] | 0.7667 / 0.8333 / +0.0667 | [-0.1000, +0.2333] | 5 / 1 | 4 / 2 |

## Canonical quality (A / B / delta)

| Scope | Brier old_label | NLL old_label | JSD human votes mean | JSD human votes max | ECE |
| --- | --- | --- | --- | --- | --- |
| snli | 0.7372 / 0.7705 / +0.0334 | 1.2067 / 2.2669 / +1.0602 | 0.1102 / 0.0851 / -0.0251 | 0.3638 / 0.2019 / -0.1620 | 0.4018 / 0.3615 / -0.0403 |
| mnli_m | 0.4824 / 0.3606 / -0.1218 | 1.4234 / 1.2502 / -0.1733 | 0.1229 / 0.1893 / +0.0665 | 0.3044 / 0.5020 / +0.1975 | 0.2549 / 0.2361 / -0.0188 |
| alphanli | 0.3929 / 0.2436 / -0.1493 | 1.1870 / 0.3871 / -0.7999 | 0.1163 / 0.0540 / -0.0623 | 0.5488 / 0.1828 / -0.3660 | 0.2109 / 0.1875 / -0.0234 |
| overall | 0.5375 / 0.4582 / -0.0793 | 1.2724 / 1.3014 / +0.0290 | 0.1165 / 0.1095 / -0.0070 | 0.5488 / 0.5020 / -0.0468 | 0.1874 / 0.2462 / +0.0589 |

## Stability and paired flip rate

| Scope | Metric | Paired groups | Flip A / B / delta | Flip delta 95% CI | Pairwise JSD mean A / B / delta | Pairwise JSD max A / B / delta | Winner disagreement A / B / delta |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| snli | `repeat_noise` | 10 | 0.3000 / 0.0000 / -0.3000 | [-0.6000, +0.0000] | 0.0267 / 0.0026 / -0.0241 | 0.4027 / 0.0591 / -0.3436 | 0.1084 / 0.0000 / -0.1084 |
| mnli_m | `repeat_noise` | 10 | 0.1000 / 0.1000 / +0.0000 | [-0.3000, +0.3000] | 0.0179 / 0.0121 / -0.0058 | 0.3924 / 0.2838 / -0.1086 | 0.0358 / 0.0189 / -0.0168 |
| alphanli | `repeat_noise` | 10 | 0.4000 / 0.3000 / -0.1000 | [-0.6000, +0.4000] | 0.0338 / 0.0234 / -0.0103 | 0.6411 / 0.4274 / -0.2136 | 0.0895 / 0.1105 / +0.0211 |
| overall | `repeat_noise` | 30 | 0.2667 / 0.1333 / -0.1333 | [-0.3333, +0.1000] | 0.0261 / 0.0127 / -0.0134 | 0.6411 / 0.4274 / -0.2136 | 0.0779 / 0.0432 / -0.0347 |

## Winner frequency by displayed position and subset (A / B / delta)

Note: profile variants change multiple textual elements; do not attribute differences solely to instruction position.

| Scope | Position | Count A / B / delta | Weighted fraction A / B / delta |
| --- | --- | --- | --- |
| snli | A | 47 / 20 / -27 | 0.2350 / 0.1000 / -0.1350 |
| snli | B | 124 / 160 / 36 | 0.6200 / 0.8000 / +0.1800 |
| snli | C | 29 / 20 / -9 | 0.1450 / 0.1000 / -0.0450 |
| mnli_m | A | 102 / 80 / -22 | 0.5100 / 0.4000 / -0.1100 |
| mnli_m | B | 56 / 82 / 26 | 0.2800 / 0.4100 / +0.1300 |
| mnli_m | C | 42 / 38 / -4 | 0.2100 / 0.1900 / -0.0200 |
| alphanli | A | 126 / 58 / -68 | 0.6300 / 0.2900 / -0.3400 |
| alphanli | B | 74 / 142 / 68 | 0.3700 / 0.7100 / +0.3400 |
| overall | A | 275 / 158 / -117 | 0.4583 / 0.2633 / -0.1950 |
| overall | B | 254 / 384 / 130 | 0.4233 / 0.6400 / +0.2167 |
| overall | C | 71 / 58 / -13 | 0.1183 / 0.0967 / -0.0217 |

## Mean probability of old_label by displayed position and subset (A / B / delta)

| Scope | Position | Count A / B / delta | Weight A / B / delta | Mean probability A / B / delta |
| --- | --- | --- | --- | --- |
| snli | A | 20 / 20 / 0 | 0.1000 / 0.1000 / +0.0000 | 1.0000 / 0.9999 / -0.0001 |
| snli | B | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.7202 / 0.9632 / +0.2430 |
| snli | C | 100 / 100 / 0 | 0.5000 / 0.5000 / +0.0000 | 0.2996 / 0.1727 / -0.1269 |
| mnli_m | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.6506 / 0.7717 / +0.1212 |
| mnli_m | B | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.5701 / 0.9325 / +0.3625 |
| mnli_m | C | 60 / 60 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.6197 / 0.5465 / -0.0732 |
| alphanli | A | 80 / 80 / 0 | 0.4000 / 0.4000 / +0.0000 | 0.9292 / 0.5435 / -0.3857 |
| alphanli | B | 120 / 120 / 0 | 0.6000 / 0.6000 / +0.0000 | 0.5738 / 0.9054 / +0.3315 |
| overall | A | 180 / 180 / 0 | 0.3000 / 0.3000 / +0.0000 | 0.8132 / 0.6956 / -0.1176 |
| overall | B | 260 / 260 / 0 | 0.4333 / 0.4333 / +0.0000 | 0.6180 / 0.9294 / +0.3114 |
| overall | C | 160 / 160 / 0 | 0.2667 / 0.2667 / +0.0000 | 0.4196 / 0.3129 / -0.1067 |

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
| snli | 25460 / 26860 / 1400 | 127.3000 / 134.3000 / +7.0000 | 200 / 200 / 0 | 309.3267 / 311.7518 / +2.4251 | 316.4161 / 319.7372 / +3.3211 | 321.8715 / 328.3505 / +6.4791 | 164.4594 / 164.2505 / -0.2089 |
| mnli_m | 27600 / 29000 / 1400 | 138.0000 / 145.0000 / +7.0000 | 200 / 200 / 0 | 308.8675 / 305.2040 / -3.6636 | 318.9764 / 319.1350 / +0.1587 | 320.5298 / 334.6261 / +14.0964 | 164.4447 / 164.2196 / -0.2251 |
| alphanli | 20160 / 21560 / 1400 | 100.8000 / 107.8000 / +7.0000 | 200 / 200 / 0 | 280.1152 / 283.2236 / +3.1084 | 296.9087 / 303.9442 / +7.0355 | 299.2893 / 306.5702 / +7.2809 | 163.8465 / 163.6074 / -0.2391 |
| overall | 73220 / 77420 / 4200 | 122.0333 / 129.0333 / +7.0000 | 600 / 600 / 0 | 300.0237 / 302.5839 / +2.5602 | 317.4472 / 318.6608 / +1.2136 | 320.0044 / 329.2024 / +9.1980 | 165.9453 / 165.7594 / -0.1859 |

## Flags: regressions, improvements and uncertainty

### snli

- Regressions:
  - brier_old_label: point delta +0.0334 (higher is worse; no CI)
  - nll_old_label: point delta +1.0602 (higher is worse; no CI)
  - prompt_input_tokens: point delta +1400.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +2.4251 (higher is worse; no CI)
  - p95_ms: point delta +3.3211 (higher is worse; no CI)
  - p99_ms: point delta +6.4791 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.2000, 95% bootstrap CI [+0.0000, +0.5000]
  - accuracy_majority_label: delta +0.2000, 95% bootstrap CI [+0.0000, +0.5000]
  - flip_rate: delta -0.3000, 95% bootstrap CI [-0.6000, +0.0000]

### mnli_m

- Regressions:
  - jsd_label_dist_mean: point delta +0.0665 (higher is worse; no CI)
  - prompt_input_tokens: point delta +1400.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p95_ms: point delta +0.1587 (higher is worse; no CI)
  - p99_ms: point delta +14.0964 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [+0.0000, +0.3000]
  - accuracy_majority_label: delta -0.1000, 95% bootstrap CI [-0.3000, +0.0000]
  - flip_rate: delta +0.0000, 95% bootstrap CI [-0.3000, +0.3000]

### alphanli

- Regressions:
  - winner_disagreement_fraction_mean: point delta +0.0211 (higher is worse; no CI)
  - prompt_input_tokens: point delta +1400.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +3.1084 (higher is worse; no CI)
  - p95_ms: point delta +7.0355 (higher is worse; no CI)
  - p99_ms: point delta +7.2809 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1000, 95% bootstrap CI [-0.2000, +0.4000]
  - accuracy_majority_label: delta +0.1000, 95% bootstrap CI [-0.2000, +0.4000]
  - flip_rate: delta -0.1000, 95% bootstrap CI [-0.6000, +0.4000]

### overall

- Regressions:
  - nll_old_label: point delta +0.0290 (higher is worse; no CI)
  - ece: point delta +0.0589 (higher is worse; no CI)
  - prompt_input_tokens: point delta +4200.0000 (higher is worse; no CI)
  - prompt_input_tokens_per_valid_prediction: point delta +7.0000 (higher is worse; no CI)
  - p50_ms: point delta +2.5602 (higher is worse; no CI)
  - p95_ms: point delta +1.2136 (higher is worse; no CI)
  - p99_ms: point delta +9.1980 (higher is worse; no CI)
- Uncertain:
  - accuracy_old_label: delta +0.1333, 95% bootstrap CI [+0.0000, +0.3000]
  - accuracy_majority_label: delta +0.0667, 95% bootstrap CI [-0.1000, +0.2333]
  - flip_rate: delta -0.1333, 95% bootstrap CI [-0.3333, +0.1000]
