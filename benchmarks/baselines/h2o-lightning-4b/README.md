# h2o-lightning-4b System One evaluation (GPU rerun)

Standalone quality and speed evaluation of the external System One service on
`http://127.0.0.1:8083/v1/systemone`. There is no comparison with R2D2 and no
`full` run.

The earlier capture was accidentally executed on CPU and is superseded by this
GPU execution. The container `h2o-test` exposes `0.0.0.0:8083->8080/tcp` and
maps `/dev/dri/renderD128` into the container.

## Service and capture metadata

- Model from `GET /v1/models`: `h2o-lightning-4b` (llama.cpp, GGUF, `Q8_0`,
  about 4.2B parameters). Snapshot in [`models.json`](models.json).
- Public endpoint: `http://127.0.0.1:8083/v1/systemone`
- Profile/service label recorded in manifests: `h2o-lightning-4b`
- Seed `42`, `template_version=systemone-choice-v1`
- `backend_build=llama.cpp`, `quantization=Q8_0`, `sampling=unknown`
- Git commit `9831b36ac938f73dc102eccca0f96d1ed96310f4`, clean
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
| `smoke` sequential | 6 | 28 | 28 | 0 | 2.3 |
| `standard` sequential | 300 | 1,400 | 1,400 | 0 | 117.5 |
| `repeat` sequential | 30 | 600 | 600 | 0 | 48.8 |
| `standard` concurrency 4 | 300 | 1,400 | 1,400 | 0 | 119.4 |

Raw captures remain local and ignored under
`benchmarks/results/h2o-lightning-4b-<suite>/raw.jsonl.gz`; each manifest records
raw and predictions SHA-256 hashes. The mixed-fixture response snapshot is
[`mixed-fixtures.json`](mixed-fixtures.json).

## Quality: standard sequential

| Metric | Value |
| --- | ---: |
| Accuracy `old_label` (canonical) | 0.7333 |
| Accuracy `majority_label` (canonical) | 0.7433 |
| Brier `old_label` | 0.3650 |
| NLL `old_label` | 0.5916 |
| ECE | 0.0689 |
| JSD to human `label_dist` mean | 0.0699 bits |
| All-orders accuracy `old_label` | 0.7350 |
| All-orders ECE | 0.0600 |
| Mean-probability argmax accuracy `old_label` | 0.7367 |
| Order flip rate | 0.0533 (16/300) |
| Winner disagreement fraction mean | 0.0336 |
| Pairwise JSD mean / max | 0.0037 / 0.1162 |
| Repeat-overlap flip rate (30 UIDs) | 0.0667 (2/30) |
| Latency p50 / p95 / p99 | 83.2 / 92.3 / 99.5 ms |
| Input / output tokens | 205,120 / 0 |

By subset:

| Subset | Items | Requests | Old acc. | Majority acc. | Brier | ECE | JSD human | Flip rate | Pairwise JSD mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| snli | 100 | 600 | 0.7200 | 0.7400 | 0.4258 | 0.1223 | 0.0710 | 0.0400 | 0.0010 |
| mnli_m | 100 | 600 | 0.6500 | 0.6800 | 0.4248 | 0.1532 | 0.0747 | 0.0700 | 0.0017 |
| alphanli | 100 | 200 | 0.8300 | 0.8100 | 0.2442 | 0.0917 | 0.0639 | 0.0500 | 0.0084 |

## Quality: repeat sequential

- Canonical accuracy `old_label` `0.7667`, `majority_label` `0.8333`
- Brier `0.3454`, ECE `0.1124`, JSD to human `0.0666` bits
- Repeat noise: **flip rate `0.0`**, pairwise JSD mean/max `0.0 / 0.0`
- Input / output tokens `84,220 / 0`; wall time `48.8 s`

## Quality under concurrency 4 vs sequential

Paired sequential-vs-concurrency-4 comparison on the same 1,400 standard jobs
and same 300 UIDs:

- Accuracy `old_label`: `0.7333` vs `0.7333`, delta `0.0` (95% CI `[0.0, 0.0]`),
  corrected/regressed `0/0`
- Accuracy `majority_label`: `0.7433` vs `0.7433`, delta `0.0` (95% CI
  `[0.0, 0.0]`), corrected/regressed `0/0`
- Flip rate: `0.0533` vs `0.0533`, delta `0.0` (95% CI `[-0.0100, +0.0100]`)
- Brier `0.3650` vs `0.3643`, ECE `0.0689` vs `0.0663`, JSD human
  `0.06985` vs `0.06983`; failures `0` in both
- Latency p50 `83.2` → `332.1 ms`, p95 `92.3` → `375.0 ms`, p99
  `99.5` → `685.2 ms`; wall time `117.5` → `119.4 s`

Canonical predictions are identical between sequential and concurrency 4; only
minor probability/calibration variation appears under concurrent execution.

## Speed: sequential and concurrent load test

Closed-loop test on a fixed 200-request pool from the `standard` plan, 200
requests per concurrency level, 10 warmup requests, persistent HTTP connections,
no retries, timeout 120 s. Raw timings stay local in
`benchmarks/results/h2o-lightning-4b-load/raw-load.jsonl.gz`.

| Concurrency | Requests | Valid | Failures | Wall s | Req/s | Mean ms | p50 ms | p95 ms | p99 ms | Input tokens/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 200 | 200 | 0 | 16.80 | 11.91 | 84.0 | 83.3 | 89.7 | 97.2 | 1758.4 |
| 2 | 200 | 200 | 0 | 17.84 | 11.21 | 177.9 | 177.9 | 190.7 | 198.2 | 1656.0 |
| 4 | 200 | 200 | 0 | 18.06 | 11.07 | 359.5 | 355.8 | 405.7 | 438.6 | 1635.4 |
| 8 | 200 | 200 | 0 | 18.32 | 10.91 | 729.7 | 708.9 | 852.7 | 867.5 | 1611.9 |
| 16 | 200 | 200 | 0 | 18.68 | 10.70 | 1458.4 | 1468.0 | 1604.3 | 1729.7 | 1580.9 |

The GPU execution is about 6.3× faster than the earlier erroneous CPU capture
(`11.91` vs `1.88 req/s` at concurrency 1). Once one request is in flight,
throughput stays near `10.7–11.9 req/s` and per-request latency grows almost
linearly with concurrency (p50 about `0.083 s`, `0.178 s`, `0.356 s`,
`0.709 s`, `1.468 s` for concurrency `1, 2, 4, 8, 16`). There were no failures
or timeouts up to concurrency 16, but concurrency does not increase throughput.

## Result directories

- [`smoke/`](smoke/), [`standard/`](standard/), [`repeat/`](repeat/),
  [`standard-c4/`](standard-c4/): manifest, summary, report, items, predictions
- [`compare-standard-vs-c4/`](compare-standard-vs-c4/): paired comparison JSON
  and report
- [`load/`](load/): load-test `summary.json` and `report.md`
- [`mixed-fixtures.json`](mixed-fixtures.json), [`models.json`](models.json)
