# ChaosNLI System One benchmark report: h2o-lightning-4b-standard-c4

- Suite: `standard`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `9831b36ac938f73dc102eccca0f96d1ed96310f4` (dirty=False)
- Started: `2026-12-24T01:24:04.456215Z`; finished: `2026-12-24T01:26:03.891314Z`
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
| snli | 100/100 | 0.7200 | 0.7400 | 0.7475 | 0.4235 | 0.6857 | 0.0707 | 0.1075 |
| mnli_m | 100/100 | 0.6500 | 0.6800 | 0.6800 | 0.4241 | 0.7039 | 0.0748 | 0.1504 |
| alphanli | 100/100 | 0.8300 | 0.8100 | 0.8100 | 0.2453 | 0.3808 | 0.0640 | 0.1003 |
| overall | 300/300 | 0.7333 | 0.7433 | 0.7458 | 0.3643 | 0.5901 | 0.0698 | 0.0663 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.7183 | 0.7417 | 0.4264 | 0.6878 | 0.0707 | 0.1195 |
| mnli_m | 100/100 | 0.6550 | 0.6683 | 0.4347 | 0.7165 | 0.0767 | 0.0861 |
| alphanli | 100/100 | 0.8350 | 0.8150 | 0.2414 | 0.3795 | 0.0635 | 0.0746 |
| overall | 300/300 | 0.7361 | 0.7417 | 0.3675 | 0.5946 | 0.0703 | 0.0593 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.7200 | 0.7400 | 0.4257 | 0.6860 | 0.0703 | 0.1350 |
| mnli_m | 100 | 0 | 0.6600 | 0.6700 | 0.4334 | 0.7143 | 0.0760 | 0.0931 |
| alphanli | 100 | 0 | 0.8400 | 0.8200 | 0.2369 | 0.3744 | 0.0618 | 0.0576 |
| overall | 300 | 0 | 0.7400 | 0.7433 | 0.3653 | 0.5916 | 0.0694 | 0.0537 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 4 | 0.0400 | 0.0180 | 0.0010 | 0.0219 |
| mnli_m | 100 | 7 | 0.0700 | 0.0327 | 0.0017 | 0.0327 |
| alphanli | 100 | 5 | 0.0500 | 0.0500 | 0.0083 | 0.1152 |
| overall | 300 | 16 | 0.0533 | 0.0336 | 0.0036 | 0.1152 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 202 | 0.3367 |
| snli | B | 203 | 0.3383 |
| snli | C | 195 | 0.3250 |
| mnli_m | A | 203 | 0.3383 |
| mnli_m | B | 202 | 0.3367 |
| mnli_m | C | 195 | 0.3250 |
| alphanli | A | 99 | 0.4950 |
| alphanli | B | 101 | 0.5050 |
| overall | A | 504 | 0.3900 |
| overall | B | 506 | 0.3933 |
| overall | C | 390 | 0.2167 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 200 | 0.6454 |
| snli | B | 200 | 0.6447 |
| snli | C | 200 | 0.6369 |
| mnli_m | A | 200 | 0.5995 |
| mnli_m | B | 200 | 0.6012 |
| mnli_m | C | 200 | 0.5962 |
| alphanli | A | 100 | 0.7668 |
| alphanli | B | 100 | 0.7593 |
| overall | A | 500 | 0.6843 |
| overall | B | 500 | 0.6814 |
| overall | C | 400 | 0.6165 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.0867 | 0.0010 | 0.0123 |
| mnli_m | 10 | 0.0000 | 0.0000 | 0.0010 | 0.0090 |
| alphanli | 10 | 0.0000 | 0.0000 | 0.0089 | 0.0489 |
| overall | 30 | 0.0667 | 0.0289 | 0.0037 | 0.0489 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 330.360 | 373.576 | 685.173 | 87216 | 0 | 87216 | 118.303 |
| mnli_m | 600 | 336.074 | 375.947 | 593.158 | 93048 | 0 | 93048 | 118.734 |
| alphanli | 200 | 326.767 | 376.641 | 927.815 | 24856 | 0 | 24856 | 118.303 |
| overall | 1400 | 332.109 | 375.047 | 685.173 | 205120 | 0 | 205120 | 119.402 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 1 | 0.4580 | 1.0000 |
| snli | [0.5, 0.6] | 12 | 0.5517 | 0.5833 |
| snli | [0.6, 0.7] | 9 | 0.6453 | 0.6667 |
| snli | [0.7, 0.8] | 15 | 0.7431 | 0.6667 |
| snli | [0.8, 0.9] | 25 | 0.8452 | 0.6000 |
| snli | [0.9, 1.0] | 38 | 0.9304 | 0.8684 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 5 | 0.4788 | 0.2000 |
| mnli_m | [0.5, 0.6] | 22 | 0.5504 | 0.2727 |
| mnli_m | [0.6, 0.7] | 15 | 0.6544 | 0.8000 |
| mnli_m | [0.7, 0.8] | 16 | 0.7437 | 0.6250 |
| mnli_m | [0.8, 0.9] | 22 | 0.8614 | 0.9091 |
| mnli_m | [0.9, 1.0] | 20 | 0.9202 | 0.8000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 8 | 0.5488 | 0.7500 |
| alphanli | [0.6, 0.7] | 7 | 0.6443 | 0.4286 |
| alphanli | [0.7, 0.8] | 12 | 0.7447 | 0.5833 |
| alphanli | [0.8, 0.9] | 27 | 0.8555 | 0.7778 |
| alphanli | [0.9, 1.0] | 46 | 0.9375 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 6 | 0.4753 | 0.3333 |
| overall | [0.5, 0.6] | 42 | 0.5504 | 0.4524 |
| overall | [0.6, 0.7] | 31 | 0.6495 | 0.6774 |
| overall | [0.7, 0.8] | 43 | 0.7438 | 0.6279 |
| overall | [0.8, 0.9] | 74 | 0.8538 | 0.7568 |
| overall | [0.9, 1.0] | 104 | 0.9316 | 0.9135 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `b80c2a34-6b8d-4c76-a501-0d0ca617dfa0-1` | True | hyp1=1, hyp2=1 | 0.1152 | 0.1152 | 0 vs 1: 0.1152 |
| alphanli | `23946ca1-3c04-4ab2-9ab2-121e3af652f3-1` | True | hyp1=1, hyp2=1 | 0.1116 | 0.1116 | 0 vs 1: 0.1116 |
| alphanli | `1c93e882-90d7-4de0-92ee-5e1ea47c6a6d-1` | False | hyp1=0, hyp2=2 | 0.1011 | 0.1011 | 0 vs 1: 0.1011 |
| alphanli | `22e681a7-1750-49c8-ab5f-23e35c1ec1d1-1` | True | hyp1=1, hyp2=1 | 0.0967 | 0.0967 | 0 vs 1: 0.0967 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | False | hyp1=0, hyp2=2 | 0.0489 | 0.0489 | 0 vs 1: 0.0489 |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | False | hyp1=0, hyp2=2 | 0.0429 | 0.0429 | 0 vs 1: 0.0429 |
| mnli_m | `68078c` | False | entailment=0, neutral=6, contradiction=0 | 0.0088 | 0.0327 | 2 vs 4: 0.0327 |
| mnli_m | `63729n` | False | entailment=0, neutral=6, contradiction=0 | 0.0095 | 0.0306 | 0 vs 5: 0.0306 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=2, hyp2=0 | 0.0273 | 0.0273 | 0 vs 1: 0.0273 |
| mnli_m | `102174n` | False | entailment=0, neutral=6, contradiction=0 | 0.0075 | 0.0246 | 2 vs 4: 0.0246 |
| alphanli | `fb6b2d3d-cccc-4824-8496-a49b15c82820-1` | True | hyp1=1, hyp2=1 | 0.0237 | 0.0237 | 0 vs 1: 0.0237 |
| mnli_m | `24385c` | True | entailment=0, neutral=4, contradiction=2 | 0.0061 | 0.0235 | 0 vs 5: 0.0235 |
| alphanli | `ccaebc99-f3ee-495e-929c-efa82efae263-1` | False | hyp1=2, hyp2=0 | 0.0228 | 0.0228 | 0 vs 1: 0.0228 |
| snli | `1796608106.jpg#4r1n` | False | entailment=0, neutral=6, contradiction=0 | 0.0048 | 0.0219 | 1 vs 5: 0.0219 |
| alphanli | `c8264c6c-cc96-432e-933f-927de1a3b93c-1` | False | hyp1=2, hyp2=0 | 0.0214 | 0.0214 | 0 vs 1: 0.0214 |
| alphanli | `8ccc7964-0aea-4325-bc3c-ba1489018ffb-1` | False | hyp1=2, hyp2=0 | 0.0192 | 0.0192 | 0 vs 1: 0.0192 |
| mnli_m | `9047c` | False | entailment=0, neutral=6, contradiction=0 | 0.0048 | 0.0155 | 2 vs 5: 0.0155 |
| mnli_m | `50531e` | True | entailment=3, neutral=3, contradiction=0 | 0.0042 | 0.0153 | 2 vs 5: 0.0153 |
| snli | `356566832.jpg#3r1n` | False | entailment=0, neutral=6, contradiction=0 | 0.0045 | 0.0148 | 4 vs 5: 0.0148 |
| mnli_m | `48222n` | False | entailment=6, neutral=0, contradiction=0 | 0.0041 | 0.0145 | 0 vs 5: 0.0145 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `74768e` | entailment | neutral | 0.9441 | 0.9162 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9398 | 0.9097 | False |
| snli | `4926488843.jpg#1r1e` | entailment | neutral | 0.9268 | 0.8902 | False |
| snli | `3930850693.jpg#0r1n` | neutral | entailment | 0.9259 | 0.8889 | False |
| snli | `7228557720.jpg#0r1n` | entailment | neutral | 0.9245 | 0.8868 | False |
| snli | `299181827.jpg#2r1e` | entailment | neutral | 0.9201 | 0.8801 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9118 | 0.8677 | False |
| mnli_m | `118652e` | neutral | entailment | 0.9081 | 0.8621 | False |
| mnli_m | `2942n` | neutral | contradiction | 0.9059 | 0.8588 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.8935 | 0.7870 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.8829 | 0.7659 | False |
| snli | `3094568845.jpg#0r1c` | entailment | neutral | 0.8776 | 0.8163 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.8763 | 0.7527 | False |
| alphanli | `228aa48f-4d8d-4bbd-be2a-e5fd516be140-1` | hyp1 | hyp2 | 0.8730 | 0.7460 | False |
| snli | `3464708890.jpg#1r1n` | neutral | entailment | 0.8693 | 0.8040 | False |
| mnli_m | `123027n` | neutral | entailment | 0.8672 | 0.8007 | False |
| alphanli | `e619de3f-5a12-4352-8bfb-ba46bacea63d-1` | hyp1 | hyp2 | 0.8612 | 0.7223 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8556 | 0.7835 | False |
| snli | `3632197966.jpg#3r1n` | neutral | entailment | 0.8418 | 0.7628 | False |
| mnli_m | `98944e` | entailment | neutral | 0.8296 | 0.7444 | False |
