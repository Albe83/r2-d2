# ChaosNLI System One benchmark report: h2o-lightning-4b-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `91c9033187f4797747fdcbf6fb3ff3745760ae37` (dirty=False)
- Started: `2026-12-24T00:14:31.540995Z`; finished: `2026-12-24T00:14:45.140740Z`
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
| snli | 2/2 | 0.0000 | 0.5000 | 0.5000 | 1.0237 | 1.4015 | 0.0766 | 0.6873 |
| mnli_m | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0422 | 0.1658 | 0.0203 | 0.1528 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0091 | 0.0665 | 0.0225 | 0.0641 |
| overall | 6/6 | 0.6667 | 0.8333 | 0.8333 | 0.3583 | 0.5446 | 0.0398 | 0.1995 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.1667 | 0.3333 | 0.9729 | 1.3098 | 0.0669 | 0.5909 |
| mnli_m | 2/2 | 1.0000 | 1.0000 | 0.0493 | 0.1799 | 0.0193 | 0.1645 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0087 | 0.0658 | 0.0241 | 0.0635 |
| overall | 6/6 | 0.7222 | 0.7778 | 0.3437 | 0.5185 | 0.0368 | 0.1633 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.0000 | 0.5000 | 0.9719 | 1.3057 | 0.0663 | 0.6702 |
| mnli_m | 2 | 0 | 1.0000 | 1.0000 | 0.0490 | 0.1798 | 0.0190 | 0.1645 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0087 | 0.0658 | 0.0241 | 0.0635 |
| overall | 6 | 0 | 0.6667 | 0.8333 | 0.3432 | 0.5171 | 0.0365 | 0.1897 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 1 | 0.5000 | 0.2667 | 0.0012 | 0.0039 |
| mnli_m | 2 | 0 | 0.0000 | 0.0000 | 0.0006 | 0.0020 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.0001 | 0.0001 |
| overall | 6 | 1 | 0.1667 | 0.0889 | 0.0006 | 0.0039 |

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
| snli | A | 4 | 0.3239 |
| snli | B | 4 | 0.3115 |
| snli | C | 4 | 0.2961 |
| mnli_m | A | 4 | 0.8394 |
| mnli_m | B | 4 | 0.8336 |
| mnli_m | C | 4 | 0.8334 |
| alphanli | A | 2 | 0.9333 |
| alphanli | B | 2 | 0.9398 |
| overall | A | 10 | 0.7324 |
| overall | B | 10 | 0.7299 |
| overall | C | 8 | 0.5647 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 499.876 | 511.472 | 513.203 | 1746 | 0 | 1746 | 12.124 |
| mnli_m | 12 | 485.111 | 514.064 | 514.124 | 1680 | 0 | 1680 | 13.598 |
| alphanli | 4 | 439.705 | 448.504 | 449.177 | 502 | 0 | 502 | 7.576 |
| overall | 28 | 495.299 | 513.874 | 514.102 | 3928 | 0 | 3928 | 13.598 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 1 | 0.5233 | 0.0000 |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 1 | 0.8513 | 0.0000 |
| snli | [0.9, 1.0] | 0 | n/a | n/a |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 2 | 0.8472 | 1.0000 |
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
| alphanli | [0.9, 1.0] | 2 | 0.9359 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 1 | 0.5233 | 0.0000 |
| overall | [0.6, 0.7] | 0 | n/a | n/a |
| overall | [0.7, 0.8] | 0 | n/a | n/a |
| overall | [0.8, 0.9] | 3 | 0.8486 | 0.6667 |
| overall | [0.9, 1.0] | 2 | 0.9359 | 1.0000 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | False | entailment=6, neutral=0, contradiction=0 | 0.0011 | 0.0039 | 0 vs 5: 0.0039 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=4, contradiction=2 | 0.0013 | 0.0035 | 3 vs 4: 0.0035 |
| mnli_m | `59234e` | False | entailment=6, neutral=0, contradiction=0 | 0.0007 | 0.0020 | 0 vs 5: 0.0020 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0004 | 0.0013 | 3 vs 5: 0.0013 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.0001 | 0.0001 | 0 vs 1: 0.0001 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0001 | 0.0001 | 0 vs 1: 0.0001 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8513 | 0.7770 | False |
| snli | `2705659087.jpg#2r1c` | neutral | contradiction | 0.5233 | 0.2849 | False |
