# R2D2

R2D2 lets LiteLLM ask a chat model running in llama.cpp to classify text, estimate a yes/no probability or assign a score. It uses the model already loaded by `llama-server`.

**Status** — The Rust binary prints its name and version, then exits. The five modules define the initial signatures and data types. The router is empty. The first target is Qwen4-35B.

## Build and run

Use stable Rust with Cargo and support for edition 2024. From the repository root run

```sh
cargo build --locked
cargo run --locked
```

Expected output from the executable is `r2d2 0.1.0`. Cargo reads the package name and version from [Cargo.toml](Cargo.toml). Commit [Cargo.lock](Cargo.lock) together with dependency changes.

```sh
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
```

The Rust test harness starts empty. Run the [offline contract checks](api/README.md#run-the-contract-checks-from-the-repository-root) separately.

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

R2D2 is a standalone, stateless HTTP service. LiteLLM handles client-facing protocol conversion. R2D2 exposes one System One endpoint and calls its local llama.cpp instance directly.

## Internal architecture

Start with the [module map and request trace](docs/architecture.md). The [Rust guide](docs/rust.md) explains how the files, types and functions fit together.

## API contracts

[System One](api/systemone.yaml) defines the public text API. The [native llama.cpp probe](api/llama-cpp.yaml) describes a candidate backend call. See [scope and validation](api/README.md) before changing either file.

## Start here

1. [Verify the probability readout](docs/llama-cpp.md) on the target build. A valid generated letter alone is insufficient.
2. [Implement the request lifecycle](docs/request-flow.md) using the supplied observations as a test double.
3. Replay the [request](examples/request.json) through LiteLLM. Check that the client receives all three typed answers and the usage totals.

## Worked example

The [synthetic observations](examples/observations.json) deliberately include a sampled letter that differs from the most probable one. Compare the computed result with the [expected response](examples/response.json).

| Question | Operation | Expected result |
| --- | --- | --- |
| `routing` | Select the most probable team | `sre` with probability 0.94 even though the model sampled B |
| `urgent` | Read the probability of yes | 0.98 |
| `severity` | Compute the expected level on a 0–3 scale | 2.69 |

These numbers test the arithmetic. A live model will produce its own distribution.

See the [static test cases](tests/README.md) for evaluator checks and comparison of saved HTTP responses.

[Apache License 2.0](LICENSE)
