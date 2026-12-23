# Rust implementation guide

Start with one binary crate. Use Tokio for asynchronous I/O, Axum for the HTTP route, Serde for JSON and Reqwest for calls to llama.cpp. Keep the public types next to the handler. Keep backend wire types private to the client.

| File | Code to put there |
| --- | --- |
| `src/main.rs` | Read configuration, create one client, register the route and start the listener |
| `src/systemone.rs` | Request, question, answer, usage and response types, plus the Axum handler |
| `src/decision.rs` | Sequential request loop and pure answer calculation |
| `src/prompt.rs` | Label assignment and prompt rendering |
| `src/llama.rs` | Reusable Reqwest client, sampling parameters, token matching and usage extraction |

## Model the wire format directly

Use a tagged enum so each variant carries the appropriate criteria. Use an insertion-ordered map for the fixture's choice labels. Enable the `serde` feature on `indexmap`.

```rust
use indexmap::IndexMap;
use serde::Deserialize;

#[derive(Deserialize)]
#[serde(tag = "type", rename_all = "lowercase")]
enum Question {
    Choice {
        instructions: String,
        criteria: IndexMap<String, Option<String>>,
    },
    Noul {
        instructions: String,
    },
    Score {
        instructions: String,
        criteria: Vec<String>,
    },
}
```

Derive `Serialize` on a matching tagged `Answer` enum. Store probabilities and scores as `f64`. Keep token counts as integers. Use an exhaustive `match` on the question so each arm produces the right answer shape.

## Function boundaries

These signatures sketch the happy path. Add visibility and error types when implementing the modules.

```rust
// prompt.rs
fn build(state: &str, question: &Question) -> (String, Vec<Label>)

// llama.rs, on a concrete LlamaClient
async fn read(&self, model: &str, prompt: &str, labels: &[Label]) -> Observation

// decision.rs
fn evaluate(question: &Question, labels: &[Label], obs: &Observation) -> Answer
async fn decide(client: &LlamaClient, request: Request) -> Response
```

The request owns the state and questions. Borrow the state as `&str` on each iteration to avoid copying it before rendering. Keep the label vector alive across the HTTP await. Both the client and evaluator borrow the same slice.

Use Axum state to share the client. A [Reqwest client](https://docs.rs/reqwest/latest/reqwest/struct.Client.html) already shares its connection pool across clones. No per-request client construction or global mutex is needed.

## First implementation sequence

1. Deserialize the request fixture and test the three variants with `cargo test`.
2. Build the labels and evaluate the synthetic observations. Compare with the response fixture.
3. Confirm the [llama.cpp readout](llama-cpp.md) and save a sanitized wire sample for the parser test.
4. Exercise the handler against a local HTTP stub with the concrete client. Set the client base URL to the stub in that test.
5. Replay the same request through LiteLLM against a live server. Compare shape and invariants, not synthetic numeric values.
