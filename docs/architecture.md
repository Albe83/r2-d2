# Internal architecture

One Cargo package builds one executable named `r2d2`. This is the design for the first successful request. The HTTP handler validates the full request, then calls `decision::decide`. Each iteration builds a prompt, awaits the backend and evaluates the returned distribution. [System One](../api/systemone.yaml) defines the public JSON shape. The [request walkthrough](request-flow.md) defines the arithmetic.

## Where the code goes

| File | Responsibility | Main items |
| --- | --- | --- |
| `src/config.rs` | Resolve configuration from CLI, environment and YAML in that order, validate the file against the embedded schema and produce the effective settings. | `load`, `Config` |
| `src/main.rs` | Load the configuration. Build the client once, create the router and start the Tokio server. | `main` |
| `src/http.rs` | Bind the single POST route. Decode the body with Axum, call the request loop and serialize its answer. | `router`, private `handle` |
| `src/systemone.rs` | Describe the input and output JSON directly with Serde. Check the text profile and criteria counts. | `Request`, `Question`, `Response`, `Answer`, `Usage` |
| `src/decision.rs` | Run one question at a time, accumulate usage and assemble the response. Keep the arithmetic in a separate pure function. | `decide`, private `evaluate` |
| `src/prompt.rs` | Assign letters once and render the question with the shared state using the selected profile (`r2d2-v1` default, `cole-v1`, `colibri-v1` or `colibri-v2`). | `build`, `Label`, `PromptProfile` |
| `src/llama.rs` | Own the outbound HTTP pool, grammar, configured sampler/model/reasoning settings and chat completions JSON. Read label logprobs, retry with a larger budget if labels are missing, and extract a complete label distribution and token counts. | `LlamaClient`, `Observation` |

The HTTP handler and the decision loop share the same System One types. Keeping those types in their own module lets the prompt builder use a question without importing Axum. Backend request and response types remain private to `llama.rs`.

## Call graph

Arrows represent calls within the request path. The dashed arrow marks the only outbound network call.

```mermaid
flowchart TD
    H["http::handle"] --> D["decision::decide"]
    D --> P["1. prompt::build(profile)"]
    D --> L["2. LlamaClient::read"]
    D --> E["3. decision::evaluate"]
    L -.-> S["llama-server"]
```

At startup, `main` passes the concrete client and selected prompt profile (`prompt.profile`, default `r2d2-v1`) into the Axum router as application state. Each handler gets a clone that shares the underlying Reqwest connection pool. A request owns its state text, questions, answers and counters. Each iteration owns its rendered prompt, label table and observation. Only the user-message text differs between `r2d2-v1`, `cole-v1`, `colibri-v1` and `colibri-v2`; labels, scoring, grammar and other backend fields are identical.

### One iteration with real fixture values

Take `routing` from the [incident request](../examples/request.json).

1. `prompt::build` assigns `A → sre`, `B → developer`, `C → helpdesk` in received order. The prompt includes each key and description. The label table retains just the letter and answer key.
2. `LlamaClient::read` borrows that table to constrain the token set. Match candidates by exact label, even if the server returns A, C, B. The [probe](../api/llama-cpp.yaml) samples B. Discard the sampled token after extracting the distribution.
3. `decision::evaluate` reads A = 0.94, B = 0.02 and C = 0.04. It returns a choice of `sre` and confidence 0.91. It never sees the backend JSON.
4. `decide` stores the answer under `routing`, adds 87 input tokens and one output token, then starts `urgent` with fresh labels. The previous answer never enters the next prompt.

The three questions produce three sequential backend calls. Independent requests may overlap. The loop alone provides no process-wide concurrency limit.

## Data crossing module boundaries

| Value | Contents | Lifetime |
| --- | --- | --- |
| `Request` | Model alias, state text, ordered map of question IDs to questions | One HTTP request |
| `Label` | ASCII letter and owned answer key. Boolean keys are true and false. Score keys are zero-based decimal strings. | One question |
| `Observation` | Probabilities keyed by letter and two integer token counts | One backend call |
| `Answer` | Tagged choice, noul or score payload | Until the response is serialized |

The label table is the only association between a model token and a semantic key. Build it once. Keep score descriptions in the original question for the legend. Preserve choice order during JSON decoding. A sorted map would change the label assignment in [choice-first](../tests/cases/choice-first.json).

Before evaluation the client must account for each expected letter exactly once. Missing candidates cannot be interpreted as zero probability. The [readout experiment](llama-cpp.md) must confirm the chat endpoint, logprob format and counter semantics. That choice stays inside the client.

## First implementation checkpoints

| Checkpoint | Observable result |
| --- | --- |
| Types and labels | Decode all [11 requests](../tests/README.md). Check true/false orientation, both choice permutations and Z for option 26. |
| Pure evaluation | Feed the stored probabilities directly into `evaluate`. Compare each answer with its fixed expectation. |
| Backend parser | Capture a sanitized response from the chosen llama.cpp route. Verify token identity, ordering, coverage and usage. |
| Router and client | Point the concrete client at a local HTTP stub. Exercise the Axum router and compare every JSON body with the [saved response checker](../tests/README.md). |
| Live integration | Replay through LiteLLM. Check shape and arithmetic using live probabilities. Record server revision, model, template and sampler configuration. |

Keep module tests beside the functions they exercise under `#[cfg(test)]`. The router test can live in `http.rs` and use the real request loop. This allows a single binary crate and keeps private functions private.
