# ChaosNLI System One benchmark report: h2o-lightning-4b-repeat

- Suite: `repeat`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `9831b36ac938f73dc102eccca0f96d1ed96310f4` (dirty=False)
- Started: `2026-12-24T01:23:15.532883Z`; finished: `2026-12-24T01:24:04.314748Z`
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
| snli | 10/10 | 0.5000 | 0.8000 | 0.8000 | 0.5563 | 0.7967 | 0.0843 | 0.3879 |
| mnli_m | 10/10 | 0.9000 | 0.8000 | 0.8000 | 0.2477 | 0.5210 | 0.0729 | 0.2174 |
| alphanli | 10/10 | 0.9000 | 0.9000 | 0.9000 | 0.2323 | 0.3841 | 0.0426 | 0.1685 |
| overall | 30/30 | 0.7667 | 0.8333 | 0.8333 | 0.3454 | 0.5673 | 0.0666 | 0.1124 |

## all_repeats results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10/10 | 0.5000 | 0.8000 | 0.5563 | 0.7967 | 0.0843 | 0.3879 |
| mnli_m | 10/10 | 0.9000 | 0.8000 | 0.2477 | 0.5210 | 0.0729 | 0.2174 |
| alphanli | 10/10 | 0.9000 | 0.9000 | 0.2323 | 0.3841 | 0.0426 | 0.1685 |
| overall | 30/30 | 0.7667 | 0.8333 | 0.3454 | 0.5673 | 0.0666 | 0.1124 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0 | 0.5000 | 0.8000 | 0.5563 | 0.7967 | 0.0843 | 0.3879 |
| mnli_m | 10 | 0 | 0.9000 | 0.8000 | 0.2477 | 0.5210 | 0.0729 | 0.2174 |
| alphanli | 10 | 0 | 0.9000 | 0.9000 | 0.2323 | 0.3841 | 0.0426 | 0.1685 |
| overall | 30 | 0 | 0.7667 | 0.8333 | 0.3454 | 0.5673 | 0.0666 | 0.1124 |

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
| snli | B | 80 | 0.7386 |
| snli | C | 100 | 0.4187 |
| mnli_m | A | 80 | 0.8836 |
| mnli_m | B | 60 | 0.8338 |
| mnli_m | C | 60 | 0.4815 |
| alphanli | A | 80 | 0.6319 |
| alphanli | B | 120 | 0.8577 |
| overall | A | 180 | 0.7785 |
| overall | B | 260 | 0.8155 |
| overall | C | 160 | 0.4422 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 200 | 83.084 | 84.703 | 85.227 | 29060 | 0 | 29060 | 48.305 |
| mnli_m | 200 | 83.449 | 94.493 | 95.224 | 31200 | 0 | 31200 | 48.297 |
| alphanli | 200 | 75.619 | 78.563 | 79.677 | 23960 | 0 | 23960 | 48.186 |
| overall | 600 | 82.548 | 88.134 | 94.704 | 84220 | 0 | 84220 | 48.776 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 2 | 0.5258 | 0.0000 |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 0 | n/a | n/a |
| snli | [0.8, 0.9] | 3 | 0.8395 | 0.0000 |
| snli | [0.9, 1.0] | 5 | 0.9382 | 1.0000 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 1 | 0.5659 | 1.0000 |
| mnli_m | [0.6, 0.7] | 0 | n/a | n/a |
| mnli_m | [0.7, 0.8] | 1 | 0.7156 | 1.0000 |
| mnli_m | [0.8, 0.9] | 5 | 0.8650 | 1.0000 |
| mnli_m | [0.9, 1.0] | 3 | 0.9269 | 0.6667 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 1 | 0.5794 | 1.0000 |
| alphanli | [0.6, 0.7] | 1 | 0.6417 | 1.0000 |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 3 | 0.8541 | 0.6667 |
| alphanli | [0.9, 1.0] | 5 | 0.9312 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 4 | 0.5492 | 0.5000 |
| overall | [0.6, 0.7] | 1 | 0.6417 | 1.0000 |
| overall | [0.7, 0.8] | 1 | 0.7156 | 1.0000 |
| overall | [0.8, 0.9] | 11 | 0.8551 | 0.6364 |
| overall | [0.9, 1.0] | 13 | 0.9329 | 0.9231 |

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
| mnli_m | `116111e` | entailment | contradiction | 0.9397 | 0.9095 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.8829 | 0.7659 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8612 | 0.7919 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.8406 | 0.7609 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.8168 | 0.7251 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.5516 | 0.3273 | False |
| snli | `2705659087.jpg#2r1c` | neutral | contradiction | 0.5001 | 0.2502 | False |
