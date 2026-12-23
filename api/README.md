# HTTP contracts

[systemone.yaml](systemone.yaml) defines the success path for the first Rust implementation. LiteLLM calls `POST /v1/systemone` with a text state and named questions. R2D2 returns one answer per key. See the [request flow](../docs/request-flow.md) for the calculation behind each field.

| Input | R2D2 profile | Reason |
| --- | --- | --- |
| All questions | Explicit text instructions | Each rendered prompt includes the question |
| choice | 2–26 keys with text or null descriptions | A–Z labels and confidence defined for at least two alternatives |
| noul | Fixed Yes and No | The returned value is the probability of Yes |
| score | 2–10 ordered text levels | Zero-based scale, with the upper limit from LiteLLM |

LiteLLM's [TypeSafe provider](https://github.com/BerriAI/litellm/blob/main/litellm/llms/typesafe/decisions/transformation.py) delegates serialization to [ir_to_systemone_request](https://github.com/BerriAI/litellm/blob/main/litellm/llms/base_llm/decisions/transformation.py). Its [types](https://github.com/BerriAI/litellm/blob/main/litellm/types/decisions.py) also allow structured state, optional instructions, custom binary criteria and larger choice sets. Keep client requests within the table above. Verify the actual forwarded body on the deployed version. The HTTP handler uses 400 for malformed JSON, 413 for oversized bodies, 415 for unsupported media types and 422 for invalid request structure or bounds. R2D2 returns 502 for failed backend calls or invalid distributions and 504 for timeouts. Each error returns a JSON object with an error string.

[llama-cpp.yaml](llama-cpp.yaml) describes the `/v1/chat/completions` readout contract used by R2D2 in the [readout experiment](../docs/llama-cpp.md). The inline prompt is a placeholder and the response is synthetic. Extra backend fields are allowed. Match candidates by token. Confirm the full label set, probability mass and token counts on a real capture. The server applies the model chat template; R2D2 sends `reasoning_effort` and reads label logprobs.

## Run the contract checks from the repository root

```sh
python3 -m venv .venv
.venv/bin/python -m pip install openapi-spec-validator==0.9.0 PyYAML jsonschema
.venv/bin/python tests/check_contracts.py
```

This offline check uses the example files and the chat probe's embedded examples. Python is only needed for this development check. The service runs in Rust.
