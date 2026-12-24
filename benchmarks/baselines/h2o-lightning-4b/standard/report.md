# ChaosNLI System One benchmark report: h2o-lightning-4b-standard

- Suite: `standard`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `9831b36ac938f73dc102eccca0f96d1ed96310f4` (dirty=False)
- Started: `2026-12-24T01:21:17.907181Z`; finished: `2026-12-24T01:23:15.375971Z`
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
| snli | 100/100 | 0.7200 | 0.7400 | 0.7475 | 0.4258 | 0.6901 | 0.0710 | 0.1223 |
| mnli_m | 100/100 | 0.6500 | 0.6800 | 0.6800 | 0.4248 | 0.7047 | 0.0747 | 0.1532 |
| alphanli | 100/100 | 0.8300 | 0.8100 | 0.8100 | 0.2442 | 0.3800 | 0.0639 | 0.0917 |
| overall | 300/300 | 0.7333 | 0.7433 | 0.7458 | 0.3650 | 0.5916 | 0.0699 | 0.0689 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.7183 | 0.7417 | 0.4275 | 0.6900 | 0.0710 | 0.1233 |
| mnli_m | 100/100 | 0.6517 | 0.6717 | 0.4349 | 0.7166 | 0.0765 | 0.0888 |
| alphanli | 100/100 | 0.8350 | 0.8150 | 0.2412 | 0.3797 | 0.0634 | 0.0739 |
| overall | 300/300 | 0.7350 | 0.7428 | 0.3678 | 0.5954 | 0.0703 | 0.0600 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.7100 | 0.7500 | 0.4268 | 0.6882 | 0.0705 | 0.1454 |
| mnli_m | 100 | 0 | 0.6600 | 0.6700 | 0.4336 | 0.7144 | 0.0758 | 0.0940 |
| alphanli | 100 | 0 | 0.8400 | 0.8200 | 0.2365 | 0.3745 | 0.0617 | 0.0710 |
| overall | 300 | 0 | 0.7367 | 0.7467 | 0.3656 | 0.5924 | 0.0694 | 0.0565 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 4 | 0.0400 | 0.0180 | 0.0010 | 0.0237 |
| mnli_m | 100 | 7 | 0.0700 | 0.0327 | 0.0017 | 0.0301 |
| alphanli | 100 | 5 | 0.0500 | 0.0500 | 0.0084 | 0.1162 |
| overall | 300 | 16 | 0.0533 | 0.0336 | 0.0037 | 0.1162 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 202 | 0.3367 |
| snli | B | 203 | 0.3383 |
| snli | C | 195 | 0.3250 |
| mnli_m | A | 202 | 0.3367 |
| mnli_m | B | 201 | 0.3350 |
| mnli_m | C | 197 | 0.3283 |
| alphanli | A | 99 | 0.4950 |
| alphanli | B | 101 | 0.5050 |
| overall | A | 503 | 0.3894 |
| overall | B | 505 | 0.3928 |
| overall | C | 392 | 0.2178 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.6450 |
| snli | B | 200 | 0.6443 |
| snli | C | 200 | 0.6367 |
| mnli_m | A | 200 | 0.5991 |
| mnli_m | B | 200 | 0.6012 |
| mnli_m | C | 200 | 0.5960 |
| alphanli | A | 100 | 0.7669 |
| alphanli | B | 100 | 0.7587 |
| overall | A | 500 | 0.6841 |
| overall | B | 500 | 0.6810 |
| overall | C | 400 | 0.6163 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.0867 | 0.0010 | 0.0118 |
| mnli_m | 10 | 0.0000 | 0.0000 | 0.0010 | 0.0111 |
| alphanli | 10 | 0.0000 | 0.0000 | 0.0094 | 0.0540 |
| overall | 30 | 0.0667 | 0.0289 | 0.0038 | 0.0540 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 83.022 | 88.207 | 94.824 | 87216 | 0 | 87216 | 116.835 |
| mnli_m | 600 | 83.806 | 94.894 | 106.964 | 93048 | 0 | 93048 | 116.705 |
| alphanli | 200 | 76.945 | 86.928 | 92.824 | 24856 | 0 | 24856 | 117.089 |
| overall | 1400 | 83.163 | 92.259 | 99.468 | 205120 | 0 | 205120 | 117.457 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 1 | 0.4473 | 1.0000 |
| snli | [0.5, 0.6] | 12 | 0.5470 | 0.5833 |
| snli | [0.6, 0.7] | 8 | 0.6411 | 0.7500 |
| snli | [0.7, 0.8] | 16 | 0.7402 | 0.6250 |
| snli | [0.8, 0.9] | 25 | 0.8465 | 0.6000 |
| snli | [0.9, 1.0] | 38 | 0.9306 | 0.8684 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 6 | 0.4808 | 0.1667 |
| mnli_m | [0.5, 0.6] | 21 | 0.5515 | 0.2857 |
| mnli_m | [0.6, 0.7] | 15 | 0.6488 | 0.8000 |
| mnli_m | [0.7, 0.8] | 16 | 0.7444 | 0.6250 |
| mnli_m | [0.8, 0.9] | 23 | 0.8625 | 0.9130 |
| mnli_m | [0.9, 1.0] | 19 | 0.9218 | 0.7895 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 7 | 0.5423 | 0.7143 |
| alphanli | [0.6, 0.7] | 9 | 0.6432 | 0.4444 |
| alphanli | [0.7, 0.8] | 12 | 0.7497 | 0.6667 |
| alphanli | [0.8, 0.9] | 26 | 0.8576 | 0.7692 |
| alphanli | [0.9, 1.0] | 46 | 0.9373 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 7 | 0.4760 | 0.2857 |
| overall | [0.5, 0.6] | 40 | 0.5485 | 0.4500 |
| overall | [0.6, 0.7] | 32 | 0.6453 | 0.6875 |
| overall | [0.7, 0.8] | 44 | 0.7443 | 0.6364 |
| overall | [0.8, 0.9] | 74 | 0.8554 | 0.7568 |
| overall | [0.9, 1.0] | 103 | 0.9320 | 0.9126 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `b80c2a34-6b8d-4c76-a501-0d0ca617dfa0-1` | True | hyp1=1, hyp2=1 | 0.1162 | 0.1162 | 0 vs 1: 0.1162 |
| alphanli | `23946ca1-3c04-4ab2-9ab2-121e3af652f3-1` | True | hyp1=1, hyp2=1 | 0.1125 | 0.1125 | 0 vs 1: 0.1125 |
| alphanli | `22e681a7-1750-49c8-ab5f-23e35c1ec1d1-1` | True | hyp1=1, hyp2=1 | 0.1040 | 0.1040 | 0 vs 1: 0.1040 |
| alphanli | `1c93e882-90d7-4de0-92ee-5e1ea47c6a6d-1` | False | hyp1=0, hyp2=2 | 0.1038 | 0.1038 | 0 vs 1: 0.1038 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | False | hyp1=0, hyp2=2 | 0.0540 | 0.0540 | 0 vs 1: 0.0540 |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | False | hyp1=0, hyp2=2 | 0.0431 | 0.0431 | 0 vs 1: 0.0431 |
| mnli_m | `68078c` | False | entailment=0, neutral=6, contradiction=0 | 0.0084 | 0.0301 | 2 vs 4: 0.0301 |
| mnli_m | `63729n` | False | entailment=0, neutral=6, contradiction=0 | 0.0093 | 0.0295 | 0 vs 5: 0.0295 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=2, hyp2=0 | 0.0264 | 0.0264 | 0 vs 1: 0.0264 |
| mnli_m | `102174n` | False | entailment=0, neutral=6, contradiction=0 | 0.0086 | 0.0258 | 2 vs 4: 0.0258 |
| alphanli | `fb6b2d3d-cccc-4824-8496-a49b15c82820-1` | True | hyp1=1, hyp2=1 | 0.0251 | 0.0251 | 0 vs 1: 0.0251 |
| alphanli | `ccaebc99-f3ee-495e-929c-efa82efae263-1` | False | hyp1=2, hyp2=0 | 0.0243 | 0.0243 | 0 vs 1: 0.0243 |
| snli | `1796608106.jpg#4r1n` | False | entailment=0, neutral=6, contradiction=0 | 0.0052 | 0.0237 | 1 vs 5: 0.0237 |
| alphanli | `8ccc7964-0aea-4325-bc3c-ba1489018ffb-1` | False | hyp1=2, hyp2=0 | 0.0216 | 0.0216 | 0 vs 1: 0.0216 |
| mnli_m | `50531e` | True | entailment=3, neutral=3, contradiction=0 | 0.0046 | 0.0189 | 2 vs 5: 0.0189 |
| mnli_m | `24385c` | True | entailment=0, neutral=4, contradiction=2 | 0.0048 | 0.0177 | 0 vs 3: 0.0177 |
| alphanli | `c8264c6c-cc96-432e-933f-927de1a3b93c-1` | False | hyp1=2, hyp2=0 | 0.0173 | 0.0173 | 0 vs 1: 0.0173 |
| mnli_m | `9047c` | False | entailment=0, neutral=6, contradiction=0 | 0.0049 | 0.0162 | 2 vs 5: 0.0162 |
| mnli_m | `41494n` | False | entailment=6, neutral=0, contradiction=0 | 0.0041 | 0.0157 | 0 vs 4: 0.0157 |
| snli | `356566832.jpg#3r1n` | False | entailment=0, neutral=6, contradiction=0 | 0.0042 | 0.0140 | 4 vs 5: 0.0140 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `74768e` | entailment | neutral | 0.9442 | 0.9163 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9397 | 0.9095 | False |
| snli | `4926488843.jpg#1r1e` | entailment | neutral | 0.9268 | 0.8902 | False |
| snli | `3930850693.jpg#0r1n` | neutral | entailment | 0.9261 | 0.8891 | False |
| snli | `7228557720.jpg#0r1n` | entailment | neutral | 0.9244 | 0.8865 | False |
| snli | `299181827.jpg#2r1e` | entailment | neutral | 0.9203 | 0.8805 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9139 | 0.8708 | False |
| mnli_m | `118652e` | neutral | entailment | 0.9081 | 0.8621 | False |
| mnli_m | `2942n` | neutral | contradiction | 0.9059 | 0.8588 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.8991 | 0.7983 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.8829 | 0.7659 | False |
| alphanli | `228aa48f-4d8d-4bbd-be2a-e5fd516be140-1` | hyp1 | hyp2 | 0.8785 | 0.7570 | False |
| snli | `3094568845.jpg#0r1c` | entailment | neutral | 0.8776 | 0.8163 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.8763 | 0.7527 | False |
| snli | `3464708890.jpg#1r1n` | neutral | entailment | 0.8721 | 0.8081 | False |
| mnli_m | `123027n` | neutral | entailment | 0.8690 | 0.8035 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8612 | 0.7919 | False |
| alphanli | `e619de3f-5a12-4352-8bfb-ba46bacea63d-1` | hyp1 | hyp2 | 0.8612 | 0.7223 | False |
| snli | `3634032601.jpg#2r1c` | neutral | contradiction | 0.8406 | 0.7609 | False |
| snli | `3632197966.jpg#3r1n` | neutral | entailment | 0.8398 | 0.7598 | False |
