# ChaosNLI System One benchmark report: baseline-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Git SHA: `45c46f792592e9b3692967ef88458b2a621e2022` (dirty=True)
- Started: `2026-12-23T18:31:41.425263Z`; finished: `2026-12-23T18:31:50.149238Z`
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
| snli | 2/2 | 1.0000 | 0.5000 | 0.5000 | 0.0305 | 0.1320 | 0.1246 | 0.1237 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.5000 | 0.8264 | 1.2021 | 0.2343 | 0.4536 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0326 | 0.0996 | 0.0005 | 0.0903 |
| overall | 6/6 | 0.8333 | 0.6667 | 0.6667 | 0.2965 | 0.4779 | 0.1198 | 0.2225 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.4167 | 0.4167 | 0.8185 | 1.8022 | 0.1561 | 0.4841 |
| mnli_m | 2/2 | 0.6667 | 0.6667 | 0.6001 | 0.9751 | 0.1759 | 0.3704 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0163 | 0.0501 | 0.0281 | 0.0455 |
| overall | 6/6 | 0.6944 | 0.6944 | 0.4783 | 0.9425 | 0.1200 | 0.2001 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.5000 | 0.0000 | 0.5773 | 0.7975 | 0.0238 | 0.5390 |
| mnli_m | 2 | 0 | 0.5000 | 0.5000 | 0.5513 | 0.6846 | 0.1442 | 0.3699 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0082 | 0.0476 | 0.0104 | 0.0455 |
| overall | 6 | 0 | 0.6667 | 0.5000 | 0.3789 | 0.5099 | 0.0595 | 0.3181 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 2 | 1.0000 | 0.5667 | 0.2855 | 0.7048 |
| mnli_m | 2 | 1 | 0.5000 | 0.2667 | 0.0594 | 0.3472 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.0472 | 0.0941 |
| overall | 6 | 3 | 0.5000 | 0.2778 | 0.1307 | 0.7048 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 3 | 0.2500 |
| snli | B | 4 | 0.3333 |
| snli | C | 5 | 0.4167 |
| mnli_m | A | 3 | 0.2500 |
| mnli_m | B | 4 | 0.3333 |
| mnli_m | C | 5 | 0.4167 |
| alphanli | A | 2 | 0.5000 |
| alphanli | B | 2 | 0.5000 |
| overall | A | 8 | 0.3333 |
| overall | B | 10 | 0.3889 |
| overall | C | 10 | 0.2778 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3208 |
| snli | B | 4 | 0.4858 |
| snli | C | 4 | 0.5721 |
| mnli_m | A | 4 | 0.5257 |
| mnli_m | B | 4 | 0.6524 |
| mnli_m | C | 4 | 0.7030 |
| alphanli | A | 2 | 0.9094 |
| alphanli | B | 2 | 0.9997 |
| overall | A | 10 | 0.6316 |
| overall | B | 10 | 0.7537 |
| overall | C | 8 | 0.6376 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 313.333 | 317.963 | 318.305 | 1686 | 12 | 1698 | 7.771 |
| mnli_m | 12 | 310.357 | 324.127 | 327.453 | 1620 | 12 | 1632 | 8.723 |
| alphanli | 4 | 305.301 | 308.752 | 308.911 | 478 | 4 | 482 | 4.933 |
| overall | 28 | 311.054 | 320.274 | 326.243 | 3784 | 28 | 3812 | 8.723 |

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
| snli | [0.8, 0.9] | 2 | 0.8763 | 1.0000 |
| snli | [0.9, 1.0] | 0 | n/a | n/a |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 0 | n/a | n/a |
| mnli_m | [0.9, 1.0] | 2 | 0.9536 | 0.5000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 0 | n/a | n/a |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 1 | 0.8194 | 1.0000 |
| alphanli | [0.9, 1.0] | 1 | 1.0000 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 0 | n/a | n/a |
| overall | [0.7, 0.8] | 0 | n/a | n/a |
| overall | [0.8, 0.9] | 3 | 0.8574 | 1.0000 |
| overall | [0.9, 1.0] | 3 | 0.9691 | 0.6667 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | True | entailment=4, neutral=2, contradiction=0 | 0.3479 | 0.7048 | 2 vs 4: 0.7048 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.2231 | 0.5462 | 0 vs 2: 0.5462 |
| mnli_m | `59234e` | True | entailment=2, neutral=4, contradiction=0 | 0.1186 | 0.3472 | 1 vs 5: 0.3472 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.0941 | 0.0941 | 0 vs 1: 0.0941 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0002 | 0.0007 | 0 vs 2: 0.0007 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0002 | 0.0002 | 0 vs 1: 0.0002 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `59234e` | neutral | entailment | 0.9086 | 0.8629 | False |
