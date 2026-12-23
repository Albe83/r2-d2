# ChaosNLI System One benchmark report: baseline-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Git SHA: `45c46f792592e9b3692967ef88458b2a621e2022` (dirty=True)
- Started: `2026-12-23T18:39:05.662197Z`; finished: `2026-12-23T18:42:03.005455Z`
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
| snli | 10/10 | 0.6000 | 0.9000 | 0.9000 | 0.8180 | 3.1078 | 0.0964 | 0.4576 |
| mnli_m | 10/10 | 0.7000 | 0.6000 | 0.6000 | 0.5083 | 1.4710 | 0.1697 | 0.3033 |
| alphanli | 10/10 | 0.8000 | 1.0000 | 1.0000 | 0.2714 | 0.4052 | 0.0236 | 0.1622 |
| overall | 30/30 | 0.7000 | 0.8333 | 0.8333 | 0.5326 | 1.6613 | 0.0966 | 0.3077 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.6000 | 0.9000 | 0.8137 | 3.1403 | 0.1048 | 0.4442 |
| mnli_m | 10/10 | 0.7000 | 0.6000 | 0.5122 | 1.4776 | 0.1696 | 0.3088 |
| alphanli | 10/10 | 0.8050 | 0.9950 | 0.2751 | 0.4265 | 0.0288 | 0.1689 |
| overall | 30/30 | 0.7017 | 0.8317 | 0.5337 | 1.6815 | 0.1011 | 0.3025 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.6000 | 0.9000 | 0.8132 | 3.1243 | 0.1042 | 0.4482 |
| mnli_m | 10 | 0 | 0.7000 | 0.6000 | 0.5115 | 1.4774 | 0.1692 | 0.3088 |
| alphanli | 10 | 0 | 0.8000 | 1.0000 | 0.2737 | 0.4231 | 0.0275 | 0.1657 |
| overall | 30 | 0 | 0.7000 | 0.8333 | 0.5328 | 1.6749 | 0.1003 | 0.3075 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.0000 | 0.0000 | 0.0008 | 0.0346 |
| mnli_m | 10 | 0 | 0.0000 | 0.0000 | 0.0009 | 0.0221 |
| alphanli | 10 | 1 | 0.1000 | 0.0100 | 0.0020 | 0.0944 |
| overall | 30 | 1 | 0.0333 | 0.0033 | 0.0012 | 0.0944 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.1000 |
| snli | B | 160 | 0.8000 |
| snli | C | 20 | 0.1000 |
| mnli_m | A | 60 | 0.3000 |
| mnli_m | B | 100 | 0.5000 |
| mnli_m | C | 40 | 0.2000 |
| alphanli | A | 79 | 0.3950 |
| alphanli | B | 121 | 0.6050 |
| overall | A | 159 | 0.2650 |
| overall | B | 381 | 0.6350 |
| overall | C | 60 | 0.1000 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.7462 |
| snli | B | 80 | 0.9676 |
| snli | C | 100 | 0.1793 |
| mnli_m | A | 80 | 0.5605 |
| mnli_m | B | 60 | 0.8451 |
| mnli_m | C | 60 | 0.5010 |
| alphanli | A | 80 | 0.7025 |
| alphanli | B | 120 | 0.8782 |
| overall | A | 180 | 0.6442 |
| overall | B | 260 | 0.8981 |
| overall | C | 160 | 0.3000 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 312.817 | 319.493 | 321.671 | 28060 | 200 | 28260 | 175.790 |
| mnli_m | 200 | 310.841 | 323.967 | 325.630 | 30200 | 200 | 30400 | 175.766 |
| alphanli | 200 | 296.421 | 312.332 | 314.300 | 22760 | 200 | 22960 | 175.174 |
| overall | 600 | 308.454 | 321.674 | 324.534 | 81020 | 600 | 81620 | 177.337 |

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
| snli | [0.7, 0.8] | 2 | 0.7667 | 1.0000 |
| snli | [0.8, 0.9] | 1 | 0.8706 | 1.0000 |
| snli | [0.9, 1.0] | 7 | 0.9971 | 0.4286 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 2 | 0.6905 | 0.5000 |
| mnli_m | [0.7, 0.8] | 1 | 0.7056 | 1.0000 |
| mnli_m | [0.8, 0.9] | 3 | 0.8461 | 1.0000 |
| mnli_m | [0.9, 1.0] | 4 | 0.9738 | 0.5000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 1 | 0.6806 | 0.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 1 | 0.8194 | 1.0000 |
| alphanli | [0.9, 1.0] | 8 | 0.9701 | 0.8750 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 3 | 0.6872 | 0.3333 |
| overall | [0.7, 0.8] | 3 | 0.7463 | 1.0000 |
| overall | [0.8, 0.9] | 5 | 0.8457 | 1.0000 |
| overall | [0.9, 1.0] | 19 | 0.9808 | 0.6316 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | True | hyp1=19, hyp2=1 | 0.0084 | 0.0944 | 14 vs 18: 0.0944 |
| alphanli | `adcbb33f-7b7e-463a-88b8-834fee67198f1` | False | hyp1=20, hyp2=0 | 0.0100 | 0.0467 | 6 vs 8: 0.0467 |
| snli | `2705659087.jpg#2r1c` | False | entailment=0, neutral=0, contradiction=20 | 0.0075 | 0.0346 | 1 vs 7: 0.0346 |
| mnli_m | `132084e` | False | entailment=20, neutral=0, contradiction=0 | 0.0069 | 0.0221 | 0 vs 4: 0.0221 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0018 | 0.0055 | 12 vs 18: 0.0055 |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | False | hyp1=0, hyp2=20 | 0.0008 | 0.0036 | 2 vs 11: 0.0036 |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | False | hyp1=0, hyp2=20 | 0.0004 | 0.0023 | 6 vs 7: 0.0023 |
| snli | `8081167161.jpg#0r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0004 | 0.0012 | 0 vs 1: 0.0012 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | False | hyp1=0, hyp2=20 | 0.0002 | 0.0011 | 1 vs 7: 0.0011 |
| snli | `6272230270.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0001 | 0.0005 | 1 vs 13: 0.0005 |
| mnli_m | `18874n` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0001 | 13 vs 17: 0.0001 |
| snli | `3634032601.jpg#2r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 8 vs 10: 0.0000 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 12 vs 19: 0.0000 |
| snli | `3423379643.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `a78ea2b4-32ac-4319-8253-bfbf3aaa8e30-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `c476d3dc-8152-432c-89c8-e1a33ad9b426-1` | False | hyp1=0, hyp2=20 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=20, hyp2=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=20, hyp2=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `116111e` | False | entailment=20, neutral=0, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |
| mnli_m | `140782n` | False | entailment=0, neutral=20, contradiction=0 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.9999 | 0.9998 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9998 | 0.9997 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.9959 | 0.9938 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9953 | 0.9929 | False |
| snli | `8081167161.jpg#0r1c` | neutral | contradiction | 0.9843 | 0.9765 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.9215 | 0.8430 | False |
| mnli_m | `59234e` | neutral | entailment | 0.9086 | 0.8629 | False |
| mnli_m | `140782n` | neutral | entailment | 0.6860 | 0.5290 | False |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | hyp1 | hyp2 | 0.6806 | 0.3612 | False |
