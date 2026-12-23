# ChaosNLI System One benchmark report: issue2-colibri-v1-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T21:03:00.196190Z`; finished: `2026-12-23T21:05:46.147409Z`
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
| snli | 10/10 | 0.4000 | 0.7000 | 0.7000 | 0.7372 | 1.2067 | 0.1102 | 0.4018 |
| mnli_m | 10/10 | 0.7000 | 0.8000 | 0.8000 | 0.4824 | 1.4234 | 0.1229 | 0.2549 |
| alphanli | 10/10 | 0.8000 | 0.8000 | 0.8000 | 0.3929 | 1.1870 | 0.1163 | 0.2109 |
| overall | 30/30 | 0.6333 | 0.7667 | 0.7667 | 0.5375 | 1.2724 | 0.1165 | 0.1874 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.5350 | 0.7200 | 0.6749 | 1.2226 | 0.0883 | 0.3090 |
| mnli_m | 10/10 | 0.6800 | 0.7800 | 0.4707 | 1.3274 | 0.1421 | 0.2154 |
| alphanli | 10/10 | 0.7700 | 0.7700 | 0.3910 | 1.1770 | 0.1338 | 0.1304 |
| overall | 30/30 | 0.6617 | 0.7567 | 0.5122 | 1.2424 | 0.1214 | 0.1753 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.5000 | 0.8000 | 0.6540 | 1.1704 | 0.0769 | 0.3328 |
| mnli_m | 10 | 0 | 0.7000 | 0.8000 | 0.4584 | 1.2805 | 0.1337 | 0.2181 |
| alphanli | 10 | 0 | 0.8000 | 0.8000 | 0.3565 | 1.1053 | 0.1216 | 0.2779 |
| overall | 30 | 0 | 0.6667 | 0.8000 | 0.4896 | 1.1854 | 0.1107 | 0.1573 |

