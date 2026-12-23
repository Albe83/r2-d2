# ChaosNLI System One benchmark report: issue2-cole-v1-standard

- Suite: `standard`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `cole-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:45:49.995624Z`; finished: `2026-12-23T20:52:56.807932Z`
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
| snli | 100/100 | 0.6000 | 0.7100 | 0.7071 | 0.6604 | 1.6467 | 0.1655 | 0.2125 |
| mnli_m | 100/100 | 0.5400 | 0.5500 | 0.5500 | 0.7464 | 1.8941 | 0.2433 | 0.3116 |
| alphanli | 100/100 | 0.7400 | 0.8000 | 0.8000 | 0.4582 | 1.1268 | 0.1263 | 0.2453 |
| overall | 300/300 | 0.6267 | 0.6867 | 0.6856 | 0.6217 | 1.5559 | 0.1784 | 0.2535 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5767 | 0.7233 | 0.7087 | 2.1997 | 0.1600 | 0.2964 |
| mnli_m | 100/100 | 0.5650 | 0.6183 | 0.7236 | 2.0306 | 0.2114 | 0.3038 |
| alphanli | 100/100 | 0.8000 | 0.8000 | 0.3599 | 0.8826 | 0.1234 | 0.1719 |
| overall | 300/300 | 0.6472 | 0.7139 | 0.5974 | 1.7043 | 0.1649 | 0.2510 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.6100 | 0.7700 | 0.5711 | 1.0245 | 0.0710 | 0.1916 |
| mnli_m | 100 | 0 | 0.6500 | 0.7000 | 0.5104 | 0.9223 | 0.0756 | 0.1284 |
| alphanli | 100 | 0 | 0.8300 | 0.8500 | 0.2827 | 0.5547 | 0.0825 | 0.1214 |
| overall | 300 | 0 | 0.6967 | 0.7733 | 0.4547 | 0.8338 | 0.0764 | 0.1227 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 56 | 0.5600 | 0.2893 | 0.1985 | 0.9865 |
| mnli_m | 100 | 73 | 0.7300 | 0.4007 | 0.2850 | 0.9918 |
| alphanli | 100 | 20 | 0.2000 | 0.2000 | 0.1607 | 0.9267 |
| overall | 300 | 149 | 0.4967 | 0.2967 | 0.2147 | 0.9918 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 148 | 0.2467 |
| snli | B | 154 | 0.2567 |
| snli | C | 298 | 0.4967 |
| mnli_m | A | 133 | 0.2217 |
| mnli_m | B | 157 | 0.2617 |
| mnli_m | C | 310 | 0.5167 |
| alphanli | A | 94 | 0.4700 |
| alphanli | B | 106 | 0.5300 |
| overall | A | 375 | 0.3128 |
| overall | B | 417 | 0.3494 |
| overall | C | 608 | 0.3378 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.4388 |
| snli | B | 200 | 0.4952 |
| snli | C | 200 | 0.7370 |
| mnli_m | A | 200 | 0.4315 |
| mnli_m | B | 200 | 0.4326 |
| mnli_m | C | 200 | 0.7632 |
| alphanli | A | 100 | 0.7442 |
| alphanli | B | 100 | 0.8102 |
| overall | A | 500 | 0.5676 |
| overall | B | 500 | 0.6123 |
| overall | C | 400 | 0.7501 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.5000 | 0.2533 | 0.1967 | 0.9317 |
| mnli_m | 10 | 0.7000 | 0.3600 | 0.2563 | 0.9464 |
| alphanli | 10 | 0.3000 | 0.3000 | 0.2766 | 0.8436 |
| overall | 30 | 0.5000 | 0.3044 | 0.2432 | 0.9464 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 310.625 | 319.210 | 328.879 | 81216 | 600 | 81816 | 424.627 |
| mnli_m | 600 | 306.748 | 323.439 | 367.325 | 87048 | 600 | 87648 | 424.082 |
| alphanli | 200 | 302.182 | 329.444 | 335.999 | 22656 | 200 | 22856 | 425.557 |
| overall | 1400 | 309.019 | 322.859 | 336.065 | 190920 | 1400 | 192320 | 426.800 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 2 | 0.4586 | 0.5000 |
| snli | [0.5, 0.6] | 16 | 0.5507 | 0.5625 |
| snli | [0.6, 0.7] | 13 | 0.6582 | 0.6923 |
| snli | [0.7, 0.8] | 16 | 0.7637 | 0.6875 |
| snli | [0.8, 0.9] | 19 | 0.8503 | 0.4737 |
| snli | [0.9, 1.0] | 34 | 0.9752 | 0.6176 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 1 | 0.3831 | 0.0000 |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 8 | 0.5536 | 0.7500 |
| mnli_m | [0.6, 0.7] | 14 | 0.6533 | 0.4286 |
| mnli_m | [0.7, 0.8] | 18 | 0.7349 | 0.6111 |
| mnli_m | [0.8, 0.9] | 19 | 0.8525 | 0.4737 |
| mnli_m | [0.9, 1.0] | 40 | 0.9660 | 0.5500 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 5 | 0.5330 | 1.0000 |
| alphanli | [0.6, 0.7] | 4 | 0.6382 | 0.2500 |
| alphanli | [0.7, 0.8] | 4 | 0.7375 | 0.2500 |
| alphanli | [0.8, 0.9] | 5 | 0.8513 | 0.6000 |
| alphanli | [0.9, 1.0] | 82 | 0.9931 | 0.7805 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 1 | 0.3831 | 0.0000 |
| overall | [0.4, 0.5] | 2 | 0.4586 | 0.5000 |
| overall | [0.5, 0.6] | 29 | 0.5484 | 0.6897 |
| overall | [0.6, 0.7] | 31 | 0.6534 | 0.5161 |
| overall | [0.7, 0.8] | 38 | 0.7473 | 0.6053 |
| overall | [0.8, 0.9] | 43 | 0.8514 | 0.4884 |
| overall | [0.9, 1.0] | 156 | 0.9823 | 0.6859 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `68078c` | True | entailment=2, neutral=2, contradiction=2 | 0.7558 | 0.9918 | 0 vs 5: 0.9918 |
| snli | `5456862756.jpg#0r1e` | True | entailment=3, neutral=2, contradiction=1 | 0.5592 | 0.9865 | 0 vs 3: 0.9865 |
| mnli_m | `45443c` | True | entailment=0, neutral=1, contradiction=5 | 0.3395 | 0.9855 | 1 vs 2: 0.9855 |
| snli | `3464708890.jpg#1r1n` | True | entailment=3, neutral=3, contradiction=0 | 0.5412 | 0.9839 | 1 vs 3: 0.9839 |
| snli | `4926488843.jpg#1r1e` | True | entailment=2, neutral=2, contradiction=2 | 0.5955 | 0.9821 | 0 vs 3: 0.9821 |
| mnli_m | `98944e` | True | entailment=3, neutral=3, contradiction=0 | 0.5148 | 0.9790 | 3 vs 4: 0.9790 |
| mnli_m | `114074e` | True | entailment=3, neutral=2, contradiction=1 | 0.5814 | 0.9771 | 1 vs 3: 0.9771 |
| snli | `1796608106.jpg#4r1n` | True | entailment=2, neutral=2, contradiction=2 | 0.5587 | 0.9715 | 1 vs 2: 0.9715 |
| mnli_m | `102857n` | True | entailment=2, neutral=3, contradiction=1 | 0.5753 | 0.9655 | 1 vs 5: 0.9655 |
| snli | `3181322965.jpg#4r1c` | True | entailment=2, neutral=2, contradiction=2 | 0.6397 | 0.9636 | 0 vs 5: 0.9636 |
| mnli_m | `30894c` | True | entailment=1, neutral=4, contradiction=1 | 0.5144 | 0.9600 | 0 vs 5: 0.9600 |
| mnli_m | `98561e` | True | entailment=4, neutral=2, contradiction=0 | 0.4417 | 0.9580 | 1 vs 2: 0.9580 |
| mnli_m | `78013n` | True | entailment=2, neutral=4, contradiction=0 | 0.3523 | 0.9569 | 2 vs 5: 0.9569 |
| snli | `3859014834.jpg#1r1n` | True | entailment=3, neutral=1, contradiction=2 | 0.4517 | 0.9567 | 0 vs 3: 0.9567 |
| mnli_m | `51985n` | True | entailment=2, neutral=3, contradiction=1 | 0.5516 | 0.9548 | 0 vs 5: 0.9548 |
| snli | `8111204604.jpg#2r1c` | True | entailment=1, neutral=1, contradiction=4 | 0.3728 | 0.9504 | 1 vs 2: 0.9504 |
| mnli_m | `54904e` | True | entailment=3, neutral=3, contradiction=0 | 0.4758 | 0.9464 | 1 vs 3: 0.9464 |
| snli | `3181701312.jpg#2r1n` | True | entailment=3, neutral=2, contradiction=1 | 0.5222 | 0.9317 | 0 vs 2: 0.9317 |
| mnli_m | `59234e` | True | entailment=2, neutral=3, contradiction=1 | 0.6003 | 0.9270 | 0 vs 5: 0.9270 |
| alphanli | `1c93e882-90d7-4de0-92ee-5e1ea47c6a6d-1` | True | hyp1=1, hyp2=1 | 0.9267 | 0.9267 | 0 vs 1: 0.9267 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `116111e` | entailment | contradiction | 1.0000 | 1.0000 | False |
| alphanli | `c15b4b1d-608a-4649-8e3b-ff70c58b0a56-1` | hyp2 | hyp1 | 1.0000 | 0.9999 | False |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | hyp2 | hyp1 | 1.0000 | 0.9999 | False |
| alphanli | `cd72cab5-f642-4e5e-914f-74ebdd2bc4ab-1` | hyp1 | hyp2 | 0.9998 | 0.9996 | False |
| mnli_m | `45443c` | contradiction | neutral | 0.9997 | 0.9996 | False |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | hyp2 | hyp1 | 0.9997 | 0.9994 | False |
| alphanli | `ccaebc99-f3ee-495e-929c-efa82efae263-1` | hyp2 | hyp1 | 0.9981 | 0.9962 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.9978 | 0.9956 | False |
| mnli_m | `72315c` | contradiction | entailment | 0.9972 | 0.9958 | False |
| alphanli | `79a7194e-4192-4b24-90fe-899b3b10ab5c-1` | hyp2 | hyp1 | 0.9971 | 0.9941 | False |
| alphanli | `23946ca1-3c04-4ab2-9ab2-121e3af652f3-1` | hyp2 | hyp1 | 0.9965 | 0.9929 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.9960 | 0.9921 | False |
| snli | `8111204604.jpg#2r1c` | contradiction | neutral | 0.9947 | 0.9921 | False |
| alphanli | `f533bd5d-afac-47d2-9d5c-ce397d5e979d-1` | hyp2 | hyp1 | 0.9939 | 0.9878 | False |
| snli | `6272230270.jpg#0r1n` | neutral | contradiction | 0.9931 | 0.9897 | False |
| snli | `1796608106.jpg#4r1n` | contradiction | neutral | 0.9900 | 0.9851 | False |
| snli | `4938457809.jpg#0r1c` | neutral | contradiction | 0.9881 | 0.9821 | False |
| mnli_m | `13964e` | entailment | neutral | 0.9876 | 0.9813 | False |
| mnli_m | `74768e` | entailment | neutral | 0.9874 | 0.9810 | False |
| snli | `3181322965.jpg#4r1c` | contradiction | entailment | 0.9861 | 0.9791 | False |
