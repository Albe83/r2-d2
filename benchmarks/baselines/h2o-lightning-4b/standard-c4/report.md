# ChaosNLI System One benchmark report: h2o-lightning-4b-standard-c4

- Suite: `standard`
- Seed: `42`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `h2o-lightning-4b`
- Git SHA: `91c9033187f4797747fdcbf6fb3ff3745760ae37` (dirty=False)
- Started: `2026-12-24T00:32:12.426298Z`; finished: `2026-12-24T00:44:34.859138Z`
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
| snli | 100/100 | 0.7200 | 0.7400 | 0.7475 | 0.4252 | 0.6883 | 0.0705 | 0.1213 |
| mnli_m | 100/100 | 0.6600 | 0.6700 | 0.6700 | 0.4240 | 0.7037 | 0.0749 | 0.1385 |
| alphanli | 100/100 | 0.8300 | 0.8100 | 0.8100 | 0.2445 | 0.3804 | 0.0636 | 0.0999 |
| overall | 300/300 | 0.7367 | 0.7400 | 0.7425 | 0.3646 | 0.5908 | 0.0697 | 0.0671 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100/100 | 0.7183 | 0.7417 | 0.4263 | 0.6878 | 0.0707 | 0.1199 |
| mnli_m | 100/100 | 0.6567 | 0.6667 | 0.4342 | 0.7155 | 0.0767 | 0.0838 |
| alphanli | 100/100 | 0.8350 | 0.8150 | 0.2407 | 0.3792 | 0.0633 | 0.0745 |
| overall | 300/300 | 0.7367 | 0.7411 | 0.3671 | 0.5941 | 0.0702 | 0.0589 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 0 | 0.7200 | 0.7400 | 0.4256 | 0.6860 | 0.0702 | 0.1225 |
| mnli_m | 100 | 0 | 0.6600 | 0.6700 | 0.4329 | 0.7132 | 0.0760 | 0.0955 |
| alphanli | 100 | 0 | 0.8400 | 0.8200 | 0.2361 | 0.3743 | 0.0617 | 0.0547 |
| overall | 300 | 0 | 0.7400 | 0.7433 | 0.3649 | 0.5911 | 0.0693 | 0.0542 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 4 | 0.0400 | 0.0180 | 0.0010 | 0.0225 |
| mnli_m | 100 | 6 | 0.0600 | 0.0267 | 0.0017 | 0.0323 |
| alphanli | 100 | 5 | 0.0500 | 0.0500 | 0.0082 | 0.1161 |
| overall | 300 | 15 | 0.0500 | 0.0316 | 0.0036 | 0.1161 |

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
| snli | A | 200 | 0.6452 |
| snli | B | 200 | 0.6443 |
| snli | C | 200 | 0.6371 |
| mnli_m | A | 200 | 0.5994 |
| mnli_m | B | 200 | 0.6017 |
| mnli_m | C | 200 | 0.5966 |
| alphanli | A | 100 | 0.7672 |
| alphanli | B | 100 | 0.7595 |
| overall | A | 500 | 0.6844 |
| overall | B | 500 | 0.6815 |
| overall | C | 400 | 0.6169 |

## Order sensitivity on repeat-overlap UIDs (first 10 per subset)