## repeat_noise

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 3 | 0.3000 | 0.1084 | 0.0267 | 0.4027 |
| mnli_m | 10 | 1 | 0.1000 | 0.0358 | 0.0179 | 0.3924 |
| alphanli | 10 | 4 | 0.4000 | 0.0895 | 0.0338 | 0.6411 |
| overall | 30 | 8 | 0.2667 | 0.0779 | 0.0261 | 0.6411 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 47 | 0.2350 |
| snli | B | 124 | 0.6200 |
| snli | C | 29 | 0.1450 |
| mnli_m | A | 102 | 0.5100 |
| mnli_m | B | 56 | 0.2800 |
| mnli_m | C | 42 | 0.2100 |
| alphanli | A | 126 | 0.6300 |
| alphanli | B | 74 | 0.3700 |
| overall | A | 275 | 0.4583 |
| overall | B | 254 | 0.4233 |
| overall | C | 71 | 0.1183 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 20 | 1.0000 |
| snli | B | 80 | 0.7202 |
| snli | C | 100 | 0.2996 |
| mnli_m | A | 80 | 0.6506 |
| mnli_m | B | 60 | 0.5701 |
| mnli_m | C | 60 | 0.6197 |
| alphanli | A | 80 | 0.9292 |
| alphanli | B | 120 | 0.5738 |
| overall | A | 180 | 0.8132 |
| overall | B | 260 | 0.6180 |
| overall | C | 160 | 0.4196 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 309.327 | 316.416 | 321.871 | 25460 | 200 | 25660 | 164.459 |
| mnli_m | 200 | 308.868 | 318.976 | 320.530 | 27600 | 200 | 27800 | 164.445 |
| alphanli | 200 | 280.115 | 296.909 | 299.289 | 20160 | 200 | 20360 | 163.846 |
| overall | 600 | 300.024 | 317.447 | 320.004 | 73220 | 600 | 73820 | 165.945 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 1 | 0.4602 | 0.0000 |
| snli | [0.5, 0.6] | 0 | n/a | n/a |
| snli | [0.6, 0.7] | 1 | 0.6278 | 0.0000 |
| snli | [0.7, 0.8] | 2 | 0.7454 | 0.0000 |
| snli | [0.8, 0.9] | 4 | 0.8588 | 0.5000 |
| snli | [0.9, 1.0] | 2 | 0.9976 | 1.0000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 4 | 0.6693 | 0.5000 |
| mnli_m | [0.7, 0.8] | 2 | 0.7359 | 1.0000 |
| mnli_m | [0.8, 0.9] | 3 | 0.8853 | 1.0000 |
| mnli_m | [0.9, 1.0] | 1 | 0.9992 | 0.0000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 1 | 0.6448 | 1.0000 |
| alphanli | [0.7, 0.8] | 1 | 0.7049 | 1.0000 |
| alphanli | [0.8, 0.9] | 3 | 0.8464 | 0.6667 |
| alphanli | [0.9, 1.0] | 5 | 0.9838 | 0.8000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 1 | 0.4602 | 0.0000 |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 6 | 0.6583 | 0.5000 |
| overall | [0.7, 0.8] | 5 | 0.7335 | 0.6000 |
| overall | [0.8, 0.9] | 10 | 0.8630 | 0.7000 |
| overall | [0.9, 1.0] | 8 | 0.9892 | 0.7500 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `a78ea2b4-32ac-4319-8253-bfbf3aaa8e30-1` | True | hyp1=3, hyp2=17 | 0.0869 | 0.6411 | 2 vs 15: 0.6411 |
| alphanli | `c476d3dc-8152-432c-89c8-e1a33ad9b426-1` | True | hyp1=4, hyp2=16 | 0.1407 | 0.5628 | 11 vs 13: 0.5628 |
| snli | `779266595.jpg#4r1n` | True | entailment=0, neutral=19, contradiction=1 | 0.0706 | 0.4027 | 0 vs 1: 0.4027 |
| mnli_m | `18874n` | True | entailment=2, neutral=16, contradiction=2 | 0.1099 | 0.3924 | 3 vs 19: 0.3924 |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | True | hyp1=18, hyp2=2 | 0.0533 | 0.3076 | 4 vs 14: 0.3076 |
| snli | `8081167161.jpg#0r1c` | True | entailment=0, neutral=12, contradiction=8 | 0.0435 | 0.2669 | 11 vs 16: 0.2669 |
| snli | `2746943665.jpg#1r1c` | True | entailment=7, neutral=13, contradiction=0 | 0.0593 | 0.2378 | 3 vs 15: 0.2378 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | True | hyp1=1, hyp2=19 | 0.0182 | 0.1741 | 10 vs 11: 0.1741 |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | False | hyp1=20, hyp2=0 | 0.0267 | 0.1199 | 11 vs 13: 0.1199 |
| snli | `157557961.jpg#3r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0313 | 0.1084 | 8 vs 19: 0.1084 |
| snli | `2705659087.jpg#2r1c` | False | entailment=0, neutral=0, contradiction=20 | 0.0112 | 0.1056 | 6 vs 7: 0.1056 |
| mnli_m | `59234e` | False | entailment=0, neutral=20, contradiction=0 | 0.0196 | 0.0874 | 6 vs 17: 0.0874 |
| mnli_m | `140782n` | False | entailment=20, neutral=0, contradiction=0 | 0.0121 | 0.0831 | 0 vs 8: 0.0831 |
| mnli_m | `15771c` | False | entailment=0, neutral=0, contradiction=20 | 0.0096 | 0.0774 | 2 vs 5: 0.0774 |
| snli | `6272230270.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0133 | 0.0717 | 10 vs 16: 0.0717 |
| snli | `3423379643.jpg#0r1n` | False | entailment=0, neutral=20, contradiction=0 | 0.0120 | 0.0656 | 7 vs 12: 0.0656 |
| snli | `3634032601.jpg#2r1c` | False | entailment=0, neutral=20, contradiction=0 | 0.0128 | 0.0617 | 12 vs 15: 0.0617 |
| snli | `3181701312.jpg#2r1n` | False | entailment=20, neutral=0, contradiction=0 | 0.0130 | 0.0518 | 8 vs 9: 0.0518 |
| mnli_m | `54904e` | False | entailment=0, neutral=20, contradiction=0 | 0.0090 | 0.0448 | 6 vs 12: 0.0448 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=20, hyp2=0 | 0.0052 | 0.0447 | 16 vs 17: 0.0447 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | hyp1 | hyp2 | 0.9999 | 0.9997 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9992 | 0.9988 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8613 | 0.7919 | False |
| alphanli | `0e1cae86-3c60-4150-b34a-f306fa9fa1e32` | hyp1 | hyp2 | 0.8382 | 0.6764 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.8298 | 0.7447 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.7783 | 0.6674 | False |
| snli | `8081167161.jpg#0r1c` | neutral | contradiction | 0.7125 | 0.5688 | False |
| mnli_m | `59234e` | neutral | entailment | 0.6908 | 0.5362 | False |
| mnli_m | `40867c` | entailment | neutral | 0.6494 | 0.4741 | False |
| snli | `779266595.jpg#4r1n` | contradiction | neutral | 0.6278 | 0.4417 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.4602 | 0.1902 | False |
