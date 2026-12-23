# ChaosNLI System One benchmark report: issue2-r2d2-v1-standard

- Suite: `standard`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `r2d2-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:35:41.942583Z`; finished: `2026-12-23T20:42:46.874366Z`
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
| snli | 100/100 | 0.6000 | 0.7700 | 0.7778 | 0.7431 | 2.1465 | 0.1427 | 0.3369 |
| mnli_m | 100/100 | 0.6400 | 0.6300 | 0.6300 | 0.5642 | 1.2032 | 0.1648 | 0.2171 |
| alphanli | 100/100 | 0.7200 | 0.7800 | 0.7800 | 0.4405 | 0.8409 | 0.1251 | 0.2141 |
| overall | 300/300 | 0.6533 | 0.7267 | 0.7291 | 0.5826 | 1.3969 | 0.1442 | 0.2454 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5800 | 0.7767 | 0.7343 | 2.1410 | 0.1405 | 0.3339 |
| mnli_m | 100/100 | 0.6400 | 0.6733 | 0.5891 | 1.4938 | 0.1614 | 0.2387 |
| alphanli | 100/100 | 0.7350 | 0.7550 | 0.4010 | 0.7221 | 0.1260 | 0.1780 |
| overall | 300/300 | 0.6517 | 0.7350 | 0.5748 | 1.4523 | 0.1426 | 0.2502 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.5900 | 0.7700 | 0.6587 | 1.4412 | 0.0890 | 0.3005 |
| mnli_m | 100 | 0 | 0.7100 | 0.7400 | 0.5106 | 0.9565 | 0.1053 | 0.2174 |
| alphanli | 100 | 0 | 0.7900 | 0.8100 | 0.2936 | 0.4651 | 0.0763 | 0.0999 |
| overall | 300 | 0 | 0.6967 | 0.7733 | 0.4876 | 0.9543 | 0.0902 | 0.1831 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 34 | 0.3400 | 0.1633 | 0.1033 | 0.9682 |
| mnli_m | 100 | 44 | 0.4400 | 0.1967 | 0.1106 | 0.8933 |
| alphanli | 100 | 31 | 0.3100 | 0.3100 | 0.2105 | 0.9275 |
| overall | 300 | 109 | 0.3633 | 0.2233 | 0.1415 | 0.9682 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 165 | 0.2750 |
| snli | B | 204 | 0.3400 |
| snli | C | 231 | 0.3850 |
| mnli_m | A | 169 | 0.2817 |
| mnli_m | B | 198 | 0.3300 |
| mnli_m | C | 233 | 0.3883 |
| alphanli | A | 81 | 0.4050 |
| alphanli | B | 119 | 0.5950 |
| overall | A | 415 | 0.3206 |
| overall | B | 521 | 0.4217 |
| overall | C | 464 | 0.2578 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.4783 |
| snli | B | 200 | 0.5999 |
| snli | C | 200 | 0.6339 |
| mnli_m | A | 200 | 0.5294 |
| mnli_m | B | 200 | 0.6200 |
| mnli_m | C | 200 | 0.7110 |
| alphanli | A | 100 | 0.6300 |
| alphanli | B | 100 | 0.8477 |
| overall | A | 500 | 0.5579 |
| overall | B | 500 | 0.7118 |
| overall | C | 400 | 0.6724 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.1200 | 0.0754 | 0.8926 |
| mnli_m | 10 | 0.5000 | 0.2333 | 0.1196 | 0.7053 |
| alphanli | 10 | 0.2000 | 0.2000 | 0.0979 | 0.4225 |
| overall | 30 | 0.3000 | 0.1844 | 0.0976 | 0.8926 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 312.733 | 320.880 | 323.793 | 84216 | 600 | 84816 | 422.755 |
| mnli_m | 600 | 296.502 | 321.214 | 324.340 | 90048 | 600 | 90648 | 422.146 |
| alphanli | 200 | 310.342 | 334.956 | 339.065 | 23656 | 200 | 23856 | 423.709 |
| overall | 1400 | 310.024 | 321.677 | 334.063 | 197920 | 1400 | 199320 | 424.919 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 9 | 0.5425 | 0.7778 |
| snli | [0.6, 0.7] | 9 | 0.6524 | 0.5556 |
| snli | [0.7, 0.8] | 3 | 0.7153 | 0.3333 |
| snli | [0.8, 0.9] | 9 | 0.8623 | 0.6667 |
| snli | [0.9, 1.0] | 70 | 0.9828 | 0.5857 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 11 | 0.5465 | 0.4545 |
| mnli_m | [0.6, 0.7] | 10 | 0.6498 | 0.6000 |
| mnli_m | [0.7, 0.8] | 9 | 0.7576 | 0.6667 |
| mnli_m | [0.8, 0.9] | 16 | 0.8515 | 0.5625 |
| mnli_m | [0.9, 1.0] | 54 | 0.9769 | 0.7037 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 3 | 0.5262 | 0.3333 |
| alphanli | [0.6, 0.7] | 5 | 0.6461 | 0.4000 |
| alphanli | [0.7, 0.8] | 4 | 0.7475 | 0.5000 |
| alphanli | [0.8, 0.9] | 7 | 0.8701 | 0.4286 |
| alphanli | [0.9, 1.0] | 81 | 0.9817 | 0.7901 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 23 | 0.5423 | 0.5652 |
| overall | [0.6, 0.7] | 24 | 0.6500 | 0.5417 |
| overall | [0.7, 0.8] | 16 | 0.7471 | 0.5625 |
| overall | [0.8, 0.9] | 32 | 0.8586 | 0.5625 |
| overall | [0.9, 1.0] | 205 | 0.9808 | 0.6976 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `5971287030.jpg#0r1e` | True | entailment=0, neutral=5, contradiction=1 | 0.2652 | 0.9682 | 2 vs 5: 0.9682 |
| snli | `3464708890.jpg#1r1n` | True | entailment=3, neutral=3, contradiction=0 | 0.4496 | 0.9402 | 0 vs 2: 0.9402 |
| snli | `221597303.jpg#0r1c` | True | entailment=0, neutral=1, contradiction=5 | 0.3012 | 0.9365 | 3 vs 5: 0.9365 |
| snli | `5456862756.jpg#0r1n` | True | entailment=1, neutral=5, contradiction=0 | 0.3204 | 0.9313 | 0 vs 2: 0.9313 |
| alphanli | `82a439d1-fbc4-4893-b380-c399afff2b34-1` | True | hyp1=1, hyp2=1 | 0.9275 | 0.9275 | 0 vs 1: 0.9275 |
| snli | `263984805.jpg#1r1e` | True | entailment=3, neutral=3, contradiction=0 | 0.3915 | 0.9000 | 1 vs 2: 0.9000 |
| mnli_m | `98944e` | True | entailment=4, neutral=2, contradiction=0 | 0.3950 | 0.8933 | 4 vs 5: 0.8933 |
| snli | `3181701312.jpg#2r1n` | True | entailment=3, neutral=3, contradiction=0 | 0.3431 | 0.8926 | 0 vs 5: 0.8926 |
| snli | `2555521861.jpg#4r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.3693 | 0.8877 | 1 vs 3: 0.8877 |
| snli | `4655558667.jpg#4r1e` | True | entailment=4, neutral=2, contradiction=0 | 0.3152 | 0.8667 | 1 vs 2: 0.8667 |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | True | hyp1=1, hyp2=1 | 0.8602 | 0.8602 | 0 vs 1: 0.8602 |
| mnli_m | `114074e` | True | entailment=4, neutral=2, contradiction=0 | 0.3189 | 0.8417 | 1 vs 3: 0.8417 |
| snli | `342872408.jpg#0r1n` | True | entailment=5, neutral=0, contradiction=1 | 0.2805 | 0.8346 | 1 vs 2: 0.8346 |
| mnli_m | `69806c` | True | entailment=0, neutral=1, contradiction=5 | 0.3087 | 0.7865 | 0 vs 1: 0.7865 |
| mnli_m | `45443c` | True | entailment=1, neutral=0, contradiction=5 | 0.3202 | 0.7812 | 1 vs 3: 0.7812 |
| alphanli | `91f9d1d9-934c-44f9-9677-3614def2874b2` | True | hyp1=1, hyp2=1 | 0.7811 | 0.7811 | 0 vs 1: 0.7811 |
| snli | `6907789234.jpg#3r1e` | True | entailment=3, neutral=3, contradiction=0 | 0.4038 | 0.7741 | 0 vs 5: 0.7741 |
| snli | `4926488843.jpg#1r1e` | True | entailment=4, neutral=2, contradiction=0 | 0.3293 | 0.7684 | 4 vs 5: 0.7684 |
| alphanli | `23946ca1-3c04-4ab2-9ab2-121e3af652f3-1` | True | hyp1=1, hyp2=1 | 0.7667 | 0.7667 | 0 vs 1: 0.7667 |
| snli | `1796608106.jpg#4r1n` | True | entailment=0, neutral=1, contradiction=5 | 0.2279 | 0.7610 | 0 vs 1: 0.7610 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| snli | `4265806100.jpg#0r1n` | neutral | contradiction | 0.9999 | 0.9999 | False |
| snli | `4527739022.jpg#0r1c` | neutral | contradiction | 0.9999 | 0.9998 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9998 | 0.9997 | False |
| mnli_m | `72315c` | contradiction | entailment | 0.9997 | 0.9996 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.9996 | 0.9992 | False |
| snli | `8221794333.jpg#0r1n` | neutral | entailment | 0.9993 | 0.9990 | False |
| snli | `3464708890.jpg#1r1n` | neutral | entailment | 0.9992 | 0.9989 | False |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | hyp2 | hyp1 | 0.9991 | 0.9982 | False |
| snli | `74706255.jpg#0r1c` | neutral | contradiction | 0.9991 | 0.9986 | False |
| snli | `4938457809.jpg#0r1c` | neutral | contradiction | 0.9990 | 0.9985 | False |
| snli | `3930850693.jpg#0r1n` | neutral | entailment | 0.9987 | 0.9981 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.9985 | 0.9977 | False |
| snli | `4865769760.jpg#2r1n` | neutral | entailment | 0.9978 | 0.9967 | False |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | hyp2 | hyp1 | 0.9978 | 0.9956 | False |
| mnli_m | `13221c` | neutral | contradiction | 0.9974 | 0.9961 | False |
| alphanli | `cd72cab5-f642-4e5e-914f-74ebdd2bc4ab-1` | hyp1 | hyp2 | 0.9969 | 0.9938 | False |
| snli | `3846674484.jpg#3r1n` | neutral | contradiction | 0.9961 | 0.9941 | False |
| snli | `4877883053.jpg#0r1c` | neutral | contradiction | 0.9952 | 0.9929 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9938 | 0.9908 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9932 | 0.9898 | False |
