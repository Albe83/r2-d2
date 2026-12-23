# ChaosNLI System One benchmark report: issue2-colibri-v1-standard

- Suite: `standard`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v1`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T20:55:57.958325Z`; finished: `2026-12-23T21:02:59.369962Z`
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
| snli | 100/100 | 0.6400 | 0.7100 | 0.7172 | 0.5519 | 1.2034 | 0.0917 | 0.2064 |
| mnli_m | 100/100 | 0.6200 | 0.6300 | 0.6300 | 0.5508 | 1.1309 | 0.1429 | 0.1520 |
| alphanli | 100/100 | 0.7700 | 0.7900 | 0.7900 | 0.3661 | 0.7699 | 0.1064 | 0.1504 |
| overall | 300/300 | 0.6767 | 0.7100 | 0.7124 | 0.4896 | 1.0348 | 0.1137 | 0.1587 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5900 | 0.7450 | 0.6585 | 1.8686 | 0.1227 | 0.2657 |
| mnli_m | 100/100 | 0.6050 | 0.6900 | 0.6109 | 1.5515 | 0.1452 | 0.2198 |
| alphanli | 100/100 | 0.7950 | 0.7850 | 0.3337 | 0.6658 | 0.1091 | 0.1242 |
| overall | 300/300 | 0.6633 | 0.7400 | 0.5344 | 1.3620 | 0.1257 | 0.2029 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.6000 | 0.7700 | 0.5749 | 1.0862 | 0.0679 | 0.2034 |
| mnli_m | 100 | 0 | 0.6200 | 0.7300 | 0.4969 | 0.9958 | 0.0673 | 0.1382 |
| alphanli | 100 | 0 | 0.8100 | 0.8300 | 0.2355 | 0.3652 | 0.0595 | 0.0490 |
| overall | 300 | 0 | 0.6767 | 0.7767 | 0.4358 | 0.8157 | 0.0649 | 0.1161 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 42 | 0.4200 | 0.2060 | 0.1230 | 0.8785 |
| mnli_m | 100 | 60 | 0.6000 | 0.3073 | 0.1657 | 0.9872 |
| alphanli | 100 | 27 | 0.2700 | 0.2700 | 0.1990 | 0.9915 |
| overall | 300 | 129 | 0.4300 | 0.2611 | 0.1626 | 0.9915 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 168 | 0.2800 |
| snli | B | 177 | 0.2950 |
| snli | C | 255 | 0.4250 |
| mnli_m | A | 170 | 0.2833 |
| mnli_m | B | 154 | 0.2567 |
| mnli_m | C | 276 | 0.4600 |
| alphanli | A | 123 | 0.6150 |
| alphanli | B | 77 | 0.3850 |
| overall | A | 461 | 0.3928 |
| overall | B | 408 | 0.3122 |
| overall | C | 531 | 0.2950 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.4930 |
| snli | B | 200 | 0.5272 |
| snli | C | 200 | 0.6932 |
| mnli_m | A | 200 | 0.4901 |
| mnli_m | B | 200 | 0.4993 |
| mnli_m | C | 200 | 0.7290 |
| alphanli | A | 100 | 0.8804 |
| alphanli | B | 100 | 0.6662 |
| overall | A | 500 | 0.6582 |
| overall | B | 500 | 0.5788 |
| overall | C | 400 | 0.7111 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.3000 | 0.1200 | 0.0811 | 0.7124 |
| mnli_m | 10 | 0.5000 | 0.2333 | 0.1198 | 0.7374 |
| alphanli | 10 | 0.3000 | 0.3000 | 0.2273 | 0.9915 |
| overall | 30 | 0.3667 | 0.2178 | 0.1427 | 0.9915 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 307.943 | 317.639 | 320.767 | 76416 | 600 | 77016 | 419.252 |
| mnli_m | 600 | 306.414 | 318.653 | 324.627 | 82248 | 600 | 82848 | 418.662 |
| alphanli | 200 | 284.748 | 310.251 | 321.310 | 21056 | 200 | 21256 | 420.151 |
| overall | 1400 | 305.871 | 317.761 | 323.328 | 179720 | 1400 | 181120 | 421.399 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 4 | 0.4796 | 1.0000 |
| snli | [0.5, 0.6] | 14 | 0.5627 | 0.2857 |
| snli | [0.6, 0.7] | 10 | 0.6411 | 0.4000 |
| snli | [0.7, 0.8] | 15 | 0.7384 | 0.6667 |
| snli | [0.8, 0.9] | 15 | 0.8313 | 0.8000 |
| snli | [0.9, 1.0] | 42 | 0.9696 | 0.7143 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 5 | 0.4680 | 0.2000 |
| mnli_m | [0.5, 0.6] | 23 | 0.5551 | 0.5217 |
| mnli_m | [0.6, 0.7] | 11 | 0.6483 | 0.5455 |
| mnli_m | [0.7, 0.8] | 13 | 0.7506 | 0.7692 |
| mnli_m | [0.8, 0.9] | 15 | 0.8545 | 0.6000 |
| mnli_m | [0.9, 1.0] | 33 | 0.9667 | 0.7273 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 3 | 0.5592 | 0.3333 |
| alphanli | [0.6, 0.7] | 6 | 0.6585 | 0.6667 |
| alphanli | [0.7, 0.8] | 11 | 0.7540 | 0.5455 |
| alphanli | [0.8, 0.9] | 7 | 0.8586 | 0.5714 |
| alphanli | [0.9, 1.0] | 73 | 0.9865 | 0.8493 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 9 | 0.4732 | 0.5556 |
| overall | [0.5, 0.6] | 40 | 0.5580 | 0.4250 |
| overall | [0.6, 0.7] | 27 | 0.6479 | 0.5185 |
| overall | [0.7, 0.8] | 39 | 0.7469 | 0.6667 |
| overall | [0.8, 0.9] | 37 | 0.8459 | 0.6757 |
| overall | [0.9, 1.0] | 148 | 0.9773 | 0.7838 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | True | hyp1=1, hyp2=1 | 0.9915 | 0.9915 | 0 vs 1: 0.9915 |
| mnli_m | `40710c` | True | entailment=1, neutral=2, contradiction=3 | 0.5905 | 0.9872 | 0 vs 1: 0.9872 |
| mnli_m | `116970c` | True | entailment=1, neutral=3, contradiction=2 | 0.5688 | 0.9673 | 0 vs 1: 0.9673 |
| alphanli | `abfb527c-919f-4f9e-b797-83477cb080be-1` | True | hyp1=1, hyp2=1 | 0.9530 | 0.9530 | 0 vs 1: 0.9530 |
| mnli_m | `102857n` | True | entailment=2, neutral=2, contradiction=2 | 0.6380 | 0.9470 | 1 vs 3: 0.9470 |
| alphanli | `9259dba6-466f-4ef2-9b48-c443f296b702-1` | True | hyp1=1, hyp2=1 | 0.9444 | 0.9444 | 0 vs 1: 0.9444 |
| alphanli | `b233e92f-13d7-4cbe-a027-29c0dee9bd8b-1` | True | hyp1=1, hyp2=1 | 0.9300 | 0.9300 | 0 vs 1: 0.9300 |
| alphanli | `6568517f-b2f8-4a58-a87f-8b74fb8e2b8c-1` | True | hyp1=1, hyp2=1 | 0.9060 | 0.9060 | 0 vs 1: 0.9060 |
| alphanli | `7533818a-ba94-4a1b-8742-2b613d0d202c1` | True | hyp1=1, hyp2=1 | 0.8967 | 0.8967 | 0 vs 1: 0.8967 |
| alphanli | `0247c6c9-cc36-4094-81ce-534e9bc17d212` | True | hyp1=1, hyp2=1 | 0.8901 | 0.8901 | 0 vs 1: 0.8901 |
| mnli_m | `136752n` | True | entailment=1, neutral=4, contradiction=1 | 0.4651 | 0.8807 | 2 vs 3: 0.8807 |
| snli | `8111204604.jpg#2r1c` | True | entailment=0, neutral=1, contradiction=5 | 0.3184 | 0.8785 | 1 vs 2: 0.8785 |
| snli | `5163589087.jpg#3r1c` | True | entailment=1, neutral=4, contradiction=1 | 0.4061 | 0.8709 | 0 vs 1: 0.8709 |
| alphanli | `ccaebc99-f3ee-495e-929c-efa82efae263-1` | True | hyp1=1, hyp2=1 | 0.8655 | 0.8655 | 0 vs 1: 0.8655 |
| mnli_m | `143608n` | True | entailment=2, neutral=3, contradiction=1 | 0.3973 | 0.8649 | 1 vs 3: 0.8649 |
| mnli_m | `9047c` | True | entailment=0, neutral=4, contradiction=2 | 0.3299 | 0.8633 | 0 vs 1: 0.8633 |
| snli | `1796608106.jpg#4r1n` | True | entailment=0, neutral=2, contradiction=4 | 0.3230 | 0.8619 | 1 vs 3: 0.8619 |
| snli | `7172108149.jpg#3r1c` | True | entailment=0, neutral=1, contradiction=5 | 0.3563 | 0.8584 | 1 vs 5: 0.8584 |
| snli | `7852369036.jpg#2r1c` | True | entailment=0, neutral=5, contradiction=1 | 0.3550 | 0.8392 | 1 vs 2: 0.8392 |
| mnli_m | `68078c` | True | entailment=2, neutral=3, contradiction=1 | 0.4666 | 0.8255 | 3 vs 4: 0.8255 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `74768e` | entailment | neutral | 0.9999 | 0.9999 | False |
| alphanli | `84a7dfe2-9ba5-481c-99a3-fcef390baedd-1` | hyp1 | hyp2 | 0.9999 | 0.9998 | False |
| alphanli | `cd72cab5-f642-4e5e-914f-74ebdd2bc4ab-1` | hyp1 | hyp2 | 0.9998 | 0.9995 | False |
| alphanli | `9259dba6-466f-4ef2-9b48-c443f296b702-1` | hyp1 | hyp2 | 0.9998 | 0.9995 | False |
| snli | `221597303.jpg#0r1c` | contradiction | entailment | 0.9991 | 0.9986 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9988 | 0.9982 | False |
| snli | `8111204604.jpg#2r1c` | contradiction | neutral | 0.9962 | 0.9943 | False |
| mnli_m | `13964e` | entailment | neutral | 0.9947 | 0.9921 | False |
| mnli_m | `48222n` | entailment | neutral | 0.9940 | 0.9910 | False |
| snli | `4265806100.jpg#0r1n` | neutral | contradiction | 0.9921 | 0.9882 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.9915 | 0.9830 | False |
| mnli_m | `102174n` | entailment | neutral | 0.9893 | 0.9840 | False |
| snli | `7228557720.jpg#0r1n` | entailment | neutral | 0.9832 | 0.9748 | False |
| snli | `93922153.jpg#2r1e` | entailment | neutral | 0.9818 | 0.9726 | False |
| alphanli | `9e7e17b8-de8e-4a6d-a579-26d0cd598939-1` | hyp1 | hyp2 | 0.9791 | 0.9582 | False |
| mnli_m | `72315c` | contradiction | entailment | 0.9788 | 0.9682 | False |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | hyp2 | hyp1 | 0.9786 | 0.9571 | False |
| alphanli | `6568517f-b2f8-4a58-a87f-8b74fb8e2b8c-1` | hyp1 | hyp2 | 0.9776 | 0.9552 | False |
| mnli_m | `34573e` | contradiction | entailment | 0.9764 | 0.9646 | False |
| snli | `4668912499.jpg#4r1e` | entailment | neutral | 0.9757 | 0.9636 | False |
