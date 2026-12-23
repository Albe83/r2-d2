# ChaosNLI System One benchmark report: issue2-r2d2-v1-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `r2d2-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:42:47.690201Z`; finished: `2026-12-23T20:45:36.364035Z`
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
| snli | 10/10 | 0.6000 | 0.9000 | 0.9000 | 0.7960 | 2.5975 | 0.0876 | 0.4183 |
| mnli_m | 10/10 | 0.6000 | 0.5000 | 0.5000 | 0.5596 | 1.7512 | 0.2059 | 0.3633 |
| alphanli | 10/10 | 0.8000 | 1.0000 | 1.0000 | 0.2544 | 0.4066 | 0.0327 | 0.1707 |
| overall | 30/30 | 0.6667 | 0.8000 | 0.8000 | 0.5367 | 1.5851 | 0.1087 | 0.3174 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.5600 | 0.9400 | 0.8069 | 2.6550 | 0.0849 | 0.4012 |
| mnli_m | 10/10 | 0.7050 | 0.6050 | 0.4944 | 1.5609 | 0.1875 | 0.1974 |
| alphanli | 10/10 | 0.7700 | 0.9200 | 0.3358 | 0.5315 | 0.0431 | 0.1469 |
| overall | 30/30 | 0.6783 | 0.8217 | 0.5457 | 1.5825 | 0.1052 | 0.2388 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.6000 | 0.9000 | 0.8020 | 2.5076 | 0.0821 | 0.4248 |
| mnli_m | 10 | 0 | 0.7000 | 0.6000 | 0.4773 | 1.4682 | 0.1754 | 0.3154 |
| alphanli | 10 | 0 | 0.7000 | 0.9000 | 0.3181 | 0.4923 | 0.0339 | 0.1948 |
| overall | 30 | 0 | 0.6667 | 0.8000 | 0.5325 | 1.4894 | 0.0971 | 0.2840 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 1 | 0.1000 | 0.0505 | 0.0059 | 0.2419 |
| mnli_m | 10 | 2 | 0.2000 | 0.0458 | 0.0217 | 0.2595 |
| alphanli | 10 | 2 | 0.2000 | 0.0916 | 0.0174 | 0.5175 |
| overall | 30 | 5 | 0.1667 | 0.0626 | 0.0150 | 0.5175 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.1000 |
| snli | B | 168 | 0.8400 |
| snli | C | 12 | 0.0600 |
| mnli_m | A | 63 | 0.3150 |
| mnli_m | B | 99 | 0.4950 |
| mnli_m | C | 38 | 0.1900 |
| alphanli | A | 64 | 0.3200 |
| alphanli | B | 136 | 0.6800 |
| overall | A | 147 | 0.2450 |
| overall | B | 403 | 0.6717 |
| overall | C | 50 | 0.0833 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.9953 |
| snli | B | 80 | 0.9901 |
| snli | C | 100 | 0.1261 |
| mnli_m | A | 80 | 0.5872 |
| mnli_m | B | 60 | 0.8702 |
| mnli_m | C | 60 | 0.5509 |
| alphanli | A | 80 | 0.6064 |
| alphanli | B | 120 | 0.8851 |
| overall | A | 180 | 0.6411 |
| overall | B | 260 | 0.9140 |
| overall | C | 160 | 0.2854 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 313.696 | 320.619 | 323.239 | 28060 | 200 | 28260 | 167.115 |
| mnli_m | 200 | 310.365 | 323.572 | 325.823 | 30200 | 200 | 30400 | 167.087 |
| alphanli | 200 | 295.099 | 313.888 | 316.387 | 22760 | 200 | 22960 | 166.716 |
| overall | 600 | 308.793 | 321.525 | 324.321 | 81020 | 600 | 81620 | 168.668 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 0 | n/a | n/a |
| snli | [0.6, 0.7] | 1 | 0.6440 | 1.0000 |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 1 | 0.8871 | 0.0000 |
| snli | [0.9, 1.0] | 8 | 0.9925 | 0.6250 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 2 | 0.5640 | 0.0000 |
| mnli_m | [0.6, 0.7] | 1 | 0.6103 | 1.0000 |
| mnli_m | [0.7, 0.8] | 1 | 0.7696 | 1.0000 |
| mnli_m | [0.8, 0.9] | 0 | n/a | n/a |
| mnli_m | [0.9, 1.0] | 6 | 0.9807 | 0.6667 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 1 | 0.5219 | 0.0000 |
| alphanli | [0.6, 0.7] | 1 | 0.6663 | 1.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 8 | 0.9815 | 0.8750 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 3 | 0.5500 | 0.0000 |
| overall | [0.6, 0.7] | 3 | 0.6402 | 1.0000 |
| overall | [0.7, 0.8] | 1 | 0.7696 | 1.0000 |
| overall | [0.8, 0.9] | 1 | 0.8871 | 0.0000 |
| overall | [0.9, 1.0] | 22 | 0.9853 | 0.7273 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | True | hyp1=15, hyp2=5 | 0.0946 | 0.5175 | 5 vs 11: 0.5175 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | True | hyp1=9, hyp2=11 | 0.0462 | 0.2850 | 6 vs 18: 0.2850 |
| mnli_m | `140782n` | True | entailment=3, neutral=17, contradiction=0 | 0.0393 | 0.2595 | 6 vs 15: 0.2595 |
| mnli_m | `15771c` | True | entailment=0, neutral=2, contradiction=18 | 0.0636 | 0.2540 | 0 vs 5: 0.2540 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=8, contradiction=12 | 0.0363 | 0.2419 | 6 vs 16: 0.2419 |
| mnli_m | `53438c` | False | entailment=0, neutral=0, contradiction=20 | 0.0322 | 0.2081 | 0 vs 19: 0.2081 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0353 | 0.1591 | 2 vs 12: 0.1591 |
| mnli_m | `40867c` | False | entailment=0, neutral=20, contradiction=0 | 0.0266 | 0.1537 | 2 vs 4: 0.1537 |
| alphanli | `adcbb33f-7b7e-463a-88b8-834fee67198f1` | False | hyp1=20, hyp2=0 | 0.0272 | 0.1407 | 10 vs 12: 0.1407 |
| snli | `6272230270.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0115 | 0.1079 | 15 vs 19: 0.1079 |
| mnli_m | `18874n` | False | entailment=0, neutral=20, contradiction=0 | 0.0058 | 0.0557 | 15 vs 17: 0.0557 |
| mnli_m | `132084e` | False | entailment=20, neutral=0, contradiction=0 | 0.0076 | 0.0417 | 6 vs 11: 0.0417 |
| snli | `3181701312.jpg#2r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0041 | 0.0364 | 6 vs 13: 0.0364 |
| snli | `8081167161.jpg#0r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0043 | 0.0341 | 3 vs 18: 0.0341 |
| mnli_m | `59234e` | False | entailment=0, neutral=20, contradiction=0 | 0.0055 | 0.0267 | 14 vs 19: 0.0267 |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | False | hyp1=0, hyp2=20 | 0.0024 | 0.0160 | 17 vs 19: 0.0160 |
| mnli_m | `116111e` | False | entailment=20, neutral=0, contradiction=0 | 0.0015 | 0.0099 | 6 vs 10: 0.0099 |
| snli | `24467676.jpg#1r1e` | False | entailment=20, neutral=0, contradiction=0 | 0.0016 | 0.0097 | 3 vs 6: 0.0097 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=20, hyp2=0 | 0.0027 | 0.0091 | 3 vs 7: 0.0091 |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | False | hyp1=0, hyp2=20 | 0.0011 | 0.0055 | 4 vs 12: 0.0055 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.9996 | 0.9993 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9992 | 0.9988 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9980 | 0.9970 | False |
| snli | `8081167161.jpg#0r1c` | neutral | contradiction | 0.9793 | 0.9690 | False |
| mnli_m | `59234e` | neutral | entailment | 0.9761 | 0.9641 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.9410 | 0.8821 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.8871 | 0.8307 | False |
| mnli_m | `140782n` | neutral | entailment | 0.5793 | 0.3690 | False |
| mnli_m | `15771c` | neutral | contradiction | 0.5487 | 0.3230 | False |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | hyp1 | hyp2 | 0.5219 | 0.0439 | False |
