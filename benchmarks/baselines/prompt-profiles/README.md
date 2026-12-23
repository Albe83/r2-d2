# System One prompt-profile A/B evaluation

This directory contains the issue #2 comparison of four prompt profiles on
ChaosNLI through the public R2D2 `POST /v1/systemone` endpoint:

- `r2d2-v1`: unchanged control and default
- `cole-v1`: former `prompt-v1`, derived from Cole McIntosh's renderer
- `colibri-v1`: Colibrì-inspired options-first variant
- `colibri-v2`: Colibrì-inspired instructions-first variant ending in `Answer:`

Renderer sources, exact message formats and adaptations are documented in the
root [`README.md`](../../../README.md#prompt-profiles).

## Capture settings and verification

All runs used the same live Bosgame backend and public service settings:

- Endpoint: `http://127.0.0.1:8082/v1/systemone`
- Model: `qwen4-35b`
- Backend: live Qwen4-35B-A3B `IQ3_XXS` through Envoy/llama.cpp
- `template_version=systemone-choice-v1`, seed `42`
- `backend_build=unknown`, `quantization=IQ3_XXS`
- Sampling: `{"temperature":1.0,"top_k":0,"top_p":1.0,"min_p":0.0,"repeat_penalty":1.0}`
- Git commit: `1b1e253229a1e92f1480d53c0b4b34741afa5ef0`, clean (`git_dirty=false`)

Before **every** suite run, the binary was started with the expected
`R2D2_PROMPT_PROFILE` against a temporary stub backend and probed with the mixed
three-type request; the captured user messages were asserted byte-for-byte
against the selected profile (all three question types). The live server process
was then started with the same env var, its `/proc/<pid>/environ` was checked,
and the suite was captured through R2D2. The `--prompt-profile` flag in
`run.py` was used only as manifest metadata.

Raw captures remain local and ignored by Git under
`benchmarks/results/issue2-<profile>-<suite>/raw.jsonl.gz`; each manifest records
the raw SHA-256 and byte size. Raw captures for mixed-fixture checks are
`benchmarks/results/issue2-<profile>-mixed.json`. Compact results are under
`benchmarks/baselines/prompt-profiles/`.

## Coverage

Every planned request succeeded; all plans had identical UIDs, permutations,
letter maps and repeat counts (`compare.py` plan compatibility passed for all
twelve comparisons).

| Profile | Smoke | Standard | Repeat | Failures | Mixed fixtures (`choice`/`noul`/`score`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `r2d2-v1` | 28/28 | 1,400/1,400 | 600/600 | 0 | 11/11 valid |
| `cole-v1` | 28/28 | 1,400/1,400 | 600/600 | 0 | 11/11 valid |
| `colibri-v1` | 28/28 | 1,400/1,400 | 600/600 | 0 | 11/11 valid |
| `colibri-v2` | 28/28 | 1,400/1,400 | 600/600 | 0 | 11/11 valid |

`colibri-v1` mixed-fixture validation encountered one transient backend 502 on
`choice-first`; the live rerun passed 11/11 without changing any benchmark run.

## Standard suite (300 items, 1,400 requests)

| Profile | Old acc. | Majority acc. | Brier | ECE | JSD human | Flip rate | Pairwise JSD mean / max | Prompt tokens | p50 / p95 / p99 ms | Wall s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- | ---: |
| `r2d2-v1` | 0.6533 | 0.7267 | 0.5826 | 0.2454 | 0.1442 | 0.3633 (109/300) | 0.1415 / 0.9682 | 197,920 | 310.0 / 321.7 / 334.1 | 424.9 |
| `cole-v1` | 0.6267 | 0.6867 | 0.6217 | 0.2535 | 0.1784 | 0.4967 (149/300) | 0.2147 / 0.9918 | 190,920 | 309.0 / 322.9 / 336.1 | 426.8 |
| `colibri-v1` | 0.6767 | 0.7100 | 0.4896 | 0.1587 | 0.1137 | 0.4300 (129/300) | 0.1626 / 0.9915 | 179,720 | 305.9 / 317.8 / 323.3 | 421.4 |
| `colibri-v2` | 0.6733 | 0.7233 | 0.5062 | 0.2065 | 0.1293 | 0.3600 (108/300) | 0.1307 / 0.9851 | 189,520 | 309.8 / 322.5 / 333.1 | 426.4 |

Per-subset standard results (full numbers, confidence metrics and paired
comparisons are in the linked reports below):

| Profile | Subset | Old acc. | Majority acc. | Brier | ECE | JSD human | Flip rate | Pairwise JSD mean |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `r2d2-v1` | snli | 0.6000 | 0.7700 | 0.7431 | 0.3369 | 0.1427 | 0.3400 | 0.1033 |
| `r2d2-v1` | mnli_m | 0.6400 | 0.6300 | 0.5642 | 0.2171 | 0.1648 | 0.4400 | 0.1106 |
| `r2d2-v1` | alphanli | 0.7200 | 0.7800 | 0.4405 | 0.2141 | 0.1251 | 0.3100 | 0.2105 |
| `cole-v1` | snli | 0.6000 | 0.7100 | 0.6604 | 0.2125 | 0.1655 | 0.5600 | 0.1985 |
| `cole-v1` | mnli_m | 0.5400 | 0.5500 | 0.7464 | 0.3116 | 0.2433 | 0.7300 | 0.2850 |
| `cole-v1` | alphanli | 0.7400 | 0.8000 | 0.4582 | 0.2453 | 0.1263 | 0.2000 | 0.1607 |
| `colibri-v1` | snli | 0.6400 | 0.7100 | 0.5519 | 0.2064 | 0.0917 | 0.4200 | 0.1230 |
| `colibri-v1` | mnli_m | 0.6200 | 0.6300 | 0.5508 | 0.1520 | 0.1429 | 0.6000 | 0.1657 |
| `colibri-v1` | alphanli | 0.7700 | 0.7900 | 0.3661 | 0.1504 | 0.1064 | 0.2700 | 0.1990 |
| `colibri-v2` | snli | 0.6100 | 0.8100 | 0.6276 | 0.2819 | 0.1022 | 0.3300 | 0.0826 |
| `colibri-v2` | mnli_m | 0.6200 | 0.5500 | 0.5628 | 0.2197 | 0.1874 | 0.5600 | 0.1742 |
| `colibri-v2` | alphanli | 0.7900 | 0.8100 | 0.3283 | 0.1370 | 0.0982 | 0.1900 | 0.1353 |

## Repeat suite (30 items, 20 repeats each, 600 requests)

| Profile | Old acc. | Majority acc. | Brier | ECE | JSD human | Repeat flip rate | Pairwise JSD mean / max | Prompt tokens | Wall s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `r2d2-v1` | 0.6667 | 0.8000 | 0.5367 | 0.3174 | 0.1087 | 0.1667 (5/30) | 0.0150 / 0.5175 | 81,020 | 168.7 |
| `cole-v1` | 0.6667 | 0.6667 | 0.5999 | 0.2537 | 0.1822 | 0.3000 (9/30) | 0.0295 / 0.6383 | 78,020 | 166.7 |
| `colibri-v1` | 0.6333 | 0.7667 | 0.5375 | 0.1874 | 0.1165 | 0.2667 (8/30) | 0.0261 / 0.6411 | 73,220 | 165.9 |
| `colibri-v2` | 0.7667 | 0.8333 | 0.4582 | 0.2462 | 0.1095 | 0.1333 (4/30) | 0.0127 / 0.4274 | 77,420 | 165.8 |

On the standard repeat-overlap 30 UIDs, flip rates were `0.3000` (`r2d2-v1`),
`0.5000` (`cole-v1`), `0.3667` (`colibri-v1`) and `0.3000` (`colibri-v2`).

## Paired deltas vs `r2d2-v1` (B − A)

Bootstrap intervals are paired 95% percentile intervals by UID
(`5,000` resamples, seed `42`). Full per-subset, failure, token, latency, flag
and position tables are in each comparison report.

| Candidate | Suite | Old acc. delta [95% CI] | Majority delta [95% CI] | Corrected/regressed old | Corrected/regressed majority | Flip delta [95% CI] | Brier delta | ECE delta | JSD human delta | Prompt token delta | p50 / p95 / p99 ms delta |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `cole-v1` | standard | -0.0267 [-0.0867, +0.0300] | -0.0400 [-0.1000, +0.0167] | 35 / 43 | 35 / 47 | +0.1333 [+0.0700, +0.1967] | +0.0391 | +0.0081 | +0.0342 | -3.5% | -1.0 / +1.2 / +2.0 |
| `colibri-v1` | standard | +0.0233 [-0.0333, +0.0800] | -0.0167 [-0.0733, +0.0433] | 43 / 36 | 38 / 43 | +0.0667 [+0.0033, +0.1267] | -0.0930 | -0.0867 | -0.0305 | -9.2% | -4.2 / -3.9 / -10.7 |
| `colibri-v2` | standard | +0.0200 [-0.0300, +0.0667] | -0.0033 [-0.0533, +0.0433] | 31 / 25 | 28 / 29 | -0.0033 [-0.0633, +0.0567] | -0.0764 | -0.0389 | -0.0149 | -4.2% | -0.3 / +0.9 / -1.0 |
| `cole-v1` | repeat | +0.0000 [-0.2000, +0.1667] | -0.1333 [-0.3000, +0.0333] | 4 / 4 | 2 / 6 | +0.1333 [-0.0667, +0.3333] | +0.0633 | -0.0638 | +0.0735 | -3.7% | -6.0 / -1.1 / +2.6 |
| `colibri-v1` | repeat | -0.0333 [-0.2000, +0.1333] | -0.0333 [-0.2000, +0.1333] | 3 / 4 | 3 / 4 | +0.1000 [-0.1333, +0.3333] | +0.0008 | -0.1301 | +0.0078 | -9.6% | -8.8 / -4.1 / -4.3 |
| `colibri-v2` | repeat | +0.1000 [+0.0000, +0.2000] | +0.0333 [-0.0667, +0.1333] | 3 / 0 | 2 / 1 | -0.0333 [-0.1667, +0.1000] | -0.0784 | -0.0712 | +0.0008 | -4.4% | -6.2 / -2.9 / +4.9 |

`colibri-v1` vs `colibri-v2` standard: `colibri-v2` reduced flip rate by
`-0.0700` (95% CI `[-0.1234, -0.0133]`) and pairwise JSD mean by `-0.0319`, at
`+5.5%` prompt tokens relative to `colibri-v1`; `colibri-v1` still had better
Brier/ECE/JSD-to-human calibration.

## Position diagnostics

Winner frequency by displayed position and mean probability of the reference
(`old_label`) answer by displayed position are included for every subset and
overall in each comparison report under
[`comparisons/`](comparisons/). Standard overall winner frequencies
(A / B / C):

- `r2d2-v1`: `0.321 / 0.422 / 0.258` (C is best-positioned for snli/mnli_m)
- `cole-v1`: `0.313 / 0.349 / 0.338` (C wins ~0.50 on snli/mnli_m)
- `colibri-v1`: `0.393 / 0.312 / 0.295`
- `colibri-v2`: `0.334 / 0.417 / 0.249`

The variants change multiple textual elements (instructions, option labels,
ordering cues and final instruction), and position effects differ by subset, so
do not attribute the observed changes solely to instruction position.

## Flags and recommendation

- **`cole-v1`**: significant stability regression vs control on standard
  (flip rate `+0.1333`, 95% CI `[+0.0700, +0.1967]`; MNLI `+0.2900`,
  CI `[+0.2000, +0.3800]`), worse Brier/ECE/JSD-to-human and pairwise JSD, no
  accuracy gain; repeat metrics also point worse. **Do not proceed to full.**
- **`colibri-v1`**: strong calibration improvement (Brier `-0.0930`, ECE
  `-0.0867`, JSD-to-human `-0.0305`), lower prompt tokens (`-9.2%`) and slightly
  lower latency, but a significant standard flip-rate regression (`+0.0667`,
  CI `[+0.0033, +0.1267]`, MNLI `+0.1600`, CI `[+0.0600, +0.2600]`) and higher
  pairwise JSD. Accuracy deltas are uncertain. **Do not proceed to full as-is.**
- **`colibri-v2`**: statistically uncertain accuracy deltas, but improved
  calibration (Brier `-0.0764`, ECE `-0.0389`, JSD-to-human `-0.0149`), lower
  pairwise JSD mean (`-0.0108`), unchanged overall flip rate (`-0.0033`,
  CI `[-0.0633, +0.0567]`), `-4.2%` prompt tokens and effectively unchanged
  latency/wall time; repeat point estimates also improve (flip `-0.0333`, Brier
  `-0.0784`, ECE `-0.0712`). Caveats: MNLI standard flip rate regresses
  (`+0.1200`, CI `[+0.0200, +0.2200]`) while alphaNLI improves (`-0.1200`,
  CI `[-0.2200, -0.0200]`), and accuracy gains are not statistically clear.
  **Recommend only `colibri-v2` for a controlled full validation**, with the
  MNLI/alpha subset tradeoff explicitly monitored. Keep the default unchanged
  as `r2d2-v1`.

## Result directories and links

- Baselines: [`r2d2-v1-standard/`](r2d2-v1-standard/),
  [`cole-v1-standard/`](cole-v1-standard/),
  [`colibri-v1-standard/`](colibri-v1-standard/),
  [`colibri-v2-standard/`](colibri-v2-standard/) (plus `-smoke/` and `-repeat/`
  directories for each profile).
- Mixed-fixture validity: [`mixed-fixtures/`](mixed-fixtures/).
- Paired comparisons: [`comparisons/`](comparisons/), with
  `r2d2-v1-vs-<candidate>-{smoke,standard,repeat}/` and
  `colibri-v1-vs-colibri-v2-{smoke,standard,repeat}/`, each containing
  `comparison.json` and `report.md`.
