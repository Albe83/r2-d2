# h2o-lightning-4b System One evaluation

Standalone quality and speed evaluation of the external System One service on
`http://127.0.0.1:8083/v1/systemone`. There is no comparison with R2D2 and no
`full` run.

## Service and capture metadata

- Model from `GET /v1/models`: `h2o-lightning-4b` (llama.cpp, GGUF, `Q8_0`,
  about 4.2B parameters). Snapshot in [`models.json`](models.json).
- Public endpoint: `http://127.0.0.1:8083/v1/systemone`
- Profile/service label recorded in manifests: `h2o-lightning-4b`
- Seed `42`, `template_version=systemone-choice-v1`
- `backend_build=llama.cpp`, `quantization=Q8_0`, `sampling=unknown`
- Git commit `91c9033187f4797747fdcbf6fb3ff3745760ae37`, clean
- Client-side order/plan identical to the standard ChaosNLI benchmark

API compatibility notes: `/v1/systemone` returned the expected `choice`,
`noul` and `score` response shapes. The service reported
`usage.output_tokens=0` on every request, and score `confidence` values did not
follow R2D2's formula (for example `score-ten` returned `0.0`); they stayed in
`[0, 1]`. ChaosNLI quality runs are `choice` only.

## Coverage

| Run | Items | Requests | Valid | Failures | Wall s |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mixed fixtures (`choice`/`noul`/`score`) | 11 fixtures | 11 | 11 | 0 | n/a |
| `smoke` sequential | 6 | 28 | 28 | 0 | 13.6 |
| `standard` sequential | 300 | 1,400 | 1,400 | 0 | 735.3 |
| `repeat` sequential | 30 | 600 | 600 | 0 | 306.2 |
| `standard` concurrency 4 | 300 | 1,400 | 1,400 | 0 | 742.4 |

Raw captures remain local and ignored under
`benchmarks/results/h2o-lightning-4b-<suite>/raw.jsonl.gz`; each manifest records
raw and predictions SHA-256 hashes. The mixed-fixture response snapshot is
[`mixed-fixtures.json`](mixed-fixtures.json).

## Quality: standard sequential

| Metric | Value |
| --- | ---: |
| Accuracy `old_label` (canonical) | 0.7333 |
| Accuracy `majority_label` (canonical) | 0.7433 |
| Brier `old_label` | 0.3645 |
| NLL `old_label` | 0.5904 |
| ECE | 0.0703 |
| JSD to human `label_dist` mean | 0.0696 bits |
| All-orders accuracy `old_label` | 0.7350 |
| All-orders ECE | 0.0605 |
| Mean-probability argmax accuracy `old_label` | 0.7400 |
| Order flip rate | 0.0533 (16/300) |
| Winner disagreement fraction mean | 0.0349 |
| Pairwise JSD mean / max | 0.0037 / 0.1185 |
| Repeat-overlap flip rate (30 UIDs) | 0.0667 (2/30) |
| Latency p50 / p95 / p99 | 520.4 / 619.3 / 716.7 ms |
| Input / output tokens | 205,120 / 0 |

By subset:

| Subset | Items | Requests | Old acc. | Majority acc. | Brier | ECE | JSD human | Flip rate | Pairwise JSD mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 600 | 0.7200 | 0.7400 | 0.4247 | 0.1211 | 0.0703 | 0.0400 | 0.0010 |
| mnli_m | 100 | 600 | 0.6600 | 0.6700 | 0.4239 | 0.1384 | 0.0748 | 0.0600 | 0.0017 |
| alphanli | 100 | 200 | 0.8200 | 0.8200 | 0.2448 | 0.0900 | 0.0636 | 0.0600 | 0.0083 |

## Quality: repeat sequential

- Canonical accuracy `old_label` `0.7667`, `majority_label` `0.8333`
- Brier `0.3448`, ECE `0.1125`, JSD to human `0.0660` bits
- Repeat noise: **flip rate `0.0`**, pairwise JSD mean/max `0.0 / 0.0`
- Input / output tokens `84,220 / 0`; wall time `306.2 s`

## Quality under concurrency 4 vs sequential

Paired sequential-vs-concurrency-4 comparison on the same 1,400 standard jobs
and same 300 UIDs:

- Accuracy `old_label`: `0.7333` vs `0.7367`, delta `+0.0033` (95% CI
  `[+0.0000, +0.0100]`), corrected/regressed `1/0`
- Accuracy `majority_label`: `0.7433` vs `0.7400`, delta `-0.0033` (95% CI
  `[-0.0100, +0.0000]`), corrected/regressed `0/1`
- Flip rate: `0.0533` vs `0.0500`, delta `-0.0033` (95% CI `[-0.0100, +0.0000]`)
- Brier `0.36448` vs `0.36457`, ECE `0.07033` vs `0.06707`, JSD human
  `0.06958` vs `0.06967`; failures `0` in both
- Latency p50 `520.4` → `2107.7 ms`, p95 `619.3` → `2333.0 ms`, p99
  `716.7` → `2444.8 ms`; wall time `735.3` → `742.4 s`

Quality is effectively unchanged; latency increases by about 4× at
concurrency 4.

## Speed: sequential and concurrent load test

Closed-loop test on a fixed 200-request pool from the `standard` plan, 200
requests per concurrency level, 10 warmup requests, persistent HTTP connections,
no retries, timeout 120 s. Raw timings stay local in
`benchmarks/results/h2o-lightning-4b-load/raw-load.jsonl.gz`.

| Concurrency | Requests | Valid | Failures | Wall s | Req/s | Mean ms | p50 ms | p95 ms | p99 ms | Input tokens/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 200 | 200 | 0 | 106.64 | 1.88 | 533.2 | 523.1 | 645.2 | 733.0 | 277.0 |
| 2 | 200 | 200 | 0 | 106.32 | 1.88 | 1060.8 | 1050.8 | 1221.3 | 1336.0 | 277.8 |
| 4 | 200 | 200 | 0 | 106.75 | 1.87 | 2126.3 | 2124.4 | 2357.0 | 2521.4 | 276.7 |
| 8 | 200 | 200 | 0 | 108.35 | 1.85 | 4304.2 | 4323.6 | 4645.0 | 4862.5 | 272.6 |
| 16 | 200 | 200 | 0 | 111.08 | 1.80 | 8679.5 | 8793.3 | 9456.9 | 9468.4 | 265.9 |

The service processes requests sequentially/serialized: throughput stays near
`1.85–1.88 req/s` from concurrency 1 through 8 and degrades slightly to
`1.80 req/s` at 16. Per-request latency grows almost linearly with concurrency
(about `0.52 s`, `1.05 s`, `2.12 s`, `4.32 s`, `8.79 s` at p50 for concurrency
`1, 2, 4, 8, 16`). There were no failures or timeouts up to concurrency 16.

## Result directories

- [`smoke/`](smoke/), [`standard/`](standard/), [`repeat/`](repeat/),
  [`standard-c4/`](standard-c4/): manifest, summary, report, items, predictions
- [`compare-standard-vs-c4/`](compare-standard-vs-c4/): paired comparison JSON
  and report
- [`load/`](load/): load-test `summary.json` and `report.md`
- [`mixed-fixtures.json`](mixed-fixtures.json), [`models.json`](models.json)
