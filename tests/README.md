# Testing R2D2

## Rust unit tests

Run the unit tests from the repository root without starting any servers. No Python environment or model is required.

```sh
cargo test --locked -- --skip loopback_
```

Use `cargo test --locked decision::tests` to focus on scoring. Replace `decision` with `prompt`, `llama`, `systemone` or `http` to select another module. The tests live beside the code under `#[cfg(test)]`.

Run `cargo test --locked` to include the Rust HTTP validation test. Its `loopback_` prefix marks a test that opens a temporary local socket. The separate [full HTTP test](#full-http-test-with-the-mock) exercises the real request loop against the Python backend.

## Static decision tests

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

## Local llama.cpp mock

Use the [contract check dependencies](../api/README.md#run-the-contract-checks-from-the-repository-root). From the repository root, start the mock independently of R2D2.

```sh
.venv/bin/python tests/llama_mock.py --port 8081
```

In a second terminal, check readiness and replay a single question.

```sh
curl -fsS http://127.0.0.1:8081/health
.venv/bin/python tests/llama_mock.py --print-request incident/routing |
  curl -fsS -H 'Content-Type: application/json' --data-binary @- http://127.0.0.1:8081/v1/chat/completions
```

The mock uses the [chat probe](../api/llama-cpp.yaml) and the existing observation files. It builds an independent index of the exact user messages expected from [prompt.rs](../src/prompt.rs) with the default `r2d2-v1` profile. Send the message as the single `user` message content ending in `Answer:`, without a chat template or trailing newline. The case name is a CLI convenience. The HTTP client sends no test ID.

- The 11 cases contain 15 distinct prompts. Requests are repeatable in any order. Unknown prompts, incorrect grammars and mismatched `top_logprobs` budgets return 422.
- Expect one choice with `message.content` and `logprobs.content[0].top_logprobs`. Read candidates by token. For `incident/routing`, the sampled content is B but the highest log probability belongs to A. Candidate order is A, C, B.
- The mock has no model, tokenizer or cache. Token counts are synthetic. Confirm the final wire format and model-specific chat template with a live server during end-to-end testing.

Run the standalone mock checks on an ephemeral port. No manual server startup is required.

```sh
.venv/bin/python tests/check_llama_mock.py
```

## Full HTTP test with the mock

After installing the [contract check dependencies](../api/README.md#run-the-contract-checks-from-the-repository-root), run the following from the repository root.

```sh
cargo build --locked
.venv/bin/python tests/check_http.py
```

The test starts the mock and debug executable on temporary loopback ports. It compares all 11 responses with the scored fixtures and validates them against OpenAPI. It also checks client errors and the 502 returned for a rejected backend prompt. Both servers stop after the checks.
