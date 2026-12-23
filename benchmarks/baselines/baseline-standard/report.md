# ChaosNLI System One benchmark report: baseline-standard

- Suite: `standard`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Git SHA: `45c46f792592e9b3692967ef88458b2a621e2022` (dirty=True)
- Started: `2026-12-23T18:31:55.358594Z`; finished: `2026-12-23T18:38:59.853794Z`
- Planned jobs: `1400`

## Coverage and failures

| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 600 | 600 | 0 | 0 | 0.0000 | 100 | 0 | 1 |
| mnli_m | 100 | 600 | 600 | 0 | 0 | 0.0000 | 100 | 0 | 0 |
| alphanli | 100 | 200 | 200 | 0 | 0 | 0.0000 | 100 | 0 | 0 |
| overall | 300 | 1400 | 1400 | 0 | 0 | 0.0000 | 300 | 0 | 1 |

## Canonical order results

| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5600 | 0.7500 | 0.7576 | 0.7964 | 2.2298 | 0.1491 | 0.3895 |
| mnli_m | 100/100 | 0.6700 | 0.6400 | 0.6400 | 0.5436 | 1.2901 | 0.1802 | 0.2101 |
| alphanli | 100/100 | 0.7400 | 0.7600 | 0.7600 | 0.3816 | 0.7429 | 0.1113 | 0.1812 |
| overall | 300/300 | 0.6567 | 0.7167 | 0.7191 | 0.5739 | 1.4209 | 0.1468 | 0.2455 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5883 | 0.7683 | 0.7419 | 2.2929 | 0.1489 | 0.3364 |
| mnli_m | 100/100 | 0.6417 | 0.6733 | 0.6064 | 1.6265 | 0.1748 | 0.2557 |
| alphanli | 100/100 | 0.7700 | 0.7700 | 0.3670 | 0.6749 | 0.1201 | 0.1403 |
| overall | 300/300 | 0.6667 | 0.7372 | 0.5718 | 1.5315 | 0.1479 | 0.2430 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.5800 | 0.7900 | 0.6643 | 1.5816 | 0.0970 | 0.2923 |
| mnli_m | 100 | 0 | 0.6700 | 0.7000 | 0.5138 | 0.9547 | 0.1098 | 0.1760 |
| alphanli | 100 | 0 | 0.8100 | 0.8300 | 0.2658 | 0.4355 | 0.0729 | 0.0607 |
| overall | 300 | 0 | 0.6867 | 0.7733 | 0.4813 | 0.9906 | 0.0932 | 0.1503 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 36 | 0.3600 | 0.1600 | 0.1042 | 0.9462 |
| mnli_m | 100 | 45 | 0.4500 | 0.2113 | 0.1259 | 0.9810 |
| alphanli | 100 | 32 | 0.3200 | 0.3200 | 0.2011 | 0.8676 |
| overall | 300 | 113 | 0.3767 | 0.2304 | 0.1437 | 0.9810 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 160 | 0.2667 |
| snli | B | 212 | 0.3533 |
| snli | C | 228 | 0.3800 |
| mnli_m | A | 154 | 0.2567 |
| mnli_m | B | 209 | 0.3483 |
| mnli_m | C | 237 | 0.3950 |
| alphanli | A | 78 | 0.3900 |
| alphanli | B | 122 | 0.6100 |
| overall | A | 392 | 0.3044 |
| overall | B | 543 | 0.4372 |
| overall | C | 465 | 0.2583 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.4744 |
| snli | B | 200 | 0.6041 |
| snli | C | 200 | 0.6434 |
| mnli_m | A | 200 | 0.5236 |
| mnli_m | B | 200 | 0.6282 |
| mnli_m | C | 200 | 0.7093 |
| alphanli | A | 100 | 0.6348 |
| alphanli | B | 100 | 0.8707 |
| overall | A | 500 | 0.5572 |
| overall | B | 500 | 0.7252 |
| overall | C | 400 | 0.6763 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.1067 | 0.0650 | 0.7048 |
| mnli_m | 10 | 0.6000 | 0.2667 | 0.1301 | 0.9499 |
| alphanli | 10 | 0.2000 | 0.2000 | 0.0758 | 0.3734 |
| overall | 30 | 0.3333 | 0.1911 | 0.0903 | 0.9499 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 312.088 | 320.794 | 323.151 | 84216 | 600 | 84816 | 422.281 |
| mnli_m | 600 | 295.169 | 321.673 | 325.074 | 90048 | 600 | 90648 | 421.731 |
| alphanli | 200 | 310.997 | 331.407 | 336.991 | 23656 | 200 | 23856 | 423.229 |
| overall | 1400 | 309.934 | 321.673 | 332.884 | 197920 | 1400 | 199320 | 424.484 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 5 | 0.5635 | 0.8000 |
| snli | [0.6, 0.7] | 7 | 0.6307 | 0.2857 |
| snli | [0.7, 0.8] | 7 | 0.7509 | 0.8571 |
| snli | [0.8, 0.9] | 7 | 0.8398 | 0.4286 |
| snli | [0.9, 1.0] | 74 | 0.9829 | 0.5541 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 1 | 0.4920 | 1.0000 |
| mnli_m | [0.5, 0.6] | 5 | 0.5417 | 0.6000 |
| mnli_m | [0.6, 0.7] | 12 | 0.6540 | 0.5000 |
| mnli_m | [0.7, 0.8] | 13 | 0.7565 | 0.5385 |
| mnli_m | [0.8, 0.9] | 15 | 0.8572 | 0.8000 |
| mnli_m | [0.9, 1.0] | 54 | 0.9754 | 0.7037 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 6 | 0.5416 | 0.1667 |
| alphanli | [0.6, 0.7] | 5 | 0.6382 | 0.4000 |
| alphanli | [0.7, 0.8] | 4 | 0.7531 | 0.5000 |
| alphanli | [0.8, 0.9] | 8 | 0.8535 | 0.7500 |
| alphanli | [0.9, 1.0] | 77 | 0.9849 | 0.8182 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 1 | 0.4920 | 1.0000 |
| overall | [0.5, 0.6] | 16 | 0.5485 | 0.5000 |
| overall | [0.6, 0.7] | 24 | 0.6439 | 0.4167 |
| overall | [0.7, 0.8] | 24 | 0.7543 | 0.6250 |
| overall | [0.8, 0.9] | 30 | 0.8521 | 0.7000 |
| overall | [0.9, 1.0] | 205 | 0.9817 | 0.6927 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `85428e` | True | entailment=4, neutral=1, contradiction=1 | 0.4117 | 0.9810 | 0 vs 5: 0.9810 |
| mnli_m | `74768e` | True | entailment=4, neutral=1, contradiction=1 | 0.5286 | 0.9770 | 0 vs 1: 0.9770 |
| mnli_m | `54904e` | True | entailment=3, neutral=3, contradiction=0 | 0.4016 | 0.9499 | 1 vs 3: 0.9499 |
| snli | `93922153.jpg#2r1e` | True | entailment=5, neutral=1, contradiction=0 | 0.3184 | 0.9462 | 0 vs 2: 0.9462 |
| snli | `263984805.jpg#1r1e` | True | entailment=5, neutral=1, contradiction=0 | 0.3254 | 0.9380 | 0 vs 2: 0.9380 |
| snli | `3464708890.jpg#1r1n` | True | entailment=3, neutral=3, contradiction=0 | 0.4570 | 0.9359 | 1 vs 5: 0.9359 |
| snli | `5456862756.jpg#0r1n` | True | entailment=1, neutral=5, contradiction=0 | 0.2952 | 0.9019 | 1 vs 2: 0.9019 |
| mnli_m | `40710c` | True | entailment=0, neutral=1, contradiction=5 | 0.2856 | 0.8986 | 1 vs 3: 0.8986 |
| snli | `4655558667.jpg#4r1e` | True | entailment=5, neutral=1, contradiction=0 | 0.2874 | 0.8916 | 1 vs 3: 0.8916 |
| mnli_m | `114074e` | True | entailment=3, neutral=3, contradiction=0 | 0.4122 | 0.8855 | 1 vs 3: 0.8855 |
| mnli_m | `69806c` | True | entailment=0, neutral=1, contradiction=5 | 0.3217 | 0.8855 | 0 vs 1: 0.8855 |
| snli | `2555521861.jpg#4r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.3850 | 0.8849 | 1 vs 3: 0.8849 |
| snli | `221597303.jpg#0r1c` | True | entailment=0, neutral=2, contradiction=4 | 0.3319 | 0.8812 | 3 vs 5: 0.8812 |
| snli | `5971287030.jpg#0r1e` | True | entailment=0, neutral=3, contradiction=3 | 0.3782 | 0.8756 | 2 vs 4: 0.8756 |
| mnli_m | `98944e` | True | entailment=3, neutral=3, contradiction=0 | 0.4160 | 0.8751 | 1 vs 3: 0.8751 |
| mnli_m | `61429c` | True | entailment=0, neutral=3, contradiction=3 | 0.3937 | 0.8737 | 1 vs 2: 0.8737 |
| alphanli | `6568517f-b2f8-4a58-a87f-8b74fb8e2b8c-1` | True | hyp1=1, hyp2=1 | 0.8676 | 0.8676 | 0 vs 1: 0.8676 |
| snli | `4811454472.jpg#0r1e` | True | entailment=2, neutral=4, contradiction=0 | 0.3290 | 0.8517 | 0 vs 2: 0.8517 |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | True | hyp1=1, hyp2=1 | 0.8420 | 0.8420 | 0 vs 1: 0.8420 |
| snli | `6907789234.jpg#3r1e` | True | entailment=4, neutral=2, contradiction=0 | 0.3760 | 0.8302 | 2 vs 4: 0.8302 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `72315c` | contradiction | entailment | 0.9999 | 0.9999 | False |
| snli | `4527739022.jpg#0r1c` | neutral | contradiction | 0.9999 | 0.9999 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.9999 | 0.9998 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9998 | 0.9997 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.9998 | 0.9995 | False |
| snli | `8221794333.jpg#0r1n` | neutral | entailment | 0.9996 | 0.9994 | False |
| snli | `4938457809.jpg#0r1c` | neutral | contradiction | 0.9994 | 0.9991 | False |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | hyp2 | hyp1 | 0.9989 | 0.9979 | False |
| snli | `3930850693.jpg#0r1n` | neutral | entailment | 0.9989 | 0.9983 | False |
| snli | `4265806100.jpg#0r1n` | neutral | contradiction | 0.9988 | 0.9982 | False |
| mnli_m | `2942n` | neutral | contradiction | 0.9984 | 0.9976 | False |
| snli | `3846674484.jpg#3r1n` | neutral | contradiction | 0.9984 | 0.9976 | False |
| mnli_m | `13221c` | neutral | contradiction | 0.9971 | 0.9957 | False |
| snli | `62964059.jpg#2r1n` | neutral | contradiction | 0.9971 | 0.9956 | False |
| alphanli | `cd72cab5-f642-4e5e-914f-74ebdd2bc4ab-1` | hyp1 | hyp2 | 0.9969 | 0.9938 | False |
| snli | `4877883053.jpg#0r1c` | neutral | contradiction | 0.9968 | 0.9952 | False |
| snli | `3037283097.jpg#1r1c` | neutral | contradiction | 0.9966 | 0.9949 | False |
| mnli_m | `85428e` | neutral | entailment | 0.9959 | 0.9938 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9956 | 0.9934 | False |
| snli | `74706255.jpg#0r1c` | neutral | contradiction | 0.9953 | 0.9929 | False |
