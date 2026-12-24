# ChaosNLI System One benchmark

This directory contains a reproducible Python benchmark that sends public
`POST /v1/systemone` requests to R2D2. It does not call llama.cpp or LiteLLM
directly and does not modify the Rust service, prompt, API or existing fixtures.

## Dataset

The benchmark uses ChaosNLI v1.0:

- Upstream: <https://github.com/easonnie/ChaosNLI>
- Paper: <https://arxiv.org/abs/2010.03532>
- Mirror: <https://huggingface.co/datasets/earino/chaosnli>
- Pinned revision and SHA-256 values: [`datasets.lock.json`](datasets.lock.json)

The mirror is distributed under **CC BY-NC 4.0**. Dataset files are downloaded
into the ignored `benchmarks/data/` directory, verified against the pinned
checksums and record counts, and never committed. Raw text and request/response
captures stay out of Git.

`prepare.py` validates:

- SNLI: 1,514 records
- MNLI matched (`mnli_m`): 1,599 records
- αNLI: 1,532 records
- unique `(subset, uid)`
- 100 human votes per item
- `label_count` and `label_dist` lengths, sums and consistency
- finite entropy and valid old/majority labels

## Mapping to a System One request

Each item becomes one `POST /v1/systemone` request with one question named
`decision` of type `choice`. Source text is kept verbatim. Vote counts, labels
and references never appear in the request.

- SNLI / MNLI:
  - state: `Premise: {premise}\nHypothesis: {hypothesis}`
  - instruction: `Given the premise, how does the hypothesis relate to it?`
  - canonical keys: `entailment`, `neutral`, `contradiction`
  - original labels `e`, `n`, `c` map to those keys
- αNLI:
  - state: `First observation: {obs1}\nSecond observation: {obs2}`
  - instruction: `Which hypothesis best explains the transition between the two observations?`
  - canonical keys: `hyp1`, `hyp2`, mapping original labels `1`, `2`

Only complete criterion key/value pairs are permuted. JSON criterion insertion
order is preserved on the wire. Each plan job stores the displayed letter map
(for example `{"A": "neutral", "B": "entailment", "C": "contradiction"}`).
Evaluation always reorders probabilities back to canonical semantic order.
Reported `confidence` is kept separate from max probability.

## Experiment design

- Default seed: `42`
- Selection per subset: sort by SHA-256 of UTF-8 `{seed}:{subset}:{uid}`, take the
  first N items
- Permutations: `itertools.permutations` in canonical order, identity first
- Job list: deterministically shuffled with `random.Random(seed)`
- Sequential HTTP requests, concurrency 1, no automatic benchmark retries
- Repeat suite: 20 identical canonical request bodies per item, same 30 UIDs as
  the first 10 items of each subset in `standard`

| Suite | Items per subset | Planned System One requests |
| --- | ---: | ---: |
| `smoke` | 2 | 28 |
| `standard` | 100 | 1,400 |
| `full` | all | 21,742 |
| `repeat` | first 10 | 600 |

## Running

From the repository root:

```sh
python3 benchmarks/prepare.py
```

Start R2D2 against the live chat backend on the Bosgame (endpoint 8080, R2D2 on
8082), for example:

```sh
R2D2_SERVER_LISTEN=127.0.0.1:8082 \
R2D2_LLAMA_URL=http://127.0.0.1:8080/v1/chat/completions \
R2D2_LLAMA_TIMEOUT=120 \
./target/debug/r2d2
```

Then run and evaluate each suite:

```sh
for suite in smoke standard repeat full; do
  python3 benchmarks/run.py --suite "$suite" --seed 42 \
    --endpoint http://127.0.0.1:8082/v1/systemone --model qwen4-35b \
    --output "benchmarks/results/baseline-$suite"
  python3 benchmarks/evaluate.py --input "benchmarks/results/baseline-$suite"
done
```

Optional metadata flags for `run.py`:

- `--timeout SECONDS` (default 60)
- `--resume` (requires an existing compatible `manifest.json` and matching
  `plan.jsonl`; skips completed job IDs, appends only missing jobs)
- `--backend-build`, `--quantization`, `--sampling` (JSON object); unknown values
  are recorded as `"unknown"`
- `--prompt-profile` (default `r2d2-v1`); free-form profile or service label
  recorded in the manifest and required to match when resuming. For #2 A/B runs
  use the R2D2 profile names (`r2d2-v1`, `cole-v1`, `colibri-v1`, `colibri-v2`)
  and verify the profile actually selected by each running R2D2 instance before
  capturing; historical artifacts named `prompt-v1` correspond to `cole-v1`.
- `--concurrency N` (default `1`); number of concurrent in-flight System One
  requests. With `1` each request is sequential; with higher values results are
  written as jobs complete while `evaluate.py` and `compare.py` index by
  `job_id`.

