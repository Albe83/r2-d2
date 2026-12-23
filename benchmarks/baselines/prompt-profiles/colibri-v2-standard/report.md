# ChaosNLI System One benchmark report: issue2-colibri-v2-standard

- Suite: `standard`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v2`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T21:06:47.479632Z`; finished: `2026-12-23T21:13:53.898887Z`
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
| snli | 100/100 | 0.6100 | 0.8100 | 0.8182 | 0.6276 | 1.6023 | 0.1022 | 0.2819 |
| mnli_m | 100/100 | 0.6200 | 0.5500 | 0.5500 | 0.5628 | 1.3490 | 0.1874 | 0.2197 |
| alphanli | 100/100 | 0.7900 | 0.8100 | 0.8100 | 0.3283 | 0.8106 | 0.0982 | 0.1370 |
| overall | 300/300 | 0.6733 | 0.7233 | 0.7258 | 0.5062 | 1.2540 | 0.1293 | 0.2065 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.5800 | 0.7867 | 0.7090 | 2.0935 | 0.1246 | 0.3312 |
| mnli_m | 100/100 | 0.6167 | 0.6733 | 0.6332 | 1.7764 | 0.1743 | 0.2630 |
| alphanli | 100/100 | 0.8050 | 0.8050 | 0.3078 | 0.6951 | 0.1029 | 0.1148 |
| overall | 300/300 | 0.6672 | 0.7550 | 0.5500 | 1.5217 | 0.1339 | 0.2358 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.5800 | 0.8100 | 0.6505 | 1.3671 | 0.0820 | 0.2966 |
| mnli_m | 100 | 0 | 0.6900 | 0.7000 | 0.5101 | 1.0336 | 0.0880 | 0.1811 |
| alphanli | 100 | 0 | 0.8300 | 0.8100 | 0.2417 | 0.4027 | 0.0684 | 0.0439 |
| overall | 300 | 0 | 0.7000 | 0.7733 | 0.4674 | 0.9345 | 0.0795 | 0.1591 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 33 | 0.3300 | 0.1433 | 0.0826 | 0.9059 |
| mnli_m | 100 | 56 | 0.5600 | 0.2713 | 0.1742 | 0.9851 |
| alphanli | 100 | 19 | 0.1900 | 0.1900 | 0.1353 | 0.9479 |
| overall | 300 | 108 | 0.3600 | 0.2016 | 0.1307 | 0.9851 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 196 | 0.3267 |
| snli | B | 204 | 0.3400 |
| snli | C | 200 | 0.3333 |
| mnli_m | A | 138 | 0.2300 |
| mnli_m | B | 214 | 0.3567 |
| mnli_m | C | 248 | 0.4133 |
| alphanli | A | 89 | 0.4450 |
| alphanli | B | 111 | 0.5550 |
| overall | A | 423 | 0.3339 |
| overall | B | 529 | 0.4172 |
| overall | C | 448 | 0.2489 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.5566 |
| snli | B | 200 | 0.6027 |
| snli | C | 200 | 0.5853 |
| mnli_m | A | 200 | 0.4383 |
| mnli_m | B | 200 | 0.6369 |
| mnli_m | C | 200 | 0.7048 |
| alphanli | A | 100 | 0.7330 |
| alphanli | B | 100 | 0.8452 |
| overall | A | 500 | 0.5984 |
| overall | B | 500 | 0.7164 |
| overall | C | 400 | 0.6450 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.0867 | 0.0442 | 0.4557 |
| mnli_m | 10 | 0.5000 | 0.2600 | 0.1583 | 0.8285 |
| alphanli | 10 | 0.2000 | 0.2000 | 0.0980 | 0.3378 |
| overall | 30 | 0.3000 | 0.1822 | 0.1002 | 0.8285 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 311.585 | 321.146 | 332.639 | 80616 | 600 | 81216 | 424.258 |
| mnli_m | 600 | 308.966 | 322.825 | 333.092 | 86448 | 600 | 87048 | 423.715 |
| alphanli | 200 | 293.614 | 322.660 | 334.221 | 22456 | 200 | 22656 | 425.196 |
| overall | 1400 | 309.770 | 322.535 | 333.092 | 189520 | 1400 | 190920 | 426.407 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 1 | 0.4878 | 0.0000 |
| snli | [0.5, 0.6] | 3 | 0.5158 | 0.0000 |
| snli | [0.6, 0.7] | 10 | 0.6481 | 0.5000 |
| snli | [0.7, 0.8] | 13 | 0.7576 | 0.5385 |
| snli | [0.8, 0.9] | 8 | 0.8630 | 0.6250 |
| snli | [0.9, 1.0] | 65 | 0.9835 | 0.6769 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 1 | 0.4468 | 1.0000 |
| mnli_m | [0.5, 0.6] | 12 | 0.5482 | 0.4167 |
| mnli_m | [0.6, 0.7] | 13 | 0.6337 | 0.4615 |
| mnli_m | [0.7, 0.8] | 11 | 0.7331 | 0.2727 |
| mnli_m | [0.8, 0.9] | 15 | 0.8537 | 0.6667 |
| mnli_m | [0.9, 1.0] | 48 | 0.9736 | 0.7708 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 5 | 0.5731 | 0.2000 |
| alphanli | [0.6, 0.7] | 7 | 0.6481 | 0.7143 |
| alphanli | [0.7, 0.8] | 8 | 0.7535 | 0.7500 |
| alphanli | [0.8, 0.9] | 4 | 0.8506 | 0.5000 |
| alphanli | [0.9, 1.0] | 76 | 0.9860 | 0.8553 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 2 | 0.4673 | 0.5000 |
| overall | [0.5, 0.6] | 20 | 0.5496 | 0.3000 |
| overall | [0.6, 0.7] | 30 | 0.6419 | 0.5333 |
| overall | [0.7, 0.8] | 32 | 0.7482 | 0.5000 |
| overall | [0.8, 0.9] | 27 | 0.8560 | 0.6296 |
| overall | [0.9, 1.0] | 189 | 0.9820 | 0.7725 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `102857n` | True | entailment=4, neutral=2, contradiction=0 | 0.4469 | 0.9851 | 1 vs 3: 0.9851 |
| mnli_m | `143608n` | True | entailment=2, neutral=4, contradiction=0 | 0.5033 | 0.9827 | 1 vs 3: 0.9827 |
| mnli_m | `138563c` | True | entailment=1, neutral=2, contradiction=3 | 0.5856 | 0.9639 | 2 vs 5: 0.9639 |
| alphanli | `9259dba6-466f-4ef2-9b48-c443f296b702-1` | True | hyp1=1, hyp2=1 | 0.9479 | 0.9479 | 0 vs 1: 0.9479 |
| mnli_m | `146129e` | True | entailment=4, neutral=2, contradiction=0 | 0.3724 | 0.9261 | 1 vs 3: 0.9261 |
| alphanli | `1593dc13-3c8e-4972-919f-f6aab274389c-1` | True | hyp1=1, hyp2=1 | 0.9255 | 0.9255 | 0 vs 1: 0.9255 |
| mnli_m | `73817e` | True | entailment=1, neutral=4, contradiction=1 | 0.4299 | 0.9132 | 3 vs 4: 0.9132 |
| snli | `4877883053.jpg#0r1c` | True | entailment=0, neutral=4, contradiction=2 | 0.3137 | 0.9059 | 3 vs 4: 0.9059 |
| mnli_m | `51985n` | True | entailment=0, neutral=4, contradiction=2 | 0.4476 | 0.8685 | 1 vs 3: 0.8685 |
| mnli_m | `116176c` | True | entailment=0, neutral=3, contradiction=3 | 0.3527 | 0.8572 | 2 vs 4: 0.8572 |
| snli | `1796608106.jpg#4r1n` | True | entailment=0, neutral=2, contradiction=4 | 0.2772 | 0.8437 | 1 vs 2: 0.8437 |
| mnli_m | `14191e` | True | entailment=3, neutral=1, contradiction=2 | 0.4773 | 0.8427 | 1 vs 4: 0.8427 |
| snli | `263984805.jpg#1r1e` | True | entailment=4, neutral=2, contradiction=0 | 0.3019 | 0.8369 | 1 vs 2: 0.8369 |
| snli | `3455964125.jpg#0r1n` | True | entailment=0, neutral=3, contradiction=3 | 0.2799 | 0.8358 | 2 vs 4: 0.8358 |
| mnli_m | `34094e` | True | entailment=4, neutral=2, contradiction=0 | 0.3099 | 0.8346 | 1 vs 3: 0.8346 |
| alphanli | `22e681a7-1750-49c8-ab5f-23e35c1ec1d1-1` | True | hyp1=1, hyp2=1 | 0.8329 | 0.8329 | 0 vs 1: 0.8329 |
| mnli_m | `85428e` | True | entailment=3, neutral=2, contradiction=1 | 0.4701 | 0.8319 | 1 vs 2: 0.8319 |
| mnli_m | `59234e` | True | entailment=2, neutral=4, contradiction=0 | 0.2673 | 0.8285 | 1 vs 5: 0.8285 |
| mnli_m | `116970c` | True | entailment=0, neutral=3, contradiction=3 | 0.3225 | 0.8279 | 2 vs 4: 0.8279 |
| alphanli | `12e51e6c-e3a4-4982-90f6-ed093f9ff0b82` | True | hyp1=1, hyp2=1 | 0.8259 | 0.8259 | 0 vs 1: 0.8259 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | hyp2 | hyp1 | 1.0000 | 1.0000 | False |
| mnli_m | `72315c` | contradiction | entailment | 1.0000 | 0.9999 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9999 | 0.9998 | False |
| snli | `4265806100.jpg#0r1n` | neutral | contradiction | 0.9994 | 0.9990 | False |
| mnli_m | `45443c` | contradiction | neutral | 0.9989 | 0.9984 | False |
| mnli_m | `99708e` | entailment | neutral | 0.9984 | 0.9977 | False |
| snli | `8081167161.jpg#0r1c` | neutral | contradiction | 0.9983 | 0.9974 | False |
| snli | `74706255.jpg#0r1c` | neutral | contradiction | 0.9975 | 0.9963 | False |
| alphanli | `e619de3f-5a12-4352-8bfb-ba46bacea63d-1` | hyp1 | hyp2 | 0.9970 | 0.9940 | False |
| snli | `4668912499.jpg#4r1e` | entailment | neutral | 0.9966 | 0.9949 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.9966 | 0.9931 | False |
| snli | `3846674484.jpg#3r1n` | neutral | contradiction | 0.9958 | 0.9937 | False |
| snli | `4938457809.jpg#0r1c` | neutral | contradiction | 0.9935 | 0.9903 | False |
| snli | `2746943665.jpg#1r1c` | neutral | contradiction | 0.9925 | 0.9888 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9919 | 0.9879 | False |
| snli | `7228557720.jpg#0r1n` | entailment | neutral | 0.9873 | 0.9810 | False |
| snli | `4757246740.jpg#0r1n` | neutral | contradiction | 0.9873 | 0.9809 | False |
| mnli_m | `118652e` | neutral | entailment | 0.9872 | 0.9809 | False |
| snli | `4527739022.jpg#0r1c` | neutral | contradiction | 0.9867 | 0.9801 | False |
