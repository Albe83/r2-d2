# Order sensitivity and probability calibration in R2D2

Technical report · 23 December 2026 · ChaosNLI v1.0 · `r2d2-v1` · [Italian overview](chaosnli-baseline-full.it.md)

**Evaluation question.** Can a single call to a chat model support a stable categorical decision with an interpretable probability? We evaluated R2D2 on 4,645 English inference problems. The 21,742 predictions cover every ordering of each problem's alternatives.

**Main finding.** In 36.10% of problems, at least one ordering changed the winning alternative. Two interventions address different failure modes. Averaging the original and reversed orders increased agreement with the human majority by 4.99 percentage points. A single-call correction reduced calibration error substantially, yet 31.99% of held-out problems still changed winner across orders.

The service produced the baseline probabilities. All interventions below reuse those probabilities offline. The experiment covers `choice` with two or three options. It gives no direct evidence for `score`, `noul`, larger choice sets or production routing.

## 1. Data and measurement unit

[ChaosNLI](https://github.com/easonnie/ChaosNLI) provides 100 new judgments per item alongside the original annotation. See [Nie et al., EMNLP 2020](https://arxiv.org/abs/2010.03532). An item is the pair `(subset, uid)`. A request presents one permutation of one item.

| Subset | Canonical alternatives | Items | Orders per item | Valid requests |
|---|---|---:|---:|---:|
| SNLI | entailment, neutral, contradiction | 1,514 | 6 | 9,084 |
| MNLI matched | entailment, neutral, contradiction | 1,599 | 6 | 9,594 |
| αNLI | hypothesis 1, hypothesis 2 | 1,532 | 2 | 3,064 |
| Total | | **4,645** | | **21,742** |

The benchmark assigns A, B and C in display order. Moving an option also changes its letter. The measured effect therefore combines prompt position, label identity and any interaction with the content. The design cannot separate those causes.

The unit of analysis is the item. We give each item equal weight. Pooling requests would give a ternary item three times the influence of a binary item. The results labeled *canonical* use only the original order. They describe a particular assignment of labels to meanings.

### Three reference targets

For item $i$, let $y_i$ denote the original label, $h_i$ the supplied majority label and $q_i$ the vector of vote fractions. They answer different questions.

- **Original agreement** measures reproduction of `old_label`. This is the target for Brier score, negative log likelihood (NLL) and calibration.
- **Majority agreement** measures reproduction of `majority_label`. We retain the supplied label on the 36 tied items for consistency with the benchmark. Removing ties changes canonical agreement from 73.46% to 73.79%.
- **Distributional agreement** compares the prediction to `label_dist` via Jensen–Shannon divergence (JSD). The votes estimate how people answered. Human disagreement can reflect ambiguity.

### Inference path

The benchmark sent one question at a time to R2D2 via `POST /v1/systemone`. R2D2 used the llama.cpp chat route on the Bosgame with `qwen4-35b`, IQ3_XXS, reasoning disabled and a one-token output budget. The generation settings were temperature 1, top-k 0, top-p 1, min-p 0 and repeat penalty 1.

Let $j$ index a semantic alternative and let $\pi(j)$ be its displayed position. For each permutation, R2D2 reads the first-position log probability $\ell_{i\pi j}$ of the corresponding letter. The service requires every expected letter and renormalizes over that set.

$$
p_{i\pi j}=\frac{\exp(\ell_{i\pi j}-m)}{\sum_k\exp(\ell_{i\pi k}-m)},
\qquad m=\max_k\ell_{i\pi k},\qquad
w_{i\pi}=\arg\max_j p_{i\pi j}.
$$

The result is a distribution conditional on the allowed labels. It discards the absolute probability mass outside the label set. The decision uses the maximum of the distribution, independently of the sampled letter. Every comparison below uses semantic keys.

**Example.** In αNLI item `eb486115-9f35-4537-a5bb-e5bec2a043bd-1`, 98 of 100 votes favored hypothesis 1. The model assigned 98.76% to hypothesis 2 in the original order and 99.04% to hypothesis 1 after reversal. B won both times.

## 2. Baseline observations

For $K_i$ options let $M_i=K_i!$ be the number of orders. The flip indicator records any change. Pairwise disagreement measures the probability that two distinct orders drawn uniformly yield different winners.

$$
F_i=\mathbf{1}\{ |\{w_{i\pi}\}_{\pi}|>1\},\qquad
D_i=\frac{2}{M_i(M_i-1)}\sum_{\pi<\rho}\mathbf{1}\{w_{i\pi}\ne w_{i\rho}\}.
$$

We also average JSD over the same unordered pairs. For $m=(p+q)/2$, we use $[D_{KL}(p\Vert m)+D_{KL}(q\Vert m)]/2$ in bits, with zero terms omitted. This is the divergence itself. Its square root would give a different statistic.

| Subset | Original agreement | Majority agreement | Items with a flip | Flip rate | Pair disagreement | Pair JSD, bits |
|---|---:|---:|---:|---:|---:|---:|
| SNLI | 67.77% | 78.40% | 532 | 35.14% | 16.51% | 0.1043 |
| MNLI matched | 62.16% | 61.10% | 741 | 46.34% | 21.99% | 0.1239 |
| αNLI | 79.18% | 81.46% | 404 | 26.37% | 26.37% | 0.1753 |
| All | **69.60%** | **73.46%** | **1,677** | **36.10%** | **21.65%** | **0.1345** |

MNLI has the highest any-flip rate. αNLI has the highest pairwise disagreement. With two options, each item has one pair. With three options, one outlying order suffices for a flip even when the other five agree.

### Position and repeatability

| Subset | A wins | B wins | C wins | Mean probability of original label at A / B / C |
|---|---:|---:|---:|---:|
| SNLI | 26.55% | 34.84% | 38.61% | 56.86% / 68.04% / 74.70% |
| MNLI matched | 26.38% | 33.90% | 39.72% | 50.55% / 60.22% / 69.50% |
| αNLI | 39.16% | 60.84% | — | 67.01% / 87.59% / — |

Every option occupies each available position equally often. The imbalance therefore persists after balancing the frequency of each semantic option by position.

On the same 30 UIDs, the [repeat control](../benchmarks/baselines/baseline-repeat/report.md) saw one item change winner over 20 identical requests. The full run saw nine change under permutation. Mean pairwise JSD was 0.0012 versus 0.1089 bits. The small control and different numbers of observations limit the comparison.

### Probability quality

Let $v_i$ be the probability vector under evaluation, $s_i=\max_j v_{ij}$ and $a_i=\mathbf{1}\{\arg\max_j v_{ij}=y_i\}$. The API's `confidence` is $(K_i s_i-1)/(K_i-1)$. Calibration uses the **peak** $s_i$. For a binary distribution of 0.9 and 0.1, the API reports 0.8.

$$
\mathrm{Brier}=\frac1N\sum_i\sum_j(v_{ij}-\mathbf{1}\{j=y_i\})^2,\qquad
\mathrm{NLL}=-\frac1N\sum_i\ln v_{i,y_i}.
$$

Brier sums across classes without dividing by the number of classes. NLL uses natural logs. Expected calibration error (ECE) uses ten equal-width bins of peak probability, including 1 in the final bin.

$$
\mathrm{ECE}_{10}=\sum_{b:|B_b|>0}\frac{|B_b|}{N}
\left|\overline{s}_{B_b}-\overline{a}_{B_b}\right|.
$$

The canonical mean peak was 90.46%. Of 1,975 items with a peak of at least 99%, 1,630 matched the original label and 1,768 matched the majority. **317 of those 1,975 items changed winner under permutation.** A high peak alone cannot establish invariance.

## 3. Offline experiment A — averaging predictions across orders

We align probabilities by semantic key, average the vectors and take one argmax per item. For canonical order $c$ and its reversal $r$, the two-order estimate is $(p_{ic}+p_{ir})/2$. The full estimate uses all $M_i$ orders.

| Strategy | Public requests represented | Original | Majority | Brier ↓ | NLL ↓ | JSD to votes ↓ | ECE ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Canonical | 4,645 | 69.60% | 73.46% | 0.5005 | 1.1968 | 0.1408 | 0.2097 |
| Canonical + reverse | 9,290 | 71.47% | 78.45% | 0.4398 | 0.9075 | 0.0985 | 0.1401 |
| All orders | 21,742 | 71.71% | 78.71% | 0.4298 | 0.8375 | 0.0913 | 0.1294 |

The published [full report](../benchmarks/baselines/baseline-full/report.md) also scores each order individually before averaging accuracies. That gives 75.04% majority agreement. Averaging the probabilities first gives 78.71%. Argmax and averaging do not commute.

| Paired contrast, majority agreement | Newly agree | Newly disagree | Net change, pp | 95% interval, pp |
|---|---:|---:|---:|---:|
| Reverse pair vs canonical | 421 | 189 | +4.99 | [+3.94, +6.03] |
| All orders vs reverse pair | 99 | 87 | +0.26 | [−0.30, +0.84] |

The second contrast gives limited evidence of an incremental gain. It does not establish equivalence. With binary choices, both strategies use the exact same pair. With three choices, reversing fixes the middle position. Averaging all orders is invariant by construction, so its zero flip rate says nothing about robustness of the underlying model.

The measured sequential baseline run took 6,574.7 seconds. Request latency was 308.6 ms at p50, 321.0 ms at p95 and 331.2 ms at p99. Reported usage totaled 3,085,412 input and 21,742 output tokens. The public request count does not reveal internal retries. Multi-request decision latency was not measured.

## 4. Offline experiment B — correcting one probability vector

**Split.** We fitted parameters on 300 UIDs, the first 100 per subset by `selection_rank` with seed 42. The ranks come from the SHA-256 ordering of `{seed}:{subset}:{uid}`. These UIDs match the standard suite. All probabilities came from the full run. Each item's orders stayed together. The remaining 4,345 UIDs form the evaluation partition.

### Estimator

We model centered log probabilities with an item-specific semantic term, an additive offset for the displayed position and a residual interaction.

$$
z_{i\pi j}=\ln p_{i\pi j}-\frac{1}{K_i}\sum_k\ln p_{i\pi k}
= u_{ij}+b_{K_i,\pi(j)}+\epsilon_{i\pi j}.
$$

We constrain each item's semantic terms and each arity's offsets to sum to zero. For each arity $K$, let $S_K$ be its fitting items. Average the centered log probabilities of the options occupying position $a$.

$$
\widehat b_{K,a}=\frac{1}{|S_K|K!}\sum_{i\in S_K}\sum_\pi z_{i\pi,\pi^{-1}(a)}.
$$

Under complete permutation balance, each semantic term appears equally often in each position and the centered semantic terms cancel. The estimate still includes any systematic interaction that survives averaging. It combines letter and position effects. It requires no target labels. The temperature fit below does use original labels.

| Options | Fitting items | A | B | C |
|---|---:|---:|---:|---:|
| 2 | 100 | −0.998048 | +0.998048 | — |
| 3 | 200 | −0.662004 | +0.680388 | −0.018384 |

These are mean centered log probabilities, in natural log units. C wins most often on ternary items, while B has the largest estimated offset. The first statistic counts wins across the full dataset. The second weights the magnitude of log-probability differences, including losses, on the fitting subset.

For one call we transform its probability vector using

$$
\widetilde p_{i\pi}=\operatorname{softmax}\left(
\frac{\ln p_{i\pi}-\widehat b_{K_i,\pi}}{T}\right),
\qquad (\widehat b_{K_i,\pi})_j=\widehat b_{K_i,\pi(j)}.
$$

We fit a single positive $T$ across all three subsets by minimizing canonical NLL on the fitting partition over $[0.1,20]$. With offsets set to zero, $T=4.35891$. With estimated offsets, $T=3.77034$. This is post-processing. It leaves the backend sampling temperature at 1.

For any pair $j,k$, the adjusted log odds equal the original log odds minus the offset difference, all divided by $T$. A positive temperature alone preserves every ranking. Only the offset can change a winner here.

### Held-out results

The table uses only the 4,345 evaluation items. Accuracy and probability metrics use the canonical order, with its reversal added for the last row. To measure flips, we independently apply each strategy from every available starting order.

| Strategy | Original | Majority | Flip | Brier ↓ | NLL ↓ | JSD to votes ↓ | ECE ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unchanged | 70.06% | 73.72% | 35.83% | 0.4943 | 1.1814 | 0.1403 | 0.2064 |
| Temperature | 70.06% | 73.72% | 35.83% | 0.4095 | 0.6727 | 0.0749 | 0.0330 |
| Offset | 70.82% | 76.39% | 31.99% | 0.4663 | 1.0737 | 0.1250 | 0.1933 |
| Offset + temperature | 70.82% | 76.39% | 31.99% | 0.3953 | 0.6538 | 0.0685 | 0.0235 |
| Reverse pair, uncalibrated | 71.60% | 78.50% | 9.04% | 0.4362 | 0.8961 | 0.0985 | 0.1373 |

For a binary item, a reverse pair always includes both orders. That forces agreement across starting orders. For ternary items there are three distinct reverse pairs. The 9.04% figure measures how often those pairs disagree across the pooled sample, including the forced binary agreements.

| Offset + temperature vs unchanged | Change, pp | Paired 95% interval, pp |
|---|---:|---:|
| Original agreement | +0.76 | [−0.18, +1.68] |
| Majority agreement | +2.67 | [+1.79, +3.57] |
| Flip rate | −3.84 | [−4.93, −2.76] |

The interval for original agreement includes zero. A claim of general accuracy improvement would overstate the evidence. Majority agreement improved on 262 items and regressed on 146. Of the 4,345 evaluation items, 378 became stable and 211 became unstable.

### Where the aggregate hides differences

| Subset | Items | Original, before → after | Majority, before → after | Flip, before → after | ECE, before → after |
|---|---:|---:|---:|---:|---:|
| SNLI | 1,414 | 68.74 → 70.86% | 78.78 → 80.98% | 34.94 → 31.61% | 0.2361 → 0.0360 |
| MNLI matched | 1,499 | 62.11 → 61.84% | 61.04 → 66.24% | 46.43 → 46.10% | 0.2425 → 0.0366 |
| αNLI | 1,432 | 79.68 → 80.17% | 81.98 → 82.47% | 25.63 → 17.60% | 0.1429 → 0.0285 |

On MNLI, the combined correction increases majority agreement by about 5.2 points while original agreement falls slightly. Nearly half the items remain sensitive to order. The estimated offsets transfer unevenly across tasks.

The pooled ECE after correction rises from 0.0235 with 10 bins to 0.0250 with 20 bins. Pooling can hide subgroup errors of opposite sign. ECE describes average calibration at a specific binning and reference. It gives no individual guarantee of correctness.

## 5. Inference limits and next test

The intervals above are paired percentile bootstrap intervals. We resampled item-level differences with replacement 3,000 times, preserving all orders within each item. We used one NumPy random generator seeded with 42 and the contrast order in the appendix. Units are percentage points (pp). Different resample draws can shift the last decimals. The intervals condition on the fitted parameters, assume independent items and omit fitting uncertainty and multiple-comparison adjustments.

The split protects against direct parameter fitting on evaluation items. The full baseline had already been inspected when we designed the analysis. Treat the results as exploratory. The Python script reproduces the saved predictions' statistics. The [manifest](../benchmarks/baselines/baseline-full/manifest.json) records an unknown backend build and local changes at run time, so exact regeneration of the original probabilities remains uncertain.

**Decision.** Keep the deployed prompt unchanged during the [four-profile comparison](https://github.com/Albe83/r2-d2/issues/2#issuecomment-8006900887). Compare unadjusted predictions first. If testing calibration, refit on the same designated fitting UIDs for each profile and report both label targets. A separate experiment must vary label and position independently to identify their effects. Reserve fresh, domain-relevant data for confirmation before setting an automation threshold.

## Appendix — reproduce the analysis

[Archived inputs](https://github.com/Albe83/r2-d2/tree/6b304a6e7d052d15da766558ecc10f1303b60682/benchmarks/baselines/baseline-full) · [Benchmark implementation](../benchmarks/README.md) · [Original run notes](https://github.com/Albe83/r2-d2/issues/1#issuecomment-8007918014)

The block below reads only the committed predictions and manifest. It verifies the uncompressed SHA-256 and reconstructs the groups in file order. It needs no model, HTTP service or raw prompts. Run from the repository root with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0, with assertions enabled.

```bash
sed -n '/^```python$/,/^```$/p' docs/chaosnli-baseline-full.en.md | sed '1d;$d' | python3
```

<details>
<summary>Python analysis</summary>

```python
import gzip, hashlib, json
from itertools import permutations, combinations
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import softmax, rel_entr

root = Path("benchmarks/baselines/baseline-full")
raw = gzip.decompress((root / "predictions.jsonl.gz").read_bytes())
meta = json.loads((root / "manifest.json").read_text())
assert hashlib.sha256(raw).hexdigest() == meta["predictions_file"]["sha256"]
groups = defaultdict(dict)
for line in raw.splitlines():
    r = json.loads(line)
    g = groups[r["subset"], r["uid"]]
    order = tuple(r["ordered_keys"])
    assert order not in g and r["validation_result"] == "ok"
    g[order] = r
assert len(groups) == 4645 and sum(map(len, groups.values())) == 21742

# One row per order. Columns are always semantic keys in canonical order.
rows = []
for (subset, uid), g in groups.items():
    ref = next(iter(g.values()))["reference"]
    keys = tuple(ref["canonical_keys"])
    orders = list(permutations(keys))
    assert set(orders) == set(g) and g[keys]["permutation_index"] == 0
    assert all(r["reference"] == ref for r in g.values())
    p = np.array([[g[o]["probabilities"][k] for k in keys] for o in orders])
    assert np.all(p > 0) and np.allclose(p.sum(1), 1, atol=1e-6, rtol=0)
    assert all(keys[i] == g[o]["semantic_choice"] for i, o in zip(p.argmax(1), orders))
    pos = np.array([[o.index(k) for k in keys] for o in orders])
    y, h = (keys.index(ref[k]) for k in ("old_label", "majority_label"))
    q = np.array([ref["label_dist"][k] for k in keys])
    rows.append((p, pos, y, h, q, subset, g[keys]["selection_rank"]))

def js(p, q):
    m = (p + q) / 2
    return (rel_entr(p, m) + rel_entr(q, m)).sum(-1) / (2*np.log(2))

def ece(a, bins):
    ix = np.minimum((bins*a[:, 2]).astype(int), bins-1)
    return abs(np.bincount(ix, weights=a[:, 2]-a[:, 0])).sum()/len(a)

def measure(data, mode, bias=None, temp=1):
    stats = []
    for p, pos, y, h, q, _, _ in data:
        if bias is not None:
            p = softmax((np.log(p) - bias[p.shape[1]][pos])/temp, axis=1)
        if mode == "reverse":
            # Match each order to the one with every displayed position reversed.
            lookup = {tuple(o): i for i, o in enumerate(pos)}
            opposite = [lookup[tuple(len(o)-1-o)] for o in pos]
            p = (p + p[opposite])/2
        if mode == "all":
            p = np.broadcast_to(p.mean(0), p.shape)
        v = p[0]
        w = v.argmax()
        stats.append([w == y, w == h, v.max(), 1+v@v-2*v[y], -np.log(v[y]),
                      js(v, q), np.any(p.argmax(1) != w)])
    a = np.array(stats, dtype=float)
    print(mode, len(a), "old majority peak Brier NLL JSD flip ECE(10,20)",
          np.round(np.r_[a.mean(0), ece(a,10), ece(a,20)], 6))
    return a

one = measure(rows, "one")
rev = measure(rows, "reverse")
allp = measure(rows, "all")
print("High peak, flips, majority agreement, original agreement")
sel = one[one[:,2] >= .99]
print(len(sel), sel[:,[6,1,0]].sum(0))
for s in ("snli", "mnli_m", "alphanli"):
    p = np.stack([r[0] for r in rows if r[5] == s])
    i, j = np.array(list(combinations(range(p.shape[1]), 2))).T
    print(s, "pair disagreement and JSD",
          (p[:,i].argmax(2) != p[:,j].argmax(2)).mean(), js(p[:,i], p[:,j]).mean())

fit = [r for r in rows if r[-1] < 100]
test = [r for r in rows if r[-1] >= 100]
assert len(fit) == 300 and len(test) == 4345
zero = {n: np.zeros(n) for n in (2, 3)}
bias = {}
for n in (2, 3):
    centered = []
    for p, pos, *_ in fit:
        if p.shape[1] == n:
            z = np.take_along_axis(np.log(p), pos.argsort(1), axis=1)
            centered.extend(z - z.mean(1, keepdims=True))
    bias[n] = np.mean(centered, axis=0)

def temperature(b):
    def loss(t):
        return np.mean([-np.log(softmax((np.log(p[0])-b[len(p[0])])/t)[y])
                        for p, _, y, *_ in fit])
    return minimize_scalar(loss, bounds=(.1, 20), method="bounded").x

t0, t1 = temperature(zero), temperature(bias)
print("Bias, T alone, T after offset", bias, t0, t1)
base = measure(test, "one")
measure(test, "T", zero, t0)
measure(test, "offset", bias)
adj = measure(test, "offset + T", bias, t1)
measure(test, "reverse")
for s in ("snli", "mnli_m", "alphanli"):
    mask = [r[5] == s for r in test]
    for a in (base[mask], adj[mask]):
        print(s, len(a), a.mean(0), ece(a, 10))

rng = np.random.default_rng(42)
def paired(a, b, j):
    d = b[:,j] - a[:,j]
    estimates = [rng.choice(d, len(d)).mean() for _ in range(3000)]
    print(j, "positive, negative, delta and 95% CI in pp",
          (d>0).sum(), (d<0).sum(), 100*d.mean(), 100*np.percentile(estimates,[2.5,97.5]))

paired(one, rev, 1)
paired(rev, allp, 1)
for j in (0, 1, 6):
    paired(base, adj, j)
```

</details>
