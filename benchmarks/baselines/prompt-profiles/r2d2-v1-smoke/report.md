# ChaosNLI System One benchmark report: issue2-r2d2-v1-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `r2d2-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:35:32.477589Z`; finished: `2026-12-23T20:35:41.172254Z`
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
| snli | 2/2 | 1.0000 | 0.5000 | 0.5000 | 0.0540 | 0.1386 | 0.1581 | 0.1221 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.5000 | 0.9045 | 1.5175 | 0.2630 | 0.4707 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.1969 | 0.2933 | 0.0228 | 0.2219 |
| overall | 6/6 | 0.8333 | 0.6667 | 0.6667 | 0.3851 | 0.6498 | 0.1480 | 0.2685 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.4167 | 0.5000 | 0.9437 | 2.3026 | 0.2006 | 0.4320 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.6129 | 0.9120 | 0.1705 | 0.3771 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0985 | 0.1478 | 0.0369 | 0.1121 |
| overall | 6/6 | 0.6389 | 0.6667 | 0.5517 | 1.1208 | 0.1360 | 0.2468 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.0000 | 0.5000 | 0.6141 | 0.8725 | 0.0320 | 0.5115 |
| mnli_m | 2 | 0 | 0.5000 | 0.5000 | 0.5938 | 0.7646 | 0.1514 | 0.3810 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0501 | 0.1269 | 0.0002 | 0.1121 |
| overall | 6 | 0 | 0.5000 | 0.6667 | 0.4193 | 0.5880 | 0.0612 | 0.2603 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 2 | 1.0000 | 0.6667 | 0.3912 | 0.9581 |
| mnli_m | 2 | 0 | 0.0000 | 0.0000 | 0.0340 | 0.1665 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.1269 | 0.2533 |
| overall | 6 | 2 | 0.3333 | 0.2222 | 0.1840 | 0.9581 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 0 | 0.0000 |
| snli | B | 5 | 0.4167 |
| snli | C | 7 | 0.5833 |
| mnli_m | A | 4 | 0.3333 |
| mnli_m | B | 4 | 0.3333 |
| mnli_m | C | 4 | 0.3333 |
| alphanli | A | 2 | 0.5000 |
| alphanli | B | 2 | 0.5000 |
| overall | A | 6 | 0.2778 |
| overall | B | 11 | 0.4167 |
| overall | C | 11 | 0.3056 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.1627 |
| snli | B | 4 | 0.4937 |
| snli | C | 4 | 0.5975 |
| mnli_m | A | 4 | 0.5207 |
| mnli_m | B | 4 | 0.6900 |
| mnli_m | C | 4 | 0.6098 |
| alphanli | A | 2 | 0.7777 |
| alphanli | B | 2 | 0.9981 |
| overall | A | 10 | 0.5286 |
| overall | B | 10 | 0.7659 |
| overall | C | 8 | 0.6036 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 312.683 | 315.858 | 316.082 | 1686 | 12 | 1698 | 7.746 |
| mnli_m | 12 | 311.533 | 320.752 | 320.797 | 1620 | 12 | 1632 | 8.693 |
| alphanli | 4 | 303.149 | 305.435 | 305.479 | 478 | 4 | 482 | 4.908 |
| overall | 28 | 310.866 | 320.174 | 320.781 | 3784 | 28 | 3812 | 8.693 |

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
| snli | [0.7, 0.8] | 1 | 0.7650 | 1.0000 |
| snli | [0.8, 0.9] | 0 | n/a | n/a |
| snli | [0.9, 1.0] | 1 | 0.9908 | 1.0000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 0 | n/a | n/a |
| mnli_m | [0.9, 1.0] | 2 | 0.9707 | 0.5000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 1 | 0.5563 | 1.0000 |
| alphanli | [0.6, 0.7] | 0 | n/a | n/a |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 1 | 1.0000 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 1 | 0.5563 | 1.0000 |
| overall | [0.6, 0.7] | 0 | n/a | n/a |
| overall | [0.7, 0.8] | 1 | 0.7650 | 1.0000 |
| overall | [0.8, 0.9] | 0 | n/a | n/a |
| overall | [0.9, 1.0] | 4 | 0.9831 | 0.7500 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | True | entailment=3, neutral=3, contradiction=0 | 0.4330 | 0.9581 | 0 vs 5: 0.9581 |
| snli | `2705659087.jpg#2r1c` | True | entailment=1, neutral=3, contradiction=2 | 0.3494 | 0.6676 | 2 vs 3: 0.6676 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.2533 | 0.2533 | 0 vs 1: 0.2533 |
| mnli_m | `59234e` | False | entailment=0, neutral=6, contradiction=0 | 0.0651 | 0.1665 | 0 vs 2: 0.1665 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0030 | 0.0069 | 1 vs 5: 0.0069 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0004 | 0.0004 | 0 vs 1: 0.0004 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `59234e` | neutral | entailment | 0.9505 | 0.9257 | False |
