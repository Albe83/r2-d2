# ChaosNLI System One benchmark report: issue2-colibri-v2-smoke

- Suite: `smoke`
- Seed: `42`
- Model: `qwen4-35b`
- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Template version: `systemone-choice-v1`
- Prompt profile: `colibri-v2`
- Git SHA: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0` (dirty=False)
- Started: `2026-12-23T21:06:38.051670Z`; finished: `2026-12-23T21:06:46.707197Z`
- Planned jobs: `28`

## Coverage and failures

| Scope | Selected items | Planned jobs | Valid | Invalid | Missing | Failure rate | Complete groups | Incomplete | Human tie items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 12 | 12 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| mnli_m | 2 | 12 | 12 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| alphanli | 2 | 4 | 4 | 0 | 0 | 0.0000 | 2 | 0 | 0 |
| overall | 6 | 28 | 28 | 0 | 0 | 0.0000 | 6 | 0 | 0 |

## Canonical order results

| Scope | Evaluated / selected | Accuracy old_label | Accuracy majority_label | Majority non-tied | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 1.0000 | 0.5000 | 0.5000 | 0.0822 | 0.2180 | 0.0872 | 0.1933 |
| mnli_m | 2/2 | 0.5000 | 0.5000 | 0.5000 | 0.5350 | 0.7730 | 0.1518 | 0.3334 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 1.0000 | 0.0011 | 0.0165 | 0.0295 | 0.0162 |
| overall | 6/6 | 0.8333 | 0.6667 | 0.6667 | 0.2061 | 0.3358 | 0.0895 | 0.1810 |

## all_orders results (complete groups only)

| Scope | Complete groups / selected | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2/2 | 0.3333 | 0.3333 | 1.0684 | 1.7998 | 0.1234 | 0.5404 |
| mnli_m | 2/2 | 0.5833 | 0.5833 | 0.6676 | 1.2354 | 0.2070 | 0.3524 |
| alphanli | 2/2 | 1.0000 | 1.0000 | 0.0009 | 0.0149 | 0.0311 | 0.0147 |
| overall | 6/6 | 0.6389 | 0.6389 | 0.5790 | 1.0167 | 0.1205 | 0.2927 |

## Mean probability vector argmax (offline experiment)

| Scope | Complete groups | Ties | Accuracy old_label | Accuracy majority_label | Brier old_label | NLL old_label | JSD label_dist (bits) | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 0 | 0.0000 | 0.5000 | 0.9313 | 1.1944 | 0.0456 | 0.6684 |
| mnli_m | 2 | 0 | 0.5000 | 0.5000 | 0.5775 | 0.7394 | 0.1497 | 0.3745 |
| alphanli | 2 | 0 | 1.0000 | 1.0000 | 0.0009 | 0.0149 | 0.0311 | 0.0147 |
| overall | 6 | 0 | 0.5000 | 0.6667 | 0.5032 | 0.6496 | 0.0754 | 0.3525 |

## order_sensitivity

| Scope | Complete groups | Flip count | Flip rate | Winner disagreement fraction | Pairwise JSD mean | Pairwise JSD max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 2 | 2 | 1.0000 | 0.4667 | 0.1610 | 0.5181 |
| mnli_m | 2 | 1 | 0.5000 | 0.1667 | 0.1093 | 0.6912 |
| alphanli | 2 | 0 | 0.0000 | 0.0000 | 0.0001 | 0.0002 |
| overall | 6 | 3 | 0.5000 | 0.2111 | 0.0901 | 0.6912 |

### Winner frequency by displayed position

| Scope | Position | Count | Weighted fraction |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.3333 |
| snli | B | 5 | 0.4167 |
| snli | C | 3 | 0.2500 |
| mnli_m | A | 4 | 0.3333 |
| mnli_m | B | 3 | 0.2500 |
| mnli_m | C | 5 | 0.4167 |
| alphanli | A | 2 | 0.5000 |
| alphanli | B | 2 | 0.5000 |
| overall | A | 10 | 0.3889 |
| overall | B | 10 | 0.3889 |
| overall | C | 8 | 0.2222 |

### Mean probability assigned to old_label by displayed position

| Scope | Position | Count | Weighted mean probability |
| --- | --- | ---: | ---: |
| snli | A | 4 | 0.2290 |
| snli | B | 4 | 0.3980 |
| snli | C | 4 | 0.3342 |
| mnli_m | A | 4 | 0.5568 |
| mnli_m | B | 4 | 0.5628 |
| mnli_m | C | 4 | 0.7206 |
| alphanli | A | 2 | 0.9838 |
| alphanli | B | 2 | 0.9868 |
| overall | A | 10 | 0.6461 |
| overall | B | 10 | 0.6974 |
| overall | C | 8 | 0.5274 |

## Latency, tokens and wall time

| Scope | Successful predictions | p50 ms | p95 ms | p99 ms | Input tokens | Output tokens | Total tokens | Wall time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 12 | 316.858 | 329.155 | 329.390 | 1614 | 12 | 1626 | 7.728 |
| mnli_m | 12 | 305.523 | 316.435 | 317.341 | 1548 | 12 | 1560 | 8.654 |
| alphanli | 4 | 292.297 | 298.647 | 298.793 | 454 | 4 | 458 | 4.843 |
| overall | 28 | 309.625 | 328.661 | 329.305 | 3616 | 28 | 3644 | 8.654 |

## ECE bins (canonical order)

| Scope | Bin | Count | Mean predicted probability | Empirical accuracy |
| --- | --- | ---: | ---: | ---: |
| snli | [0.0, 0.1] | 0 | n/a | n/a |
| snli | [0.1, 0.2] | 0 | n/a | n/a |
| snli | [0.2, 0.3] | 0 | n/a | n/a |
| snli | [0.3, 0.4] | 0 | n/a | n/a |
| snli | [0.4, 0.5] | 0 | n/a | n/a |
| snli | [0.5, 0.6] | 0 | n/a | n/a |
| snli | [0.6, 0.7] | 0 | n/a | n/a |
| snli | [0.7, 0.8] | 1 | 0.7430 | 1.0000 |
| snli | [0.8, 0.9] | 1 | 0.8703 | 1.0000 |
| snli | [0.9, 1.0] | 0 | n/a | n/a |
| mnli_m | [0.0, 0.1] | 0 | n/a | n/a |
| mnli_m | [0.1, 0.2] | 0 | n/a | n/a |
| mnli_m | [0.2, 0.3] | 0 | n/a | n/a |
| mnli_m | [0.3, 0.4] | 0 | n/a | n/a |
| mnli_m | [0.4, 0.5] | 0 | n/a | n/a |
| mnli_m | [0.5, 0.6] | 0 | n/a | n/a |
| mnli_m | [0.6, 0.7] | 1 | 0.6611 | 0.0000 |
| mnli_m | [0.7, 0.8] | 0 | n/a | n/a |
| mnli_m | [0.8, 0.9] | 0 | n/a | n/a |
| mnli_m | [0.9, 1.0] | 1 | 0.9944 | 1.0000 |
| alphanli | [0.0, 0.1] | 0 | n/a | n/a |
| alphanli | [0.1, 0.2] | 0 | n/a | n/a |
| alphanli | [0.2, 0.3] | 0 | n/a | n/a |
| alphanli | [0.3, 0.4] | 0 | n/a | n/a |
| alphanli | [0.4, 0.5] | 0 | n/a | n/a |
| alphanli | [0.5, 0.6] | 0 | n/a | n/a |
| alphanli | [0.6, 0.7] | 0 | n/a | n/a |
| alphanli | [0.7, 0.8] | 0 | n/a | n/a |
| alphanli | [0.8, 0.9] | 0 | n/a | n/a |
| alphanli | [0.9, 1.0] | 2 | 0.9838 | 1.0000 |
| overall | [0.0, 0.1] | 0 | n/a | n/a |
| overall | [0.1, 0.2] | 0 | n/a | n/a |
| overall | [0.2, 0.3] | 0 | n/a | n/a |
| overall | [0.3, 0.4] | 0 | n/a | n/a |
| overall | [0.4, 0.5] | 0 | n/a | n/a |
| overall | [0.5, 0.6] | 0 | n/a | n/a |
| overall | [0.6, 0.7] | 1 | 0.6611 | 0.0000 |
| overall | [0.7, 0.8] | 1 | 0.7430 | 1.0000 |
| overall | [0.8, 0.9] | 1 | 0.8703 | 1.0000 |
| overall | [0.9, 1.0] | 3 | 0.9873 | 1.0000 |

## 20 most unstable UIDs

| Subset | UID | Winner changed | Win counts | Pairwise JSD mean | Pairwise JSD max | Worst pair |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `59234e` | True | entailment=1, neutral=5, contradiction=0 | 0.2174 | 0.6912 | 3 vs 5: 0.6912 |
| snli | `2705659087.jpg#2r1c` | True | entailment=0, neutral=3, contradiction=3 | 0.1700 | 0.5181 | 0 vs 2: 0.5181 |
| snli | `3181701312.jpg#2r1n` | True | entailment=5, neutral=1, contradiction=0 | 0.1521 | 0.5018 | 0 vs 2: 0.5018 |
| mnli_m | `90039e` | False | entailment=6, neutral=0, contradiction=0 | 0.0011 | 0.0028 | 0 vs 3: 0.0028 |
| alphanli | `e319f711-9648-44b4-810e-079ab81ec86b-1` | False | hyp1=2, hyp2=0 | 0.0002 | 0.0002 | 0 vs 1: 0.0002 |
| alphanli | `7c0175db-a030-4fae-8a01-a8076449a630-1` | False | hyp1=0, hyp2=2 | 0.0000 | 0.0000 | 0 vs 1: 0.0000 |

## Highest-confidence canonical errors

| Subset | UID | Predicted | old_label | max probability | reported confidence | human tie |
| --- | --- | --- | --- | ---: | ---: | --- |
| mnli_m | `59234e` | neutral | entailment | 0.6611 | 0.4917 | False |
