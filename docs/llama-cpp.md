# Verify the llama.cpp probability readout

The first integration test must show that R2D2 can recover a probability for **every** allowed label from the running Qwen4-35B build. Use the same weights and template as the deployment. Record the server revision, GGUF, tokenizer, template and sampling settings with the result.

## Prompt for the routing fixture

Use this text as the user message. Apply the model's chat template exactly once. Disable reasoning so the first assistant token is the answer.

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

Start with `POST /v1/chat/completions`. Send the message above with `stream=false`, `max_tokens=1`, `logprobs=true` and `top_logprobs=3`. Inspect the first position in `choices[0].logprobs.content`. Check whether the installed build accepts the grammar and returns every allowed candidate. The top three tokens of an unrestricted vocabulary can omit a label.

For a native comparison use `POST /completion` with the fully templated prompt. The example below is a probe, pending verification on the target server.

```json
{
  "prompt": "<fully rendered Qwen chat prompt>",
  "stream": false,
  "n_predict": 1,
  "grammar": "root ::= [ABC]",
  "n_probs": 3,
  "post_sampling_probs": true,
  "temperature": 1.0,
  "top_k": 0,
  "top_p": 1.0,
  "min_p": 0.0,
  "repeat_penalty": 1.0
}
```

Use the same neutral sampling settings and grammar in the chat probe where supported. Check the effective sampler configuration for inherited filters or penalties. Implement only the endpoint that passes these checks, preferring the chat route when both work.

## Acceptance checks

1. Confirm each exact label is one token at the answer position. Check token IDs and decoded bytes. A leading space can change the token.
2. Run the two-, three- and four-label questions from the [request](../examples/request.json). Verify a single output position, one entry per label and no missing alternatives. Discard the sampled letter.
3. For native post-sampling output inspect `completion_probabilities[0].top_probs` and read each `prob`. Check that the total is approximately one. The [server documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) warns that fewer than `n_probs` entries may be returned.
4. For log probabilities collect every label first. Subtract the maximum log probability, exponentiate and divide by the sum. Never treat a missing candidate as zero or apply softmax to probabilities.
5. For the same prompt compare the relative scores from both routes when available. Check template and sampler differences before attributing a discrepancy to the model. Save the actual response shape and usage counters.

## Measurements after the first working request

- Count prompt tokens actually evaluated for three separate questions over a shared state. Compare cold and warm runs with the same question order.
- Permute choice labels while preserving their descriptions. Compare the winning semantic key and probability spread. A stable letter with a changing semantic key suggests label bias.
- On a shared host compare chat inter-token latency and prompt reuse with and without decision traffic. A one-token answer can still require an expensive prefill.

## Algorithm references

- [Colibrì System One](https://github.com/JustVugg/colibri/blob/main/docs/systemone.md) covers option scoring and confidence.
- [vLLM structured decisions](https://docs.vllm.ai/en/stable/serving/online_serving/structured_decisions/) describes a one-token decision readout on generative models.
- [llama.cpp #29752](https://github.com/ggml-org/llama.cpp/pull/29752) explores shared prefixes, per-field branches and token tries. [#31502](https://github.com/ggml-org/llama.cpp/pull/31502) addresses shared-prefix checkpoints. Consult these if repeated prefill dominates latency. Neither patch is required for the initial flow.
