# ChaosNLI System One benchmark report: h2o-lightning-4b-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `9831b36ac938f73dc102eccca0f96d1ed96310f4` (dirty=False)
- Started: `2026-12-24T01:21:15.463911Z`; finished: `2026-12-24T01:21:17.787340Z`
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
| snli | 2/2 | 0.0000 | 0.5000 | 0.5000 | 1.0166 | 1.4144 | 0.0811 | 0.6807 |
| mnli_m | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0426 | 0.1665 | 0.0195 | 0.1533 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0095 | 0.0680 | 0.0223 | 0.0655 |
| overall | 6/6 | 0.6667 | 0.8333 | 0.8333 | 0.3563 | 0.5497 | 0.0409 | 0.1976 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.1667 | 0.3333 | 0.9649 | 1.3127 | 0.0699 | 0.5064 |
| mnli_m | 2/2 | 1.0000 | 1.0000 | 0.0513 | 0.1832 | 0.0183 | 0.1671 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0089 | 0.0664 | 0.0240 | 0.0641 |
| overall | 6/6 | 0.7222 | 0.7778 | 0.3417 | 0.5208 | 0.0374 | 0.1571 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.0000 | 0.5000 | 0.9639 | 1.3081 | 0.0693 | 0.6642 |
| mnli_m | 2 | 0 | 1.0000 | 1.0000 | 0.0509 | 0.1831 | 0.0180 | 0.1671 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0088 | 0.0664 | 0.0240 | 0.0641 |
| overall | 6 | 0 | 0.6667 | 0.8333 | 0.3412 | 0.5192 | 0.0371 | 0.1870 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 1 | 0.5000 | 0.2667 | 0.0012 | 0.0047 |
| mnli_m | 2 | 0 | 0.0000 | 0.0000 | 0.0006 | 0.0026 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.0002 | 0.0003 |
| overall | 6 | 1 | 0.1667 | 0.0889 | 0.0007 | 0.0047 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 5 | 0.4167 |
| snli | B | 5 | 0.4167 |
| snli | C | 2 | 0.1667 |
| mnli_m | A | 4 | 0.3333 |
| mnli_m | B | 4 | 0.3333 |
| mnli_m | C | 4 | 0.3333 |
| alphanli | A | 2 | 0.5000 |
| alphanli | B | 2 | 0.5000 |
| overall | A | 11 | 0.4167 |
| overall | B | 11 | 0.4167 |
| overall | C | 6 | 0.1667 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3272 |
| snli | B | 4 | 0.3186 |
| snli | C | 4 | 0.3038 |
| mnli_m | A | 4 | 0.8384 |
| mnli_m | B | 4 | 0.8303 |
| mnli_m | C | 4 | 0.8298 |
| alphanli | A | 2 | 0.9322 |
| alphanli | B | 2 | 0.9396 |
| overall | A | 10 | 0.7326 |
| overall | B | 10 | 0.7310 |
| overall | C | 8 | 0.5668 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 82.343 | 91.433 | 91.464 | 1746 | 0 | 1746 | 2.056 |
| mnli_m | 12 | 82.791 | 90.340 | 92.711 | 1680 | 0 | 1680 | 2.322 |
| alphanli | 4 | 78.677 | 82.713 | 83.125 | 502 | 0 | 502 | 1.306 |
| overall | 28 | 82.343 | 91.447 | 92.809 | 3928 | 0 | 3928 | 2.322 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 1 | 0.5001 | 0.0000 |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 1 | 0.8612 | 0.0000 |
| snli | [0.9, 1.0] | 0 | n/a | n/a |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 2 | 0.8467 | 1.0000 |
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
| alphanli | [0.9, 1.0] | 2 | 0.9345 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 1 | 0.5001 | 0.0000 |
| overall | [0.6, 0.7] | 0 | n/a | n/a |
| overall | [0.7, 0.8] | 0 | n/a | n/a |
| overall | [0.8, 0.9] | 3 | 0.8515 | 0.6667 |
| overall | [0.9, 1.0] | 2 | 0.9345 | 1.0000 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | False | entailment=6, neutral=0, contradiction=0 | 0.0013 | 0.0047 | 0 vs 5: 0.0047 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=4, contradiction=2 | 0.0012 | 0.0032 | 2 vs 4: 0.0032 |
| mnli_m | `59234e` | False | entailment=6, neutral=0, contradiction=0 | 0.0008 | 0.0026 | 0 vs 5: 0.0026 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0003 | 0.0010 | 3 vs 4: 0.0010 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.0003 | 0.0003 | 0 vs 1: 0.0003 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0001 | 0.0001 | 0 vs 1: 0.0001 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8612 | 0.7919 | False |
| snli | `2705659087.jpg#2r1c` | neutral | contradiction | 0.5001 | 0.2502 | False |
