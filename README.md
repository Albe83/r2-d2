# R2D2

R2D2 lets LiteLLM ask a chat model running in llama.cpp to classify text, estimate a yes/no probability or assign a score. It uses the model already loaded by `llama-server`.

**Status** — The Rust service handles System One requests through the OpenAI-compatible `POST /v1/chat/completions` route. The full HTTP path has been tested with the local mock and against a live Qwen4-35B endpoint. LiteLLM compatibility still needs verification.

## Run locally

Use stable Rust with Cargo and support for edition 2024. From the repository root, install the [Python test dependencies](api/README.md#run-the-contract-checks-from-the-repository-root) and start the development backend in the first terminal.

```sh
.venv/bin/python tests/llama_mock.py
```

In a second terminal, start R2D2.

```sh
cargo run --locked
```

In a third terminal, submit the [incident request](examples/request.json).

```sh
curl -i http://127.0.0.1:8080/v1/systemone \
  -H 'Content-Type: application/json' --data-binary @examples/request.json
```

Expect [three answers](examples/response.json) and usage of 254 input tokens and 3 output tokens. The mock only recognizes fixture prompts. An unknown prompt causes a backend rejection and HTTP 502 from R2D2.

Configuration comes from a YAML file, environment variables and command-line arguments. Precedence is command line, then environment, then YAML, then built-in defaults, field by field.

```yaml
server:
  listen: 127.0.0.1:8080
prompt:
  profile: r2d2-v1
llama:
  url: http://127.0.0.1:8081/v1/chat/completions
  timeout: 30
  model: r2d2
  reasoning_effort: none
  sampling:
    temperature: 1.0
    top_k: 0
    top_p: 1.0
    min_p: 0.0
    repeat_penalty: 1.0
```

| YAML | Environment | Argument | Default | Meaning |
| --- | --- | --- | --- | --- |
| `server.listen` | `R2D2_SERVER_LISTEN` | `--server-listen` | `127.0.0.1:8080` | Rust listener outside the container |
| `prompt.profile` | `R2D2_PROMPT_PROFILE` | `--prompt-profile` | `r2d2-v1` | User-message rendering profile: `r2d2-v1` (control), `cole-v1`, `colibri-v1` or `colibri-v2` |
| `llama.url` | `R2D2_LLAMA_URL` | `--llama-url` | `http://127.0.0.1:8081/v1/chat/completions` | Full HTTP endpoint ending in `/chat/completions` |
| `llama.timeout` | `R2D2_LLAMA_TIMEOUT` | `--llama-timeout` | `30` | Backend timeout per question in seconds |
| `llama.model` | `R2D2_LLAMA_MODEL` | `--llama-model` | `r2d2` | Model identifier sent to the chat route |
| `llama.reasoning_effort` | `R2D2_LLAMA_REASONING_EFFORT` | `--llama-reasoning-effort` | `none` | Chat reasoning effort: `none`, `low`, `medium` or `high` |
| `llama.sampling.temperature` | `R2D2_LLAMA_SAMPLING_TEMPERATURE` | `--llama-sampling-temperature` | `1.0` | Sampling temperature, finite and ≥ 0 |
| `llama.sampling.top_k` | `R2D2_LLAMA_SAMPLING_TOP_K` | `--llama-sampling-top-k` | `0` | Top-k limit; 0 disables it |
| `llama.sampling.top_p` | `R2D2_LLAMA_SAMPLING_TOP_P` | `--llama-sampling-top-p` | `1.0` | Nucleus mass in [0, 1] |
| `llama.sampling.min_p` | `R2D2_LLAMA_SAMPLING_MIN_P` | `--llama-sampling-min-p` | `0.0` | Minimum relative probability in [0, 1] |
| `llama.sampling.repeat_penalty` | `R2D2_LLAMA_SAMPLING_REPEAT_PENALTY` | `--llama-sampling-repeat-penalty` | `1.0` | Repetition penalty > 0; 1.0 disables it |

The file is validated against [config.schema.json](config.schema.json). `--config PATH` overrides `R2D2_CONFIG`, which overrides `./r2d2.yaml`. A missing default file is ignored; a missing explicit file or an invalid configuration stops startup. The `llama.url` path must end with `/chat/completions`. Protocol fields required by the System One contract (`grammar`, `stream`, `logprobs`, `max_tokens`, and the internal `top_logprobs` budget) remain controlled by R2D2.

R2D2 returns the caller's model alias. The configured URL selects the server and its loaded model. R2D2 calls the OpenAI-compatible chat route with the configured model and reasoning effort, a one-letter grammar, one answer token and `logprobs`, then normalizes the collected label distribution. It uses the configured sampling parameters and waits up to the configured timeout (30 seconds by default) per question; it does not retry failed HTTP calls. The server applies the model chat template.

### Prompt profiles

`prompt.profile` selects the text of the single user message. Unknown profiles are rejected at startup. All profiles share the same ordered label-to-key mapping, backend payload, grammar, one-token labels and scoring; only the user-message text changes. The default `r2d2-v1` renderer is unchanged and keeps all existing fixtures byte for byte.

| Profile | User-message layout |
| --- | --- |
| `r2d2-v1` | Current control format (`State:`, `Question:`, `Options:`, `Answer:`), default |
| `cole-v1` | Formerly named `prompt-v1`, byte-identical message layout: state, instructions, `cole` option lines, and a final instruction repeating the A-to-last letter range |
| `colibri-v1` | State and instructions, then `Options:`, the ordered options, a blank line and `Answer with one letter only.` |
| `colibri-v2` | State and instructions, then `Select exactly one option.` / `Respond only with its corresponding letter.`, the ordered options, a blank line and `Answer:` |

Every profile preserves literal UTF-8, quotes, braces and embedded line breaks, uses LF line separators and has no trailing newline. `noul` keeps A → Yes → true and B → No → false. `score` keeps ordered levels and zero-based semantic indices. Choice options retain insertion order.

`cole-v1` derives from the [renderer by Cole McIntosh](https://github.com/colesmcintosh/qwen4-35b-a3b-decision/blob/e15ba29ff8b8314718d559414815c218d29577e8/decision/src/decision_template.py). Adaptation for R2D2: `noul` is rendered as `A. Yes` / `B. No` so R2D2's A/B letters and scoring stay unchanged, and the last option letter is derived from the option count. Its option formatting is `A. key: description`, `A. key` when the description is absent or empty, `A. level` for `score`, and `A. Yes` / `B. No` for `noul`; the final line is `Answer with the letter of the option that fits best (A to Z) only.` for `choice`/`noul` or `Answer with the letter of the level that fits best (A to Z) only.` for `score`.

`colibri-v1` and `colibri-v2` take inspiration from [Colibrì System One](https://github.com/JustVugg/colibri/blob/3f367b9bd0b426db1856948c0df94219e1b1a0b7/docs/systemone.md) and its [question builder](https://github.com/JustVugg/colibri/blob/3f367b9bd0b426db1856948c0df94219e1b1a0b7/c/openai_server.py#L9871-L9990). Colibrì evaluates option strings as continuations; these are our own experimental adaptations that keep explicit R2D2 letters, the one-letter grammar and R2D2 probability scoring, reuse the `cole-v1` option formatting, and omit the letter-range repetition from the instruction. When instructions are empty, the instructions block is omitted.

Historical artifacts named `prompt-v1` correspond to `cole-v1`; the profile was renamed without changing a byte of its rendered message.

## Verify the build

The HTTP test starts the mock and R2D2 on temporary ports and checks the 11 responses against the fixtures. It needs no running services.

```sh
cargo build --locked
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
.venv/bin/python tests/check_http.py
```

To inspect the three user messages and label tables for [the incident example](examples/request.json), run

```sh
cargo test --locked incident_prompts -- --nocapture
```

Only this test prints fixture prompts. The server does not log request text.

## Request path

```mermaid
sequenceDiagram
    participant L as LiteLLM
    participant R as R2D2
    participant M as llama.cpp
    L->>R: POST /v1/systemone
    loop Each question about the same state
        R->>M: Prompt with one-token labels
        M-->>R: Candidate probabilities
    end
    R-->>L: Named answers and total usage
```

LiteLLM handles client-facing protocol conversion. R2D2 is stateless and calls its configured backend directly.

## Run with Podman

With the mock listening on the Linux host loopback address, build from the repository root. The [Containerfile](Containerfile) compiles the locked Rust dependencies on Alpine and copies the release binary into a scratch image. The process runs as UID and GID 65532.

```sh
podman build -f Containerfile -t localhost/r2d2:0.1.0 .
podman run --rm --name r2d2 --read-only --cap-drop=ALL \
  --network host -e R2D2_SERVER_LISTEN=127.0.0.1:8082 localhost/r2d2:0.1.0
```

From another terminal, submit the example to the container.

```sh
curl -i http://127.0.0.1:8082/v1/systemone \
  -H 'Content-Type: application/json' --data-binary @examples/request.json
```

The image ships `/etc/r2d2/r2d2.yaml` with `server.listen: 0.0.0.0:8082` and uses it as the default `./r2d2.yaml` in its working directory. This example shares the host network and restricts the listener to loopback through `R2D2_SERVER_LISTEN`. In a Podman pod, R2D2 and llama.cpp share loopback. Set `R2D2_LLAMA_URL` to the actual in-pod chat completions endpoint. For separate network namespaces, use a reachable backend address instead of localhost. Mount a different file over `/etc/r2d2/r2d2.yaml`, pass `--config PATH`, or use environment variables and arguments to override the file.

## Internal architecture

Start with the [module map and request trace](docs/architecture.md). The [Rust guide](docs/rust.md) explains how the files, types and functions fit together.

## API contracts

[System One](api/systemone.yaml) defines the public text API. The [llama.cpp chat probe](api/llama-cpp.yaml) describes the backend call. See [scope and validation](api/README.md) before changing either file.

## Live integration checklist

1. [Verify the probability readout](docs/llama-cpp.md) on the target build. A valid generated letter alone is insufficient.
2. Confirm label coverage, token counters and model formatting against the [request flow](docs/request-flow.md).
3. Replay the [request](examples/request.json) through LiteLLM. Check that the client receives all three typed answers and the usage totals.

## Scoring example

The [synthetic observations](examples/observations.json) deliberately include a sampled letter that differs from the most probable one. Compare the computed result with the [expected response](examples/response.json).

| Question | Operation | Expected result |
| --- | --- | --- |
| `routing` | Select the most probable team | `sre` with probability 0.94 even though the model sampled B |
| `urgent` | Read the probability of yes | 0.98 |
| `severity` | Compute the expected level on a 0–3 scale | 2.69 |

These numbers test the arithmetic. A live model will produce its own distribution.

See the [static test cases](tests/README.md) for evaluator checks and comparison of saved HTTP responses.

[Apache License 2.0](LICENSE)
