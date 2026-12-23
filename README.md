# R2D2

R2D2 lets LiteLLM ask a chat model running in llama.cpp to classify text, estimate a yes/no probability or assign a score. It uses the model already loaded by `llama-server`.

**Status** — The Rust service handles System One requests and scores the probability distribution returned by a native `POST /completion` backend. The full HTTP path has been tested with the local mock. Live Qwen4-35B and LiteLLM compatibility still need verification.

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
llama:
  url: http://127.0.0.1:8081/completion
  timeout: 30
```

| YAML | Environment | Argument | Default | Meaning |
| --- | --- | --- | --- | --- |
| `server.listen` | `R2D2_SERVER_LISTEN` | `--server-listen` | `127.0.0.1:8080` | Rust listener outside the container |
| `llama.url` | `R2D2_LLAMA_URL` | `--llama-url` | `http://127.0.0.1:8081/completion` | Full HTTP endpoint, including path |
| `llama.timeout` | `R2D2_LLAMA_TIMEOUT` | `--llama-timeout` | `30` | Backend timeout per question in seconds |

The file is validated against [config.schema.json](config.schema.json). `--config PATH` overrides `R2D2_CONFIG`, which overrides `./r2d2.yaml`. A missing default file is ignored; a missing explicit file or an invalid configuration stops startup.

R2D2 returns the caller's model alias. The configured URL selects the server and its loaded model. The client sends the plain prompt with a one-letter grammar, waits up to the configured timeout (30 seconds by default) per question and never retries. It does not apply the Qwen chat template or change reasoning settings. Verify those details before using a live model.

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

The image ships `/etc/r2d2/r2d2.yaml` with `server.listen: 0.0.0.0:8082` and uses it as the default `./r2d2.yaml` in its working directory. This example shares the host network and restricts the listener to loopback through `R2D2_SERVER_LISTEN`. In a Podman pod, R2D2 and llama.cpp share loopback. Set `R2D2_LLAMA_URL` to the actual in-pod completion endpoint. For separate network namespaces, use a reachable backend address instead of localhost. Mount a different file over `/etc/r2d2/r2d2.yaml`, pass `--config PATH`, or use environment variables and arguments to override the file.

## Internal architecture

Start with the [module map and request trace](docs/architecture.md). The [Rust guide](docs/rust.md) explains how the files, types and functions fit together.

## API contracts

[System One](api/systemone.yaml) defines the public text API. The [native llama.cpp probe](api/llama-cpp.yaml) describes a candidate backend call. See [scope and validation](api/README.md) before changing either file.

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
