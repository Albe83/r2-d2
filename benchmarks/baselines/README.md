# ChaosNLI System One benchmark baselines

All baselines were captured against the local Bosgame R2D2 service on
`http://127.0.0.1:8082/v1/systemone` with the live `qwen4-35b` chat backend,
model `qwen4-35b`, seed `42`, `template_version=systemone-choice-v1`, quantization
`IQ3_XXS`, backend build `unknown`, and neutral sampling
`{"temperature":1.0,"top_k":0,"top_p":1.0,"min_p":0.0,"repeat_penalty":1.0}`.

The run manifest records the git SHA and dirty flag at capture time. Historical
artifacts named `prompt-v1` use the message layout now named `cole-v1`; the
rename did not change any rendered bytes.

## Available runs

| Baseline | Suite | Selected items | Planned jobs | Valid | Failures | Raw capture (local, ignored) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [`baseline-smoke/`](baseline-smoke/) | smoke | 6 | 28 | 28 | 0 | `benchmarks/results/baseline-smoke/raw.jsonl.gz` (sha256 `944b7fa06ea0b392dabbe4055878dceb28915154edeb361ee7c1c1a8b4383aa9`) |
| [`baseline-standard/`](baseline-standard/) | standard | 300 | 1,400 | 1,400 | 0 | `benchmarks/results/baseline-standard/raw.jsonl.gz` (sha256 `96a1727a1cc1a24f13bba32982c40babbfd59bd4ee70d1e9a5e2a3e806381f2b`) |
| [`baseline-repeat/`](baseline-repeat/) | repeat | 30 | 600 | 600 | 0 | `benchmarks/results/baseline-repeat/raw.jsonl.gz` (sha256 `cc2ecc8cd65d2a98f30810b226283c523a178ba49d856907c4d496b73434e7dc`) |
| [`baseline-full/`](baseline-full/) | full | 4,645 | 21,742 | 21,742 | 0 | `benchmarks/results/baseline-full/raw.jsonl.gz` (sha256 `1e7994292b70bd6174b74097e189d57d3d093245ae450ba3216517241a239590`) |

Each baseline directory contains `manifest.json`, `summary.json`, `report.md`
and the compact `items.jsonl` / `predictions.jsonl` data (gzipped as
`items.jsonl.gz` / `predictions.jsonl.gz` for the full baseline; hashes in its
manifest refer to the uncompressed files). Raw captures remain under the ignored
`benchmarks/results/` tree.

Issue #2 prompt-profile A/B baselines (`r2d2-v1`, `cole-v1`, `colibri-v1`,
`colibri-v2` for smoke/standard/repeat), mixed-fixture checks and paired
comparison reports are under [`prompt-profiles/`](prompt-profiles/); see its
[README](prompt-profiles/README.md) for the comparative tables and recommendation.

Standalone evaluation (no R2D2 comparison, no full run) of the external
`h2o-lightning-4b` System One on port 8083, including sequential/concurrent
quality and a concurrency load test, is under
[`h2o-lightning-4b/`](h2o-lightning-4b/); see its
[README](h2o-lightning-4b/README.md).

## Full baseline (4,645 items, 21,742 requests)

- Canonical order: accuracy vs `old_label` `0.6960`, vs `majority_label`
  `0.7346` (`0.7379` excluding the 36 tied human-vote items), Brier `0.5005`,
  NLL `1.1968`, mean JSD vs `label_dist` `0.1408` bits, ECE `0.2097`.
- All orders, complete groups only, equal item weight: accuracy vs `old_label`
  `0.6909`, vs `majority_label` `0.7504`, Brier `0.5151`, NLL `1.2990`, mean JSD
  `0.1438` bits, ECE `0.2204`.
- Mean probability argmax (offline): accuracy vs `old_label` `0.7171`, vs
  `majority_label` `0.7871`, tie count `0`.
- Order sensitivity: flip rate `0.3610` (1,677/4,645 items), mean winner
  disagreement fraction `0.2165`, pairwise JSD mean `0.1345`, max `0.9986`.
- Repeat-overlap subset (same 30 UIDs as `repeat`): flip rate `0.3000` (9/30),
  mean disagreement fraction `0.2067`, pairwise JSD mean `0.1089`, max `0.8642`.
- Latency (successful): p50 `308.6 ms`, p95 `321.0 ms`, p99 `331.2 ms`;
  tokens `3,085,412` input / `21,742` output; wall time `6,574.7 s`.

## Standard baseline (300 items, 1,400 requests)

- Canonical order: accuracy vs `old_label` `0.6567`, vs `majority_label`
  `0.7167` (`0.7191` excluding the 1 tied human-vote item), Brier `0.5739`,
  NLL `1.4209`, mean JSD vs `label_dist` `0.1468` bits, ECE `0.2455`.
- All orders, complete groups only, equal item weight: accuracy vs `old_label`
  `0.6667`, vs `majority_label` `0.7372`, Brier `0.5718`, NLL `1.5315`, mean JSD
  `0.1479` bits, ECE `0.2430`.
- Mean probability argmax (offline): accuracy vs `old_label` `0.6867`, vs
  `majority_label` `0.7733`, tie count `0`.
- Order sensitivity: flip rate `0.3767` (113/300 items), mean winner
  disagreement fraction `0.2304`, pairwise JSD mean `0.1437`, max `0.9810`.
- Repeat-overlap subset (same 30 UIDs as `repeat`): flip rate `0.3333` (10/30),
  mean disagreement fraction `0.1911`, pairwise JSD mean `0.0903`, max `0.9499`.
- Latency (successful): p50 `309.9 ms`, p95 `321.7 ms`, p99 `332.9 ms`;
  tokens `197,920` input / `1,400` output; wall time `424.5 s`.

## Repeat baseline (30 items, 20 repeats each, 600 requests)

- Canonical order: accuracy vs `old_label` `0.7000`, vs `majority_label`
  `0.8333`, Brier `0.5326`, NLL `1.6613`, mean JSD `0.0966` bits, ECE `0.3077`.
- All repeats, complete groups only, equal item weight: accuracy vs `old_label`
  `0.7017`, vs `majority_label` `0.8317`, Brier `0.5337`, NLL `1.6815`, mean JSD
  `0.1011` bits, ECE `0.3025`.
- Repeat noise: flip rate `0.0333` (1/30 items), mean winner disagreement
  fraction `0.0033`, pairwise JSD mean `0.0012`, max `0.0944`.
- Same 30 UIDs in the standard permutation run: flip rate `0.3333`, max pairwise
  JSD `0.9499`.
- Latency (successful): p50 `308.5 ms`, p95 `321.7 ms`, p99 `324.5 ms`;
  tokens `81,020` input / `600` output; wall time `177.3 s`.

## Smoke baseline (6 items, 28 requests)

- Canonical order: accuracy vs `old_label` `0.8333`, vs `majority_label`
  `0.6667`, Brier `0.2965`, NLL `0.4779`, mean JSD `0.1198` bits, ECE `0.2225`.
- Order sensitivity: flip rate `0.5000` (3/6 items), pairwise JSD mean `0.1307`,
  max `0.7048`.
- Used for validation before the larger runs; 0 failures.
