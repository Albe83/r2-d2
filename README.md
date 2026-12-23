# R2D2

R2D2 lets LiteLLM ask a chat model running in llama.cpp to classify text, estimate a yes/no probability or assign a score. It uses the model already loaded by `llama-server`.

**Status** — The [decision loop](src/decision.rs) prepares one prompt and label table for each validated question. `POST /v1/systemone` still returns fixed answers. No inference runs. The first model target is Qwen4-35B.

## Build and run

Use stable Rust with Cargo and support for edition 2024. From the repository root run

```sh
cargo build --locked
cargo run --locked
```

The server listens on `127.0.0.1:8080` by default. Override with `R2D2_LISTEN=127.0.0.1:8082 cargo run --locked` if llama.cpp uses that port. From a second terminal try

```sh
curl -i http://127.0.0.1:8080/v1/systemone \
  -H 'Content-Type: application/json' --data-binary @examples/request.json
```

The stub echoes the model and question IDs. It returns 0.5 for yes/no, selects the first received choice and assigns score zero. Both categorical distributions put all mass on the first option. Confidence is a placeholder of 1.0 and both usage counters are zero. The server discards the rendered text after building each question. Do not use these results for routing decisions.

Cargo reads the package name and version from [Cargo.toml](Cargo.toml). Commit [Cargo.lock](Cargo.lock) together with dependency changes.

```sh
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
```

To inspect the three user messages and label tables for [the incident example](examples/request.json), run

```sh
cargo test --locked incident_prompts -- --nocapture
```

Only this test prints fixture prompts. The server does not log request text. The [prompt builder](src/prompt.rs) leaves chat formatting and reasoning settings to the future llama.cpp call.

Rust tests exercise the HTTP stub over loopback. Run the [offline contract checks](api/README.md#run-the-contract-checks-from-the-repository-root) separately.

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

The target design is a standalone, stateless HTTP service. LiteLLM handles client-facing protocol conversion. Once scoring is implemented, R2D2 will call its local llama.cpp instance directly.

## Run with Podman

Build from the repository root. The [Containerfile](Containerfile) compiles the locked Rust dependencies on Alpine and copies the release binary into a scratch image. The process runs as UID and GID 65532.

```sh
podman build -f Containerfile -t localhost/r2d2:0.1.0 .
podman run --rm --name r2d2 --read-only --cap-drop=ALL \
  -p 127.0.0.1:8082:8082 localhost/r2d2:0.1.0
```

From another terminal, submit the example to the container.

```sh
curl -i http://127.0.0.1:8082/v1/systemone \
  -H 'Content-Type: application/json' --data-binary @examples/request.json
```

The image sets `R2D2_LISTEN=0.0.0.0:8082`. The command above publishes the port only on the host loopback interface. When joining an existing Podman pod, publish the port on the pod and omit `-p` on the container. If the pod uses host networking, choose the bind address explicitly with `-e R2D2_LISTEN=127.0.0.1:8082` for local access. The image contains no shell or curl.

## Develop without a model

Run the [local llama.cpp mock](tests/README.md#local-llamacpp-mock) separately with `.venv/bin/python tests/llama_mock.py`. It serves the draft native `POST /completion` contract on loopback port 8081. The current R2D2 handler still returns fixed answers. The mock is ready for the upcoming client implementation.

## Internal architecture

Start with the [module map and request trace](docs/architecture.md). The [Rust guide](docs/rust.md) explains how the files, types and functions fit together.

## API contracts

[System One](api/systemone.yaml) defines the public text API. The [native llama.cpp probe](api/llama-cpp.yaml) describes a candidate backend call. See [scope and validation](api/README.md) before changing either file.

## Start here

1. [Verify the probability readout](docs/llama-cpp.md) on the target build. A valid generated letter alone is insufficient.
2. [Implement the request lifecycle](docs/request-flow.md) using the supplied observations as a test double.
3. Replay the [request](examples/request.json) through LiteLLM. Check that the client receives all three typed answers and the usage totals.

## Future scoring example (separate from the HTTP stub)

The [synthetic observations](examples/observations.json) deliberately include a sampled letter that differs from the most probable one. Compare the computed result with the [expected response](examples/response.json).

| Question | Operation | Expected result |
| --- | --- | --- |
| `routing` | Select the most probable team | `sre` with probability 0.94 even though the model sampled B |
| `urgent` | Read the probability of yes | 0.98 |
| `severity` | Compute the expected level on a 0–3 scale | 2.69 |

These numbers test the arithmetic. A live model will produce its own distribution.

See the [static test cases](tests/README.md) for evaluator checks and comparison of saved HTTP responses.

[Apache License 2.0](LICENSE)
