# ChaosNLI System One benchmark report: issue2-colibri-v1-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:55:48.667965Z`; finished: `2026-12-23T20:55:57.172411Z`
- Planned jobs: `28`

## Coverage and failures

| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 12 | 12 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| mnli_m | 2 | 12 | 12 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| alphanli | 2 | 4 | 4 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| overall | 6 | 28 | 28 | 0 | 0 | 0.0000 | 6 | 0 | 0 |

## Canonical order results

| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.5000 | 0.0000 | 0.0000 | 0.7305 | 1.0085 | 0.1086 | 0.3168 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.5000 | 0.5014 | 0.7745 | 0.1144 | 0.3696 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0002 | 0.0082 | 0.0571 | 0.0081 |
| overall | 6/6 | 0.6667 | 0.5000 | 0.5000 | 0.4107 | 0.5971 | 0.0933 | 0.1905 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.2500 | 0.2500 | 1.1906 | 2.4968 | 0.1750 | 0.6542 |
| mnli_m | 2/2 | 0.5833 | 0.5833 | 0.4176 | 0.5904 | 0.1080 | 0.2950 |
| alphanli | 2/2 | 0.7500 | 0.7500 | 0.4799 | 0.9776 | 0.1614 | 0.2408 |
| overall | 6/6 | 0.5278 | 0.5278 | 0.6960 | 1.3549 | 0.1481 | 0.3528 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.5000 | 0.0000 | 1.1157 | 1.8957 | 0.1315 | 0.7077 |
| mnli_m | 2 | 0 | 0.5000 | 0.5000 | 0.3793 | 0.5238 | 0.0753 | 0.3150 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.2409 | 0.3410 | 0.0337 | 0.2490 |
| overall | 6 | 0 | 0.6667 | 0.5000 | 0.5786 | 0.9202 | 0.0802 | 0.2115 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 1 | 0.5000 | 0.3000 | 0.0950 | 0.4354 |
| mnli_m | 2 | 1 | 0.5000 | 0.1667 | 0.0605 | 0.3041 |
| alphanli | 2 | 1 | 0.5000 | 0.5000 | 0.4626 | 0.9182 |
| overall | 6 | 3 | 0.5000 | 0.3222 | 0.2060 | 0.9182 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3333 |
| snli | B | 3 | 0.2500 |
| snli | C | 5 | 0.4167 |
| mnli_m | A | 4 | 0.3333 |
| mnli_m | B | 3 | 0.2500 |
| mnli_m | C | 5 | 0.4167 |
| alphanli | A | 3 | 0.7500 |
| alphanli | B | 1 | 0.2500 |
| overall | A | 11 | 0.4722 |
| overall | B | 7 | 0.2500 |
| overall | C | 10 | 0.2778 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3457 |
| snli | B | 4 | 0.1495 |
| snli | C | 4 | 0.3599 |
| mnli_m | A | 4 | 0.5599 |
| mnli_m | B | 4 | 0.6532 |
| mnli_m | C | 4 | 0.7770 |
| alphanli | A | 2 | 0.9990 |
| alphanli | B | 2 | 0.5030 |
| overall | A | 10 | 0.6869 |
| overall | B | 10 | 0.4449 |
| overall | C | 8 | 0.5685 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 311.057 | 313.040 | 313.250 | 1530 | 12 | 1542 | 7.580 |
| mnli_m | 12 | 301.774 | 314.070 | 315.329 | 1464 | 12 | 1476 | 8.503 |
| alphanli | 4 | 282.672 | 294.121 | 295.612 | 426 | 4 | 430 | 4.781 |
| overall | 28 | 309.182 | 313.135 | 315.012 | 3420 | 28 | 3448 | 8.503 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 0 | n/a | n/a |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 2 | 0.8168 | 0.5000 |
| snli | [0.9, 1.0] | 0 | n/a | n/a |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 1 | 0.6161 | 0.0000 |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 1 | 0.8769 | 1.0000 |
| mnli_m | [0.9, 1.0] | 0 | n/a | n/a |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 0 | n/a | n/a |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 2 | 0.9919 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 1 | 0.6161 | 0.0000 |
| overall | [0.7, 0.8] | 0 | n/a | n/a |
| overall | [0.8, 0.9] | 3 | 0.8369 | 0.6667 |
| overall | [0.9, 1.0] | 2 | 0.9919 | 1.0000 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | True | hyp1=1, hyp2=1 | 0.9182 | 0.9182 | 0 vs 1: 0.9182 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.1535 | 0.4354 | 1 vs 4: 0.4354 |
| mnli_m | `59234e` | True | entailment=1, neutral=5, contradiction=0 | 0.0875 | 0.3041 | 1 vs 5: 0.3041 |
| snli | `3181701312.jpg#2r1n` | False | entailment=6, neutral=0, contradiction=0 | 0.0366 | 0.1088 | 0 vs 2: 0.1088 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0335 | 0.0875 | 0 vs 4: 0.0875 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0069 | 0.0069 | 0 vs 1: 0.0069 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8297 | 0.7445 | False |
| mnli_m | `59234e` | neutral | entailment | 0.6161 | 0.4242 | False |
