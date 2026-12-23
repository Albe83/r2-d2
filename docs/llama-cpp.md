# Verify the llama.cpp chat probability readout

The integration test must show that R2D2 can recover a probability for **every** allowed label from the running Qwen4-35B build through the OpenAI-compatible chat route. Use the same weights and template as the deployment. Record the server revision, GGUF, tokenizer, template and sampling settings with the result.

## Prompt for the routing fixture

Use this text as the user message. The server applies the model chat template. Disable reasoning so the first assistant token is the answer.

```text
Select one option. Reply with its letter only.

State:
The production Kubernetes cluster is unreachable.

Question:
Which team should handle the incident?

Options:
A. sre - Infrastructure and reliability
B. developer - Application development
C. helpdesk - End user support

Answer:
```

Putting the state first gives all questions a common prefix. Keep the instructions and state byte-identical across calls. Measure the actual reused prefix before assuming any cache savings.

## Probe the endpoint

Send `POST /v1/chat/completions` with the message above as the single `user` message. The contract is in [api/llama-cpp.yaml](../api/llama-cpp.yaml).

```json
{
  "model": "r2d2",
  "messages": [{"role": "user", "content": "<message above>"}],
  "stream": false,
  "max_tokens": 1,
  "reasoning_effort": "none",
  "grammar": "root ::= [ABC]",
  "logprobs": true,
  "top_logprobs": 100,
  "temperature": 1.0,
  "top_k": 0,
  "top_p": 1.0,
  "min_p": 0.0,
  "repeat_penalty": 1.0
}
```

Inspect the first position in `choices[0].logprobs.content`. Use neutral sampling settings and grammar; check the effective sampler configuration for inherited filters or penalties.

## Acceptance checks

1. Confirm each exact label is one token at the answer position. Check token IDs and decoded bytes. A leading space can change the token.
2. Run the two-, three-, four- and 26-label questions from the [request](../examples/request.json) and fixtures. Verify a single output position and one candidate per label. Discard the sampled letter.
3. `grammar` constrains sampling, but `top_logprobs` reports candidates from the unrestricted vocabulary. A label can fall outside the first 100 candidates. Collect every label first; never treat a missing candidate as zero.
4. For log probabilities subtract the maximum log probability among the labels, exponentiate and divide by the sum. Do not apply softmax to probabilities.
5. Save the actual response shape and usage counters. Check template and sampler differences before attributing a discrepancy to the model.

## Live result (2026-12-23)

Tested directly against a live local `qwen4-35b` endpoint.

- The gateway exposes `GET /health`, `GET /v1/models` and `POST /v1/chat/completions`. The native `/completion` route is not part of the integration.
- `/v1/models` reports `qwen4-35b`, GGUF `IQ3_XXS` and multimodal capabilities. The exact server revision and template were not exposed through the gateway.
- With default reasoning settings, the first generated token is placed in `reasoning_content`. `reasoning_effort: "none"` moves the answer token into `content`; `chat_template_kwargs.enable_thinking=false` conflicts with the default `reasoning_effort=high` and returns 500.
- `grammar` constrains sampling, but `top_logprobs` still reports the unrestricted vocabulary distribution. On a 26-label question, `top_logprobs=100` omitted `G`, `L`, `U`, `Y`; `top_logprobs=200` omitted `G`; `top_logprobs=500` and `1000` included every label. R2D2 starts with `max(100, 20 × labels)` (520 for 26 labels), retries with a larger budget if a label is missing up to 4096, and never treats a missing label as zero.
- R2D2 sends the configured model, reasoning effort and sampling values (`temperature`, `top_k`, `top_p`, `min_p`, `repeat_penalty`). In tests, changing sampling settings on the chat route did not change the returned log probabilities.
- R2D2 answered `examples/request.json` and all 11 fixture requests with HTTP 200 in under a second each. For example, `incident` returned probabilities `sre≈0.9996`, `noul≈0.9983` and severity `≈3.0`, with 231 input and 3 output tokens. Repeating the incident request with non-default sampling and model overrides returned HTTP 200 with the same decision invariants.
- Still open: the LiteLLM path and the exact server/template revision used by the deployment.

## Measurements after the first working request

- Count prompt tokens actually evaluated for three separate questions over a shared state. Compare cold and warm runs with the same question order.
- Permute choice labels while preserving their descriptions. Compare the winning semantic key and probability spread. A stable letter with a changing semantic key suggests label bias.
- On a shared host compare chat inter-token latency and prompt reuse with and without decision traffic. A one-token answer can still require an expensive prefill.

## Algorithm references

- [Colibrì System One](https://github.com/JustVugg/colibri/blob/main/docs/systemone.md) covers option scoring and confidence.
- [vLLM structured decisions](https://docs.vllm.ai/en/stable/serving/online_serving/structured_decisions/) describes a one-token decision readout on generative models.
- [llama.cpp #29752](https://github.com/ggml-org/llama.cpp/pull/29752) explores shared prefixes, per-field branches and token tries. [#31502](https://github.com/ggml-org/llama.cpp/pull/31502) addresses shared-prefix checkpoints. Consult these if repeated prefill dominates latency. Neither patch is required for the initial flow.
