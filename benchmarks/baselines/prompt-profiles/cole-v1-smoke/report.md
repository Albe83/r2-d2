# ChaosNLI System One benchmark report: issue2-cole-v1-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `cole-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:45:40.539551Z`; finished: `2026-12-23T20:45:49.210467Z`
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
| snli | 2/2 | 0.5000 | 0.0000 | 0.0000 | 0.6557 | 0.8793 | 0.4173 | 0.4477 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.5000 | 0.8636 | 1.4972 | 0.2201 | 0.3599 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0159 | 0.0673 | 0.0046 | 0.0630 |
| overall | 6/6 | 0.6667 | 0.5000 | 0.5000 | 0.5117 | 0.8146 | 0.2140 | 0.2482 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.4167 | 0.4167 | 0.8515 | 2.6072 | 0.1925 | 0.4130 |
| mnli_m | 2/2 | 0.6667 | 0.6667 | 0.6199 | 1.2524 | 0.1948 | 0.3170 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0636 | 0.1352 | 0.0058 | 0.1149 |
| overall | 6/6 | 0.6944 | 0.6944 | 0.5117 | 1.3316 | 0.1310 | 0.1909 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.5000 | 0.0000 | 0.5715 | 0.8646 | 0.0573 | 0.0722 |
| mnli_m | 2 | 0 | 0.5000 | 0.5000 | 0.4841 | 0.6202 | 0.1065 | 0.3589 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0528 | 0.1306 | 0.0002 | 0.1149 |
| overall | 6 | 0 | 0.6667 | 0.5000 | 0.3695 | 0.5385 | 0.0546 | 0.1820 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 2 | 1.0000 | 0.6667 | 0.3419 | 0.9279 |
| mnli_m | 2 | 1 | 0.5000 | 0.2667 | 0.1638 | 0.7786 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.0226 | 0.0452 |
| overall | 6 | 3 | 0.5000 | 0.3111 | 0.1761 | 0.9279 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3333 |
| snli | B | 1 | 0.0833 |
| snli | C | 7 | 0.5833 |
| mnli_m | A | 3 | 0.2500 |
| mnli_m | B | 3 | 0.2500 |
| mnli_m | C | 6 | 0.5000 |
| alphanli | A | 2 | 0.5000 |
| alphanli | B | 2 | 0.5000 |
| overall | A | 9 | 0.3611 |
| overall | B | 6 | 0.2778 |
| overall | C | 13 | 0.3611 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.4526 |
| snli | B | 4 | 0.1835 |
| snli | C | 4 | 0.6975 |
| mnli_m | A | 4 | 0.4734 |
| mnli_m | B | 4 | 0.5259 |
| mnli_m | C | 4 | 0.9035 |
| alphanli | A | 2 | 0.9370 |
| alphanli | B | 2 | 0.8331 |
| overall | A | 10 | 0.6661 |
| overall | B | 10 | 0.5597 |
| overall | C | 8 | 0.8005 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 310.220 | 315.058 | 315.376 | 1626 | 12 | 1638 | 7.729 |
| mnli_m | 12 | 312.525 | 333.572 | 344.209 | 1560 | 12 | 1572 | 8.670 |
| alphanli | 4 | 297.383 | 307.701 | 308.341 | 458 | 4 | 462 | 4.920 |
| overall | 28 | 308.619 | 320.340 | 340.341 | 3644 | 28 | 3672 | 8.670 |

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
| snli | [0.7, 0.8] | 1 | 0.7987 | 0.0000 |
| snli | [0.8, 0.9] | 0 | n/a | n/a |
| snli | [0.9, 1.0] | 1 | 0.9033 | 1.0000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 2 | 0.8599 | 0.5000 |
| mnli_m | [0.9, 1.0] | 0 | n/a | n/a |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 0 | n/a | n/a |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 1 | 0.8740 | 1.0000 |
| alphanli | [0.9, 1.0] | 1 | 1.0000 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 0 | n/a | n/a |
| overall | [0.7, 0.8] | 1 | 0.7987 | 0.0000 |
| overall | [0.8, 0.9] | 3 | 0.8646 | 0.6667 |
| overall | [0.9, 1.0] | 2 | 0.9517 | 1.0000 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | True | entailment=3, neutral=2, contradiction=1 | 0.4524 | 0.9279 | 0 vs 3: 0.9279 |
| mnli_m | `59234e` | True | entailment=2, neutral=4, contradiction=0 | 0.2978 | 0.7786 | 1 vs 5: 0.7786 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.2314 | 0.5754 | 1 vs 5: 0.5754 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0297 | 0.0895 | 0 vs 5: 0.0895 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.0452 | 0.0452 | 0 vs 1: 0.0452 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `59234e` | neutral | entailment | 0.8903 | 0.8355 | False |
| snli | `3181701312.jpg#2r1n` | contradiction | neutral | 0.7987 | 0.6980 | False |
