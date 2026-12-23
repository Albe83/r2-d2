# ChaosNLI System One benchmark report: issue2-cole-v1-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `cole-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:52:57.632644Z`; finished: `2026-12-23T20:55:44.312821Z`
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
| snli | 10/10 | 0.7000 | 0.4000 | 0.4000 | 0.5408 | 0.9475 | 0.1911 | 0.3012 |
| mnli_m | 10/10 | 0.5000 | 0.6000 | 0.6000 | 0.8320 | 2.2236 | 0.2759 | 0.3734 |
| alphanli | 10/10 | 0.8000 | 1.0000 | 1.0000 | 0.4270 | 0.9251 | 0.0797 | 0.2620 |
| overall | 30/30 | 0.6667 | 0.6667 | 0.6667 | 0.5999 | 1.3654 | 0.1822 | 0.2537 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.6800 | 0.4900 | 0.5299 | 0.8654 | 0.1718 | 0.1702 |
| mnli_m | 10/10 | 0.5550 | 0.6150 | 0.7347 | 2.1921 | 0.2449 | 0.3094 |
| alphanli | 10/10 | 0.7150 | 0.9150 | 0.4878 | 0.9932 | 0.0946 | 0.2225 |
| overall | 30/30 | 0.6500 | 0.6733 | 0.5841 | 1.3503 | 0.1704 | 0.2205 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.7000 | 0.4000 | 0.4987 | 0.8054 | 0.1600 | 0.2114 |
| mnli_m | 10 | 0 | 0.5000 | 0.6000 | 0.7010 | 2.0197 | 0.2236 | 0.4201 |
| alphanli | 10 | 0 | 0.7000 | 0.9000 | 0.4667 | 0.9156 | 0.0865 | 0.2861 |
| overall | 30 | 0 | 0.6333 | 0.6333 | 0.5555 | 1.2469 | 0.1567 | 0.2498 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 5 | 0.5000 | 0.1674 | 0.0287 | 0.5334 |
| mnli_m | 10 | 2 | 0.2000 | 0.0816 | 0.0399 | 0.6383 |
| alphanli | 10 | 2 | 0.2000 | 0.0963 | 0.0200 | 0.4357 |
| overall | 30 | 9 | 0.3000 | 0.1151 | 0.0295 | 0.6383 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 8 | 0.0400 |
| snli | B | 90 | 0.4500 |
| snli | C | 102 | 0.5100 |
| mnli_m | A | 47 | 0.2350 |
| mnli_m | B | 76 | 0.3800 |
| mnli_m | C | 77 | 0.3850 |
| alphanli | A | 75 | 0.3750 |
| alphanli | B | 125 | 0.6250 |
| overall | A | 130 | 0.2167 |
| overall | B | 291 | 0.4850 |
| overall | C | 179 | 0.2983 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 0.4225 |
| snli | B | 80 | 0.6616 |
| snli | C | 100 | 0.5181 |
| mnli_m | A | 80 | 0.3659 |
| mnli_m | B | 60 | 0.8256 |
| mnli_m | C | 60 | 0.4241 |
| alphanli | A | 80 | 0.6081 |
| alphanli | B | 120 | 0.7835 |
| overall | A | 180 | 0.4799 |
| overall | B | 260 | 0.7557 |
| overall | C | 160 | 0.4829 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 311.416 | 319.685 | 328.068 | 27060 | 200 | 27260 | 165.157 |
| mnli_m | 200 | 305.163 | 323.602 | 327.255 | 29200 | 200 | 29400 | 165.142 |
| alphanli | 200 | 285.290 | 306.923 | 317.215 | 21760 | 200 | 21960 | 164.523 |
| overall | 600 | 302.778 | 320.400 | 326.893 | 78020 | 600 | 78620 | 166.674 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 2 | 0.5480 | 1.0000 |
| snli | [0.6, 0.7] | 4 | 0.6568 | 0.5000 |
| snli | [0.7, 0.8] | 2 | 0.7249 | 1.0000 |
| snli | [0.8, 0.9] | 0 | n/a | n/a |
| snli | [0.9, 1.0] | 2 | 0.9655 | 0.5000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 3 | 0.7504 | 0.6667 |
| mnli_m | [0.8, 0.9] | 2 | 0.8542 | 0.0000 |
| mnli_m | [0.9, 1.0] | 5 | 0.9549 | 0.6000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 2 | 0.6671 | 1.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 8 | 0.9943 | 0.7500 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 2 | 0.5480 | 1.0000 |
| overall | [0.6, 0.7] | 6 | 0.6603 | 0.6667 |
| overall | [0.7, 0.8] | 5 | 0.7402 | 0.8000 |
| overall | [0.8, 0.9] | 2 | 0.8542 | 0.0000 |
| overall | [0.9, 1.0] | 15 | 0.9773 | 0.6667 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `140782n` | True | entailment=7, neutral=0, contradiction=13 | 0.1210 | 0.6383 | 15 vs 18: 0.6383 |
| snli | `24467676.jpg#1r1e` | True | entailment=8, neutral=0, contradiction=12 | 0.0992 | 0.5334 | 13 vs 17: 0.5334 |
| mnli_m | `53438c` | True | entailment=0, neutral=16, contradiction=4 | 0.1063 | 0.4823 | 15 vs 16: 0.4823 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | True | hyp1=9, hyp2=11 | 0.1089 | 0.4357 | 6 vs 12: 0.4357 |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | True | hyp1=6, hyp2=14 | 0.0843 | 0.3377 | 5 vs 6: 0.3377 |
| mnli_m | `40867c` | False | entailment=0, neutral=20, contradiction=0 | 0.0483 | 0.2338 | 2 vs 4: 0.2338 |
| mnli_m | `132084e` | False | entailment=0, neutral=0, contradiction=20 | 0.0347 | 0.2189 | 3 vs 17: 0.2189 |
| snli | `8081167161.jpg#0r1c` | True | entailment=0, neutral=9, contradiction=11 | 0.0507 | 0.2178 | 2 vs 9: 0.2178 |
| snli | `779266595.jpg#4r1n` | True | entailment=0, neutral=17, contradiction=3 | 0.0315 | 0.2164 | 8 vs 9: 0.2164 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0273 | 0.1768 | 3 vs 10: 0.1768 |
| snli | `3181701312.jpg#2r1n` | True | entailment=0, neutral=2, contradiction=18 | 0.0348 | 0.1646 | 6 vs 9: 0.1646 |
| mnli_m | `59234e` | False | entailment=0, neutral=0, contradiction=20 | 0.0234 | 0.1508 | 5 vs 17: 0.1508 |
| snli | `2705659087.jpg#2r1c` | False | entailment=0, neutral=0, contradiction=20 | 0.0213 | 0.1336 | 0 vs 6: 0.1336 |
| mnli_m | `15771c` | False | entailment=0, neutral=0, contradiction=20 | 0.0190 | 0.1152 | 0 vs 2: 0.1152 |
| snli | `3423379643.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0202 | 0.1020 | 4 vs 8: 0.1020 |
| snli | `2746943665.jpg#1r1c` | True | entailment=0, neutral=2, contradiction=18 | 0.0140 | 0.0932 | 9 vs 15: 0.0932 |
| mnli_m | `18874n` | False | entailment=0, neutral=20, contradiction=0 | 0.0117 | 0.0840 | 0 vs 13: 0.0840 |
| snli | `3634032601.jpg#2r1c` | False | entailment=0, neutral=0, contradiction=20 | 0.0080 | 0.0521 | 11 vs 17: 0.0521 |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | False | hyp1=20, hyp2=0 | 0.0050 | 0.0328 | 15 vs 17: 0.0328 |
| snli | `6272230270.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0048 | 0.0327 | 2 vs 7: 0.0327 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `116111e` | entailment | contradiction | 1.0000 | 1.0000 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.9944 | 0.9888 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.9874 | 0.9811 | False |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | hyp1 | hyp2 | 0.9614 | 0.9228 | False |
| mnli_m | `132084e` | contradiction | entailment | 0.9059 | 0.8588 | False |
| mnli_m | `59234e` | contradiction | entailment | 0.8650 | 0.7975 | False |
| mnli_m | `53438c` | neutral | contradiction | 0.8434 | 0.7650 | False |
| mnli_m | `140782n` | contradiction | entailment | 0.7490 | 0.6236 | False |
| snli | `3181701312.jpg#2r1n` | contradiction | neutral | 0.6714 | 0.5072 | False |
| snli | `24467676.jpg#1r1e` | contradiction | entailment | 0.6618 | 0.4927 | False |
