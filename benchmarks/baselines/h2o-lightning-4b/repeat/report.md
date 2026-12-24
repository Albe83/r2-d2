# ChaosNLI System One benchmark report: h2o-lightning-4b-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `91c9033187f4797747fdcbf6fb3ff3745760ae37` (dirty=False)
- Started: `2026-12-24T00:27:06.076474Z`; finished: `2026-12-24T00:32:12.276557Z`
- Planned jobs: `600`

## Coverage and failures

| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 200 | 200 | 0 | 0 | 0.0000 | 10 | 0 | 0 |
| mnli_m | 10 | 200 | 200 | 0 | 0 | 0.0000 | 10 | 0 | 0 |
| alphanli | 10 | 200 | 200 | 0 | 0 | 0.0000 | 10 | 0 | 0 |
| overall | 30 | 600 | 600 | 0 | 0 | 0.0000 | 30 | 0 | 0 |

## Canonical order results

| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.5000 | 0.8000 | 0.8000 | 0.5522 | 0.7841 | 0.0824 | 0.3877 |
| mnli_m | 10/10 | 0.9000 | 0.8000 | 0.8000 | 0.2467 | 0.5184 | 0.0726 | 0.2164 |
| alphanli | 10/10 | 0.9000 | 0.9000 | 0.9000 | 0.2356 | 0.3881 | 0.0429 | 0.1690 |
| overall | 30/30 | 0.7667 | 0.8333 | 0.8333 | 0.3448 | 0.5635 | 0.0660 | 0.1125 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.5000 | 0.8000 | 0.5522 | 0.7841 | 0.0824 | 0.3877 |
| mnli_m | 10/10 | 0.9000 | 0.8000 | 0.2467 | 0.5184 | 0.0726 | 0.2164 |
| alphanli | 10/10 | 0.9000 | 0.9000 | 0.2356 | 0.3881 | 0.0429 | 0.1690 |
| overall | 30/30 | 0.7667 | 0.8333 | 0.3448 | 0.5635 | 0.0660 | 0.1125 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.5000 | 0.8000 | 0.5522 | 0.7841 | 0.0824 | 0.3877 |
| mnli_m | 10 | 0 | 0.9000 | 0.8000 | 0.2467 | 0.5184 | 0.0726 | 0.2164 |
| alphanli | 10 | 0 | 0.9000 | 0.9000 | 0.2356 | 0.3881 | 0.0429 | 0.1690 |
| overall | 30 | 0 | 0.7667 | 0.8333 | 0.3448 | 0.5635 | 0.0660 | 0.1125 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| mnli_m | 10 | 0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| alphanli | 10 | 0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| overall | 30 | 0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 40 | 0.2000 |
| snli | B | 140 | 0.7000 |
| snli | C | 20 | 0.1000 |
| mnli_m | A | 100 | 0.5000 |
| mnli_m | B | 60 | 0.3000 |
| mnli_m | C | 40 | 0.2000 |
| alphanli | A | 60 | 0.3000 |
| alphanli | B | 140 | 0.7000 |
| overall | A | 200 | 0.3333 |
| overall | B | 340 | 0.5667 |
| overall | C | 60 | 0.1000 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.9448 |
| snli | B | 80 | 0.7405 |
| snli | C | 100 | 0.4174 |
| mnli_m | A | 80 | 0.8839 |
| mnli_m | B | 60 | 0.8352 |
| mnli_m | C | 60 | 0.4830 |
| alphanli | A | 80 | 0.6319 |
| alphanli | B | 120 | 0.8547 |
| overall | A | 180 | 0.7787 |
| overall | B | 260 | 0.8151 |
| overall | C | 160 | 0.4420 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 524.130 | 565.743 | 636.641 | 29060 | 0 | 29060 | 303.489 |
| mnli_m | 200 | 537.280 | 737.667 | 742.925 | 31200 | 0 | 31200 | 303.375 |
| alphanli | 200 | 447.791 | 461.200 | 501.393 | 23960 | 0 | 23960 | 302.443 |
| overall | 600 | 515.804 | 594.340 | 737.921 | 84220 | 0 | 84220 | 306.192 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 2 | 0.5349 | 0.0000 |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 3 | 0.8316 | 0.0000 |
| snli | [0.9, 1.0] | 5 | 0.9375 | 1.0000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 1 | 0.5659 | 1.0000 |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 1 | 0.7182 | 1.0000 |
| mnli_m | [0.8, 0.9] | 5 | 0.8663 | 1.0000 |
| mnli_m | [0.9, 1.0] | 3 | 0.9266 | 0.6667 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 1 | 0.5741 | 1.0000 |
| alphanli | [0.6, 0.7] | 1 | 0.6305 | 1.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 3 | 0.8525 | 0.6667 |
| alphanli | [0.9, 1.0] | 5 | 0.9326 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 4 | 0.5525 | 0.5000 |
| overall | [0.6, 0.7] | 1 | 0.6305 | 1.0000 |
| overall | [0.7, 0.8] | 1 | 0.7182 | 1.0000 |
| overall | [0.8, 0.9] | 11 | 0.8531 | 0.6364 |
| overall | [0.9, 1.0] | 13 | 0.9331 | 0.9231 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `a78ea2b4-32ac-4319-8253-bfbf3aaa8e30-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `adcbb33f-7b7e-463a-88b8-834fee67198f1` | False | hyp1=20, hyp2=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `c476d3dc-8152-432c-89c8-e1a33ad9b426-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=20, hyp2=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=20, hyp2=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `116111e` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `132084e` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `140782n` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `15771c` | False | entailment=0, neutral=0, contradiction=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `18874n` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `40867c` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `53438c` | False | entailment=0, neutral=0, contradiction=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `59234e` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `90039e` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `116111e` | entailment | contradiction | 0.9387 | 0.9080 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.8845 | 0.7689 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8513 | 0.7770 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.8253 | 0.7380 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.8182 | 0.7273 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.5465 | 0.3198 | False |
| snli | `2705659087.jpg#2r1c` | neutral | contradiction | 0.5233 | 0.2849 | False |