Each job is written and flushed incrementally. Non-2xx responses, malformed JSON,
timeouts, transport errors and validation failures are preserved in the raw
capture and recorded in `predictions.jsonl`; completed failed jobs are not retried
on resume. `evaluate.py` is fully offline and needs only the saved directory.

## Output files

- `manifest.json`: schema version, run ID, UTC timestamps, git SHA/dirty flag,
  pinned dataset revision/hashes, suite, seed, sanitized endpoint, model,
  template version, prompt profile, timeout, planned count, plan SHA-256,
  metadata fields, raw capture location/size/SHA-256 and predictions file
  SHA-256.
- `plan.jsonl`: shuffled scheduled jobs with stable `job_id`, `subset`, `uid`,
  `selection_rank`, permutation/repeat index, ordered keys, letter map and
  reference fields (`old_label`, `majority_label`, `label_count`, `label_dist`,
  `entropy`, `human_tie`).
- `raw.jsonl.gz`: exact request and response bodies as base64, job ID, timestamp,
  monotonic elapsed ms, HTTP status and error details (including timeouts).
  Multiple gzip members are appended so partial runs remain readable.
- `predictions.jsonl`: one compact text-free row per planned job, including
  missing/failed jobs, with identifying fields, reference, semantic choice,
  canonical-order probabilities, reported confidence, max probability, usage,
  latency, HTTP status and validation result.
- `items.jsonl`: per item canonical winner, winners by order (or by repeat),
  win counts, mean/population stddev/min/max per semantic option, winner change,
  pairwise JSD mean/max, worst pair of orders (or repeats), and `complete` flag.
- `summary.json`: machine-readable per-subset and overall aggregates.
- `report.md`: concise tables, including the 20 most unstable UIDs and highest
  confidence canonical errors.

`benchmarks/data/` and `benchmarks/results/` are ignored. Compact baseline
outputs for review are copied under `benchmarks/baselines/<run-id>/` without raw
captures; their manifest records the local raw capture path/hash.

## Comparing two runs (A/B)

`compare.py` compares two saved runs offline. It requires identical UIDs, orders,
letter maps and repeat counts, then reports paired changes from A to B by subset
and overall: original and majority accuracy with corrected/regressed counts,
flip rate, pairwise JSD, JSD to human votes, Brier, ECE, failures, prompt tokens,
latency percentiles, wall time and repeat-overlap stability. Paired 95% bootstrap
intervals by UID are included for accuracy and flip-rate deltas, and regressions
or uncertain intervals are flagged. It never sends requests.

```sh
python3 benchmarks/compare.py \
  --a benchmarks/results/baseline-standard \
  --b benchmarks/results/cole-v1-standard \
  --output benchmarks/results/comparison-standard
```

The output directory receives `comparison.json` and `report.md`.

## Sequential and concurrent latency load test

`loadtest.py` measures closed-loop latency and throughput on a deterministic
pool of `standard` requests, first one at a time and then at increasing
concurrency. It has no automatic retries, writes raw per-request timings locally
and produces `summary.json` and `report.md`:

```sh
python3 benchmarks/loadtest.py \
  --endpoint http://127.0.0.1:8083/v1/systemone \
  --model h2o-lightning-4b \
  --service-label h2o-lightning-4b \
  --output benchmarks/results/load-h2o-lightning-4b \
  --concurrency 1,2,4,8,16
```

## Metrics and tie handling

- JSD divergence in bits, base 2, no square root; zero terms contribute zero;
  identical distributions give 0, disjoint point masses give 1.
- Canonical metrics use each item's identity-order request. `all_orders` (and
  `all_repeats`) metrics use complete groups only and weight each source item
  equally. Mean probability vector argmax is an offline experiment on complete
  groups; ties resolve to the first key in canonical order and are counted.
- Human tied votes are flagged in references and items; majority-label accuracy
  is reported both for all items and excluding tied human votes.
- Accuracy is reported separately against `old_label` and `majority_label`.
- Against `old_label`: multiclass Brier sum over classes, natural-log loss
  (probability floored at `1e-15`), and ECE over 10 equal-width bins on max
  probability with `1` included in the final bin; bins include count, mean
  predicted probability and empirical accuracy.
- Order sensitivity: flip rate over complete groups, fraction of disagreeing
  unordered pairs, pairwise JSD mean/max, winner frequency by displayed position
  and mean probability assigned to `old_label` by its displayed position.
- `standard` and `full` summaries include `repeat_overlap` order-sensitivity
  metrics on the same 30 UIDs used by `repeat`; `repeat` summaries include
  `repeat_noise` metrics separately.
- Latency percentiles are computed over successful (`ok`) predictions using
  linear interpolation; token totals come from reported usage only (no inferred
  backend retries). Wall time is computed from captured intervals.

## Tests

Offline unit tests use synthetic cases and require no model or dataset download:

```sh
python3 -m unittest discover -s benchmarks/tests -v
```
