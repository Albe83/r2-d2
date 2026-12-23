# Static decision tests

Each [case](cases) contains three JSON objects. The filename stem is the case ID. The original case, `incident`, uses the three separate files in [examples](../examples) to keep the public OpenAPI example in sync.

| Object | Use |
| --- | --- |
| `request` | Send this object alone to POST /v1/systemone. Preserve the order of choice keys. |
| `observations` | Supply one synthetic client result per question ID. These are extracted probabilities, not llama.cpp HTTP responses. |
| `response` | Compare the HTTP 200 JSON body with this fixed result. Never derive it from the Rust implementation. |

## Coverage

| Case | What it catches |
| --- | --- |
| incident | Three types in one request. The sampled routing letter differs from the winner. |
| noul-no, noul-balanced, noul-yes | Return P(Yes) even when No wins. Preserve 0.5 and 1. |
| choice-first, choice-last | The same semantic winner moves between A and B. Preserve null descriptions and match candidates by label. |
| choice-26 | Reach Z and use all 26 probabilities for confidence. |
| score-two | A fractional expected value on a two-level scale. |
| score-uniform | Four equal probabilities give confidence zero and score 1.5. |
| score-ten | The highest index is 9. Preserve zero probabilities. |
| mixed-unicode | Two independent binary questions, punctuation in IDs, UTF-8, escaped text and usage totals. |

## Use at each stage

1. **Today** — Run the [offline checks](../api/README.md#run-the-contract-checks-from-the-repository-root). They validate the fixtures and recompute the expected results independently.
2. **Rust evaluator** — Pass each question and observation to the evaluator. Compare with the matching answer by ID. The two choice permutations use deliberately swapped synthetic probabilities.
3. **HTTP handler** — Supply the observations through a test double. If using a local HTTP stub, translate them into the verified llama.cpp format first. Assert one call per question and HTTP 200. Save just the response bodies as `<case-id>.json` in one directory, including `incident.json`.
4. **Live model** — Reuse the requests. Check structure, answer keys and mathematical invariants against the actual observations. Synthetic token counts and probabilities only apply to the controlled run.

Compare all saved responses from step 3 with the fixed expectations from the repository root:

```sh
.venv/bin/python tests/check_contracts.py --actual /tmp/r2d2-responses
```

The checker validates each response against OpenAPI, requires the same keys, ignores JSON object order and accepts absolute numeric differences up to 1e-6. A missing file fails the run. The checker does not start a server or send requests.

## Current HTTP stub

After installing the [contract check dependencies](../api/README.md#run-the-contract-checks-from-the-repository-root), run the following from the repository root.

```sh
cargo build --locked
.venv/bin/python tests/check_http.py
```

The test starts the debug executable on a temporary loopback port and stops it after the checks. It submits the 11 requests and validates fixed responses and HTTP errors against OpenAPI. The scored fixture responses apply only when the evaluator is connected.
