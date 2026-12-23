# ChaosNLI System One benchmark report: baseline-full

- Suite: `full`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `r2d2-v1`
- Git SHA: `45c46f792592e9b3692967ef88458b2a621e2022` (dirty=True)
- Started: `2026-12-23T18:42:38.867712Z`; finished: `2026-12-23T20:32:13.785842Z`
- Planned jobs: `21742`

## Coverage and failures

| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 1514 | 9084 | 9084 | 0 | 0 | 0.0000 | 1514 | 0 | 14 |
| mnli_m | 1599 | 9594 | 9594 | 0 | 0 | 0.0000 | 1599 | 0 | 14 |
| alphanli | 1532 | 3064 | 3064 | 0 | 0 | 0.0000 | 1532 | 0 | 8 |
| overall | 4645 | 21742 | 21742 | 0 | 0 | 0.0000 | 4645 | 0 | 36 |

## Canonical order results

| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 1514/1514 | 0.6777 | 0.7840 | 0.7887 | 0.5515 | 1.4886 | 0.1318 | 0.2440 |
| mnli_m | 1599/1599 | 0.6216 | 0.6110 | 0.6139 | 0.5969 | 1.2997 | 0.1793 | 0.2429 |
| alphanli | 1532/1532 | 0.7918 | 0.8146 | 0.8169 | 0.3494 | 0.8010 | 0.1094 | 0.1467 |
| overall | 4645/4645 | 0.6960 | 0.7346 | 0.7379 | 0.5005 | 1.1968 | 0.1408 | 0.2097 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 1514/1514 | 0.6749 | 0.7879 | 0.5636 | 1.6194 | 0.1394 | 0.2526 |
| mnli_m | 1599/1599 | 0.6157 | 0.6623 | 0.6249 | 1.4861 | 0.1784 | 0.2631 |
| alphanli | 1532/1532 | 0.7852 | 0.8055 | 0.3526 | 0.7870 | 0.1120 | 0.1452 |
| overall | 4645/4645 | 0.6909 | 0.7504 | 0.5151 | 1.2990 | 0.1438 | 0.2204 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 1514 | 0 | 0.6929 | 0.8210 | 0.4851 | 1.0677 | 0.0886 | 0.1769 |
| mnli_m | 1599 | 0 | 0.6398 | 0.6911 | 0.5346 | 0.9763 | 0.1156 | 0.1735 |
| alphanli | 1532 | 0 | 0.8218 | 0.8538 | 0.2657 | 0.4650 | 0.0687 | 0.0600 |
| overall | 4645 | 0 | 0.7171 | 0.7871 | 0.4298 | 0.8375 | 0.0913 | 0.1294 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 1514 | 532 | 0.3514 | 0.1651 | 0.1043 | 0.9820 |
| mnli_m | 1599 | 741 | 0.4634 | 0.2199 | 0.1239 | 0.9879 |
| alphanli | 1532 | 404 | 0.2637 | 0.2637 | 0.1753 | 0.9986 |
| overall | 4645 | 1677 | 0.3610 | 0.2165 | 0.1345 | 0.9986 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 2412 | 0.2655 |
| snli | B | 3165 | 0.3484 |
| snli | C | 3507 | 0.3861 |
| mnli_m | A | 2531 | 0.2638 |
| mnli_m | B | 3252 | 0.3390 |
| mnli_m | C | 3811 | 0.3972 |
| alphanli | A | 1200 | 0.3916 |
| alphanli | B | 1864 | 0.6084 |
| overall | A | 6143 | 0.3065 |
| overall | B | 8281 | 0.4309 |
| overall | C | 7318 | 0.2626 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 3028 | 0.5686 |
| snli | B | 3028 | 0.6804 |
| snli | C | 3028 | 0.7470 |
| mnli_m | A | 3198 | 0.5055 |
| mnli_m | B | 3198 | 0.6022 |
| mnli_m | C | 3198 | 0.6950 |
| alphanli | A | 1532 | 0.6701 |
| alphanli | B | 1532 | 0.8759 |
| overall | A | 7758 | 0.5931 |
| overall | B | 7758 | 0.7403 |
| overall | C | 6226 | 0.7203 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.1133 | 0.0571 | 0.8642 |
| mnli_m | 10 | 0.4000 | 0.2067 | 0.1251 | 0.7892 |
| alphanli | 10 | 0.3000 | 0.3000 | 0.1445 | 0.6647 |
| overall | 30 | 0.3000 | 0.2067 | 0.1089 | 0.8642 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 9084 | 312.062 | 320.920 | 324.773 | 1270284 | 9084 | 1279368 | 6573.726 |
| mnli_m | 9594 | 297.506 | 320.936 | 334.027 | 1454682 | 9594 | 1464276 | 6572.161 |
| alphanli | 3064 | 307.167 | 322.641 | 335.462 | 360446 | 3064 | 363510 | 6570.455 |
| overall | 21742 | 308.639 | 321.004 | 331.173 | 3085412 | 21742 | 3107154 | 6574.657 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 2 | 0.4939 | 0.5000 |
| snli | [0.5, 0.6] | 73 | 0.5505 | 0.4932 |
| snli | [0.6, 0.7] | 77 | 0.6551 | 0.5065 |
| snli | [0.7, 0.8] | 82 | 0.7519 | 0.5244 |
| snli | [0.8, 0.9] | 140 | 0.8568 | 0.6000 |
| snli | [0.9, 1.0] | 1140 | 0.9844 | 0.7219 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 2 | 0.3759 | 1.0000 |
| mnli_m | [0.4, 0.5] | 12 | 0.4673 | 0.5833 |
| mnli_m | [0.5, 0.6] | 146 | 0.5505 | 0.5616 |
| mnli_m | [0.6, 0.7] | 147 | 0.6497 | 0.4422 |
| mnli_m | [0.7, 0.8] | 183 | 0.7551 | 0.4754 |
| mnli_m | [0.8, 0.9] | 218 | 0.8575 | 0.5046 |
| mnli_m | [0.9, 1.0] | 891 | 0.9726 | 0.7194 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 63 | 0.5453 | 0.5873 |
| alphanli | [0.6, 0.7] | 64 | 0.6550 | 0.6094 |
| alphanli | [0.7, 0.8] | 76 | 0.7456 | 0.5395 |
| alphanli | [0.8, 0.9] | 103 | 0.8579 | 0.6117 |
| alphanli | [0.9, 1.0] | 1226 | 0.9879 | 0.8426 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 2 | 0.3759 | 1.0000 |
| overall | [0.4, 0.5] | 14 | 0.4711 | 0.5714 |
| overall | [0.5, 0.6] | 282 | 0.5493 | 0.5496 |
| overall | [0.6, 0.7] | 288 | 0.6523 | 0.4965 |
| overall | [0.7, 0.8] | 341 | 0.7522 | 0.5015 |
| overall | [0.8, 0.9] | 461 | 0.8574 | 0.5575 |
| overall | [0.9, 1.0] | 3257 | 0.9825 | 0.7667 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `585549bd-0342-418b-97f1-fd57361bc659-1` | True | hyp1=1, hyp2=1 | 0.9986 | 0.9986 | 0 vs 1: 0.9986 |
| alphanli | `2fe8d541-7b64-43a0-8d9a-864a0a801515-1` | True | hyp1=1, hyp2=1 | 0.9924 | 0.9924 | 0 vs 1: 0.9924 |
| alphanli | `07b1255c-effd-4a3e-8ae1-4e2c8204286b-1` | True | hyp1=1, hyp2=1 | 0.9923 | 0.9923 | 0 vs 1: 0.9923 |
| mnli_m | `38925n` | True | entailment=3, neutral=3, contradiction=0 | 0.4251 | 0.9879 | 1 vs 3: 0.9879 |
| alphanli | `b92b62b7-17d0-4d73-8af2-4fb1f2d6bb37-1` | True | hyp1=1, hyp2=1 | 0.9849 | 0.9849 | 0 vs 1: 0.9849 |
| alphanli | `c9ebf768-cca5-4a89-ba9a-f7dee7802677-1` | True | hyp1=1, hyp2=1 | 0.9825 | 0.9825 | 0 vs 1: 0.9825 |
| snli | `4696903210.jpg#1r1n` | True | entailment=4, neutral=2, contradiction=0 | 0.4336 | 0.9820 | 0 vs 5: 0.9820 |
| alphanli | `1edc97a0-d372-41dc-964a-0cc64c8cf2c6-1` | True | hyp1=1, hyp2=1 | 0.9806 | 0.9806 | 0 vs 1: 0.9806 |
| mnli_m | `74768e` | True | entailment=5, neutral=0, contradiction=1 | 0.3579 | 0.9795 | 1 vs 4: 0.9795 |
| snli | `114368470.jpg#1r1e` | True | entailment=5, neutral=1, contradiction=0 | 0.3648 | 0.9794 | 0 vs 2: 0.9794 |
| alphanli | `7749a2b0-0813-4328-92e5-15282316d934-1` | True | hyp1=1, hyp2=1 | 0.9787 | 0.9787 | 0 vs 1: 0.9787 |
| snli | `461044512.jpg#0r1e` | True | entailment=4, neutral=2, contradiction=0 | 0.3812 | 0.9784 | 1 vs 3: 0.9784 |
| alphanli | `066eff23-d80a-4fc3-adf2-794948d7926a-1` | True | hyp1=1, hyp2=1 | 0.9772 | 0.9772 | 0 vs 1: 0.9772 |
| alphanli | `ca970cef-0fe2-47fc-97e4-eae42ab18ae9-1` | True | hyp1=1, hyp2=1 | 0.9754 | 0.9754 | 0 vs 1: 0.9754 |
| alphanli | `83f00836-f35a-40e8-81ae-0766f820777b-1` | True | hyp1=1, hyp2=1 | 0.9729 | 0.9729 | 0 vs 1: 0.9729 |
| alphanli | `41e0f865-cae9-4822-a547-8f818784b99a-1` | True | hyp1=1, hyp2=1 | 0.9725 | 0.9725 | 0 vs 1: 0.9725 |
| snli | `3552552910.jpg#0r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.4966 | 0.9724 | 2 vs 4: 0.9724 |
| alphanli | `9ee8a5df-5999-4c9c-8f21-bb5cf81f77c6-1` | True | hyp1=1, hyp2=1 | 0.9717 | 0.9717 | 0 vs 1: 0.9717 |
| alphanli | `1dcd5a36-a81c-457a-ac6b-a6ea1cbcf9ea-1` | True | hyp1=1, hyp2=1 | 0.9707 | 0.9707 | 0 vs 1: 0.9707 |
| snli | `2555521861.jpg#4r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.3927 | 0.9702 | 1 vs 3: 0.9702 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `db7d3e9a-4806-4407-b847-d310c0ea9aa2-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `ce7e1b22-d8bb-4b48-9858-00df021eccd7-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `5834dafd-da63-4114-9fcb-e16bc35f34f7-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `c113ab68-3a0f-43f4-9b9d-194e65bcc5b4-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `c531943e-76ff-43c2-a686-d58eda200492-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `1d6c0688-ff2b-45d7-be2e-5e301681a34b-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `964f6622-69b2-4c98-9062-b109a79a7d7f-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| snli | `4760325851.jpg#4r1n` | neutral | contradiction | 1.0000 | 1.0000 | False |
| alphanli | `03fbea80-3f34-4c6b-b789-f591aa2c131c-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `5b94e226-e400-4ac5-ad24-46dd12e10deb-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| snli | `2532262109.jpg#1r1e` | neutral | entailment | 1.0000 | 1.0000 | False |
| alphanli | `4dc40bfe-a71b-4fe6-a432-6db883a4eafb-1` | hyp2 | hyp1 | 1.0000 | 0.9999 | False |
| snli | `2527628435.jpg#0r1n` | neutral | contradiction | 1.0000 | 1.0000 | False |
| alphanli | `312a7171-4fd3-45ec-921e-115494c60bc9-1` | hyp1 | hyp2 | 1.0000 | 0.9999 | False |
| snli | `4337180031.jpg#0r1n` | neutral | contradiction | 1.0000 | 0.9999 | False |
| snli | `3948003394.jpg#1r1n` | neutral | contradiction | 1.0000 | 0.9999 | False |
| snli | `5090324042.jpg#4r1c` | contradiction | neutral | 1.0000 | 0.9999 | False |
| snli | `3255539705.jpg#2r1n` | neutral | entailment | 1.0000 | 0.9999 | False |
| alphanli | `1aed1234-12f4-455d-a63a-481592e314fa-1` | hyp2 | hyp1 | 1.0000 | 0.9999 | False |
| snli | `3132760860.jpg#0r1n` | neutral | entailment | 1.0000 | 0.9999 | False |
