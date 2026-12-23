# One request through R2D2

The first implementation accepts a non-streaming `POST /v1/systemone` with a model name, a text state and a map of named questions. It evaluates questions sequentially. Each sees the same state and only its own instructions and alternatives.

## Responsibilities

Use functions or small modules in one process. Pass the parsed System One question directly to the code that needs it. The only shared intermediate data are the ordered label table and the probabilities returned by the client.

| Responsibility | Owns | Test in isolation |
| --- | --- | --- |
| HTTP handler | Decode the body, encode the response | Send the example request with a stubbed client |
| Request loop | Iterate by question ID and accumulate usage | Count calls and check that answers keep their original keys |
| Prompt builder | Expand alternatives, assign labels, render the question with the configured profile (`r2d2-v1` default, `cole-v1`, `colibri-v1` or `colibri-v2`) | Compare the rendered prompt and label table across profiles |
| llama.cpp client | Apply model formatting, constrain sampling, extract probabilities and usage | Replay a captured backend response |
| Evaluator | Map labels back to answer keys and compute statistics | Compare synthetic observations with expected answers |

Keep the HTTP server and the outbound client independent. Create one reusable HTTP client at process startup. Keep all request data local to the handler.

## Happy path

```text
async handle(body):
    request = parse_json(body)
    answers = {}
    usage = {input_tokens: 0, output_tokens: 0}

    for id, question in request.questions.items():
        labels = make_labels(question)
        prompt = render(request.state, question.instructions, labels)
        result = await llama.read(request.model, prompt, labels)
        answers[id] = evaluate(question, labels, result.probabilities)
        usage.input_tokens += result.input_tokens
        usage.output_tokens += result.output_tokens

    return json(200, {model: request.model, answers, usage})
```

The example uses a logical model name. Confirm the name LiteLLM actually forwards when integrating the deployment. The backend URL comes from service configuration.

## Label assignment

Assign A, B, C and so on in the order shown below. Build the table once per question. Use that same table to render options, constrain the backend and decode the result.

| Type | Source of alternatives | Answer keys | Example mapping |
| --- | --- | --- | --- |
| `choice` | Preserve received criteria order for this baseline. Include each key and its optional description in the prompt. | Original keys | A → sre, B → developer, C → helpdesk |
| `noul` | Fixed options Yes, No | true, false | A → true, B → false |
| `score` | Preserve criteria array order, starting at zero | Decimal strings | A → "0", B → "1", C → "2", D → "3" |

JSON object order carries no business meaning. For reproducible tests preserve the order of the input fixture. Never match candidates by their position in the backend response, which may be sorted by probability.

## Answer calculation

Assume one probability per label, with total mass one over the allowed set. Use full precision throughout. The following pseudocode covers questions with at least two alternatives.

```text
evaluate(question, labels, probabilities):
    p = {row.key: probabilities[row.letter] for row in labels}
    if question.type == "noul":
        return {type: "noul", noul: p["true"]}

    n = len(p)
    confidence = (n * max(p.values()) - 1) / (n - 1)
    if question.type == "choice":
        winner = key_with_largest_value(p)
        return {type: "choice", choice: winner, probabilities: p, confidence}

    legend = {str(i): text for i, text in enumerate(question.criteria)}
    score = sum(i * p[str(i)] for i in range(n))
    return {type: "score", score, legend, probabilities: p, confidence}
```

The [Colibrì confidence formula](https://github.com/JustVugg/colibri/blob/main/docs/systemone.md) measures the peak relative to a uniform distribution. It does not estimate classification accuracy. The caller decides how to use the result.

## Fixture checks

Feed [request.json](../examples/request.json) to the handler. Have the client return the row in [observations.json](../examples/observations.json) corresponding to each rendered question. The observation file represents extracted data, not a llama.cpp wire response.

- Expect three calls. Verify each prompt contains the same state and excludes the other questions.
- Compare parsed JSON with [response.json](../examples/response.json). Ignore object member order and allow absolute numeric error up to 1e-6.
- Routing must select A even when the sampled token is B. Reversing the returned candidate order must preserve the result.
- Severity must equal `0×0.01 + 1×0.04 + 2×0.20 + 3×0.75 = 2.69`. The most probable level is 3.
- Usage sums the three backend calls. The example counts 87 + 76 + 91 input tokens and three sampled tokens. Measure actual prefill work separately from logical input usage.

For the live integration, verify the [System One shape](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) against the [LiteLLM provider](https://docs.litellm.ai/docs/decisions/providers) in use. Check model naming, answer types, string keys in score maps and token accounting through the gateway.
