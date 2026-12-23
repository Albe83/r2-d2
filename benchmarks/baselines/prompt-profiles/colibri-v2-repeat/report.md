# ChaosNLI System One benchmark report: issue2-colibri-v2-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v2`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T21:13:54.715003Z`; finished: `2026-12-23T21:16:40.480663Z`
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
| snli | 10/10 | 0.6000 | 0.9000 | 0.9000 | 0.7705 | 2.2669 | 0.0851 | 0.3615 |
| mnli_m | 10/10 | 0.8000 | 0.7000 | 0.7000 | 0.3606 | 1.2502 | 0.1893 | 0.2361 |
| alphanli | 10/10 | 0.9000 | 0.9000 | 0.9000 | 0.2436 | 0.3871 | 0.0540 | 0.1875 |
| overall | 30/30 | 0.7667 | 0.8333 | 0.8333 | 0.4582 | 1.3014 | 0.1095 | 0.2462 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.6000 | 0.9000 | 0.7849 | 2.5167 | 0.0822 | 0.3843 |
| mnli_m | 10/10 | 0.7900 | 0.6900 | 0.3592 | 1.2294 | 0.1906 | 0.1340 |
| alphanli | 10/10 | 0.7800 | 0.8700 | 0.3064 | 0.4397 | 0.0553 | 0.1002 |
| overall | 30/30 | 0.7233 | 0.8200 | 0.4835 | 1.3953 | 0.1094 | 0.1947 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.6000 | 0.9000 | 0.7834 | 2.4249 | 0.0805 | 0.4200 |
| mnli_m | 10 | 0 | 0.8000 | 0.7000 | 0.3528 | 1.1856 | 0.1850 | 0.2017 |
| alphanli | 10 | 0 | 0.7000 | 0.9000 | 0.2811 | 0.3769 | 0.0431 | 0.1623 |
| overall | 30 | 0 | 0.7000 | 0.8333 | 0.4724 | 1.3292 | 0.1029 | 0.2379 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.0000 | 0.0000 | 0.0026 | 0.0591 |
| mnli_m | 10 | 1 | 0.1000 | 0.0189 | 0.0121 | 0.2838 |
| alphanli | 10 | 3 | 0.3000 | 0.1105 | 0.0234 | 0.4274 |
| overall | 30 | 4 | 0.1333 | 0.0432 | 0.0127 | 0.4274 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.1000 |
| snli | B | 160 | 0.8000 |
| snli | C | 20 | 0.1000 |
| mnli_m | A | 80 | 0.4000 |
| mnli_m | B | 82 | 0.4100 |
| mnli_m | C | 38 | 0.1900 |
| alphanli | A | 58 | 0.2900 |
| alphanli | B | 142 | 0.7100 |
| overall | A | 158 | 0.2633 |
| overall | B | 384 | 0.6400 |
| overall | C | 58 | 0.0967 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.9999 |
| snli | B | 80 | 0.9632 |
| snli | C | 100 | 0.1727 |
| mnli_m | A | 80 | 0.7717 |
| mnli_m | B | 60 | 0.9325 |
| mnli_m | C | 60 | 0.5465 |
| alphanli | A | 80 | 0.5435 |
| alphanli | B | 120 | 0.9054 |
| overall | A | 180 | 0.6956 |
| overall | B | 260 | 0.9294 |
| overall | C | 160 | 0.3129 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 311.752 | 319.737 | 328.351 | 26860 | 200 | 27060 | 164.251 |
| mnli_m | 200 | 305.204 | 319.135 | 334.626 | 29000 | 200 | 29200 | 164.220 |
| alphanli | 200 | 283.224 | 303.944 | 306.570 | 21560 | 200 | 21760 | 163.607 |
| overall | 600 | 302.584 | 318.661 | 329.202 | 77420 | 600 | 78020 | 165.759 |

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
| snli | [0.8, 0.9] | 2 | 0.8672 | 0.5000 |
| snli | [0.9, 1.0] | 8 | 0.9851 | 0.6250 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 1 | 0.5814 | 1.0000 |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 1 | 0.7641 | 0.0000 |
| mnli_m | [0.8, 0.9] | 2 | 0.8842 | 1.0000 |
| mnli_m | [0.9, 1.0] | 6 | 0.9911 | 0.8333 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 3 | 0.6494 | 1.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 7 | 0.9747 | 0.8571 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 1 | 0.5814 | 1.0000 |
| overall | [0.6, 0.7] | 3 | 0.6494 | 1.0000 |
| overall | [0.7, 0.8] | 1 | 0.7641 | 0.0000 |
| overall | [0.8, 0.9] | 4 | 0.8757 | 0.7500 |
| overall | [0.9, 1.0] | 21 | 0.9833 | 0.7619 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | True | hyp1=11, hyp2=9 | 0.0701 | 0.4274 | 11 vs 19: 0.4274 |
| alphanli | `adcbb33f-7b7e-463a-88b8-834fee67198f1` | True | hyp1=5, hyp2=15 | 0.0913 | 0.3791 | 7 vs 18: 0.3791 |
| mnli_m | `15771c` | True | entailment=0, neutral=2, contradiction=18 | 0.0283 | 0.2838 | 8 vs 11: 0.2838 |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | True | hyp1=2, hyp2=18 | 0.0578 | 0.2648 | 4 vs 16: 0.2648 |
| mnli_m | `59234e` | False | entailment=0, neutral=20, contradiction=0 | 0.0596 | 0.2137 | 9 vs 12: 0.2137 |
| mnli_m | `132084e` | False | entailment=20, neutral=0, contradiction=0 | 0.0145 | 0.0972 | 5 vs 12: 0.0972 |
| snli | `3181701312.jpg#2r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0121 | 0.0591 | 5 vs 19: 0.0591 |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | False | hyp1=0, hyp2=20 | 0.0076 | 0.0560 | 12 vs 17: 0.0560 |
| snli | `2705659087.jpg#2r1c` | False | entailment=0, neutral=0, contradiction=20 | 0.0074 | 0.0504 | 1 vs 16: 0.0504 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0069 | 0.0394 | 3 vs 4: 0.0394 |
| mnli_m | `40867c` | False | entailment=0, neutral=20, contradiction=0 | 0.0038 | 0.0362 | 6 vs 18: 0.0362 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=20, hyp2=0 | 0.0050 | 0.0360 | 8 vs 15: 0.0360 |
| mnli_m | `53438c` | False | entailment=0, neutral=0, contradiction=20 | 0.0039 | 0.0262 | 1 vs 6: 0.0262 |
| snli | `3634032601.jpg#2r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0042 | 0.0200 | 5 vs 19: 0.0200 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=20, hyp2=0 | 0.0022 | 0.0199 | 2 vs 10: 0.0199 |
| mnli_m | `140782n` | False | entailment=20, neutral=0, contradiction=0 | 0.0032 | 0.0158 | 6 vs 13: 0.0158 |
| snli | `2746943665.jpg#1r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0009 | 0.0069 | 6 vs 15: 0.0069 |
| snli | `6272230270.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0012 | 0.0068 | 0 vs 11: 0.0068 |
| mnli_m | `18874n` | False | entailment=0, neutral=20, contradiction=0 | 0.0008 | 0.0032 | 6 vs 10: 0.0032 |
| mnli_m | `90039e` | False | entailment=20, neutral=0, contradiction=0 | 0.0003 | 0.0013 | 8 vs 14: 0.0013 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `116111e` | entailment | contradiction | 1.0000 | 0.9999 | False |
| snli | `8081167161.jpg#0r1c` | neutral | contradiction | 0.9990 | 0.9984 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9885 | 0.9828 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.9813 | 0.9720 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.9158 | 0.8317 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.8848 | 0.8273 | False |
| mnli_m | `59234e` | neutral | entailment | 0.7641 | 0.6461 | False |