| Scope | Complete groups | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: |
| snli | 10 | 0.2000 | 0.0867 | 0.0010 | 0.0118 |
| mnli_m | 10 | 0.0000 | 0.0000 | 0.0009 | 0.0091 |
| alphanli | 10 | 0.0000 | 0.0000 | 0.0094 | 0.0567 |
| overall | 30 | 0.0667 | 0.0289 | 0.0038 | 0.0567 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 600 | 2104.970 | 2323.478 | 2444.825 | 87216 | 0 | 87216 | 740.324 |
| mnli_m | 600 | 2134.275 | 2356.967 | 2457.951 | 93048 | 0 | 93048 | 738.177 |
| alphanli | 200 | 2042.578 | 2251.695 | 2322.763 | 24856 | 0 | 24856 | 741.370 |
| overall | 1400 | 2107.697 | 2332.979 | 2444.825 | 205120 | 0 | 205120 | 742.416 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 1 | 0.4524 | 1.0000 |
| snli | [0.5, 0.6] | 12 | 0.5484 | 0.5833 |
| snli | [0.6, 0.7] | 8 | 0.6438 | 0.7500 |
| snli | [0.7, 0.8] | 16 | 0.7403 | 0.6250 |
| snli | [0.8, 0.9] | 27 | 0.8488 | 0.6296 |
| snli | [0.9, 1.0] | 36 | 0.9319 | 0.8611 |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 6 | 0.4834 | 0.3333 |
| mnli_m | [0.5, 0.6] | 21 | 0.5508 | 0.2857 |
| mnli_m | [0.6, 0.7] | 15 | 0.6529 | 0.8000 |
| mnli_m | [0.7, 0.8] | 17 | 0.7467 | 0.6471 |
| mnli_m | [0.8, 0.9] | 22 | 0.8646 | 0.9091 |
| mnli_m | [0.9, 1.0] | 19 | 0.9215 | 0.7895 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 8 | 0.5503 | 0.7500 |
| alphanli | [0.6, 0.7] | 7 | 0.6441 | 0.4286 |
| alphanli | [0.7, 0.8] | 12 | 0.7447 | 0.5833 |
| alphanli | [0.8, 0.9] | 27 | 0.8545 | 0.7778 |
| alphanli | [0.9, 1.0] | 46 | 0.9375 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 7 | 0.4790 | 0.4286 |
| overall | [0.5, 0.6] | 41 | 0.5500 | 0.4634 |
| overall | [0.6, 0.7] | 30 | 0.6484 | 0.7000 |
| overall | [0.7, 0.8] | 45 | 0.7439 | 0.6222 |
| overall | [0.8, 0.9] | 76 | 0.8554 | 0.7632 |
| overall | [0.9, 1.0] | 101 | 0.9325 | 0.9109 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| alphanli | `b80c2a34-6b8d-4c76-a501-0d0ca617dfa0-1` | True | hyp1=1, hyp2=1 | 0.1161 | 0.1161 | 0 vs 1: 0.1161 |
| alphanli | `23946ca1-3c04-4ab2-9ab2-121e3af652f3-1` | True | hyp1=1, hyp2=1 | 0.1050 | 0.1050 | 0 vs 1: 0.1050 |
| alphanli | `1c93e882-90d7-4de0-92ee-5e1ea47c6a6d-1` | False | hyp1=0, hyp2=2 | 0.1025 | 0.1025 | 0 vs 1: 0.1025 |
| alphanli | `22e681a7-1750-49c8-ab5f-23e35c1ec1d1-1` | True | hyp1=1, hyp2=1 | 0.0876 | 0.0876 | 0 vs 1: 0.0876 |
| alphanli | `1a24e594-7a29-4936-8054-5ededc0e124d-1` | False | hyp1=0, hyp2=2 | 0.0567 | 0.0567 | 0 vs 1: 0.0567 |
| alphanli | `1b4d5490-2f12-4404-b581-67d8bdc7ab24-1` | False | hyp1=0, hyp2=2 | 0.0414 | 0.0414 | 0 vs 1: 0.0414 |
| mnli_m | `68078c` | False | entailment=0, neutral=6, contradiction=0 | 0.0090 | 0.0323 | 2 vs 4: 0.0323 |
| alphanli | `ccaebc99-f3ee-495e-929c-efa82efae263-1` | False | hyp1=2, hyp2=0 | 0.0285 | 0.0285 | 0 vs 1: 0.0285 |
| mnli_m | `63729n` | False | entailment=0, neutral=6, contradiction=0 | 0.0085 | 0.0270 | 0 vs 5: 0.0270 |
| mnli_m | `102174n` | False | entailment=0, neutral=6, contradiction=0 | 0.0082 | 0.0259 | 4 vs 5: 0.0259 |
| alphanli | `fb6b2d3d-cccc-4824-8496-a49b15c82820-1` | True | hyp1=1, hyp2=1 | 0.0253 | 0.0253 | 0 vs 1: 0.0253 |
| alphanli | `dec2bf61-3f5a-427d-aa4f-c4632ad70554-1` | False | hyp1=2, hyp2=0 | 0.0244 | 0.0244 | 0 vs 1: 0.0244 |
| snli | `1796608106.jpg#4r1n` | False | entailment=0, neutral=6, contradiction=0 | 0.0052 | 0.0225 | 1 vs 5: 0.0225 |
| mnli_m | `24385c` | True | entailment=0, neutral=4, contradiction=2 | 0.0057 | 0.0213 | 0 vs 3: 0.0213 |
| mnli_m | `50531e` | True | entailment=3, neutral=3, contradiction=0 | 0.0047 | 0.0187 | 2 vs 5: 0.0187 |
| alphanli | `8ccc7964-0aea-4325-bc3c-ba1489018ffb-1` | False | hyp1=2, hyp2=0 | 0.0186 | 0.0186 | 0 vs 1: 0.0186 |
| alphanli | `c8264c6c-cc96-432e-933f-927de1a3b93c-1` | False | hyp1=2, hyp2=0 | 0.0182 | 0.0182 | 0 vs 1: 0.0182 |
| alphanli | `5296a3e6-0e82-4711-b67b-9e7378ffb7241` | False | hyp1=0, hyp2=2 | 0.0167 | 0.0167 | 0 vs 1: 0.0167 |
| mnli_m | `9047c` | False | entailment=0, neutral=6, contradiction=0 | 0.0047 | 0.0167 | 2 vs 5: 0.0167 |
| mnli_m | `41494n` | False | entailment=6, neutral=0, contradiction=0 | 0.0038 | 0.0150 | 0 vs 4: 0.0150 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `74768e` | entailment | neutral | 0.9442 | 0.9163 | False |
| mnli_m | `116111e` | entailment | contradiction | 0.9387 | 0.9080 | False |
| snli | `3930850693.jpg#0r1n` | neutral | entailment | 0.9275 | 0.8912 | False |
| snli | `7228557720.jpg#0r1n` | entailment | neutral | 0.9249 | 0.8874 | False |
| snli | `4926488843.jpg#1r1e` | entailment | neutral | 0.9245 | 0.8867 | False |
| snli | `299181827.jpg#2r1e` | entailment | neutral | 0.9206 | 0.8809 | False |
| snli | `2298283771.jpg#0r1c` | neutral | contradiction | 0.9099 | 0.8648 | False |
| mnli_m | `118652e` | neutral | entailment | 0.9096 | 0.8644 | False |
| mnli_m | `2942n` | neutral | contradiction | 0.9059 | 0.8588 | False |
| alphanli | `8e156865-66d4-4f90-b08f-0ee4b84197d8-1` | hyp2 | hyp1 | 0.8971 | 0.7943 | False |
| alphanli | `45ebac70-b33e-4aa6-940b-18134d3725012` | hyp2 | hyp1 | 0.8845 | 0.7689 | False |
| alphanli | `f424091e-39d7-4e17-b795-ba651ffb3c00-1` | hyp2 | hyp1 | 0.8771 | 0.7542 | False |
| snli | `3094568845.jpg#0r1c` | entailment | neutral | 0.8767 | 0.8150 | False |
| alphanli | `228aa48f-4d8d-4bbd-be2a-e5fd516be140-1` | hyp1 | hyp2 | 0.8758 | 0.7516 | False |
| snli | `3464708890.jpg#1r1n` | neutral | entailment | 0.8722 | 0.8084 | False |
| mnli_m | `123027n` | neutral | entailment | 0.8699 | 0.8049 | False |
| alphanli | `e619de3f-5a12-4352-8bfb-ba46bacea63d-1` | hyp1 | hyp2 | 0.8652 | 0.7303 | False |
| snli | `3181701312.jpg#2r1n` | entailment | neutral | 0.8547 | 0.7821 | False |
| snli | `3632197966.jpg#3r1n` | neutral | entailment | 0.8381 | 0.7572 | False |
| snli | `4938457809.jpg#0r1c` | neutral | contradiction | 0.8310 | 0.7465 | False |
