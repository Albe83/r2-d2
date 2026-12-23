# Reading the Rust design

Start with the [module map](architecture.md). The snippets here illustrate the planned code. They omit imports, field visibility and error handling where those details are outside the example.

## From files to modules

Cargo reads `Cargo.toml` to build a package. A crate is a unit the Rust compiler builds. Our binary crate starts in `src/main.rs`. Cargo discovers this executable automatically. The package has no library target. The entry point starts Tokio, binds the listener and serves the Axum router.

The [manifest](../Cargo.toml) declares nine direct dependencies.

| Dependency | Use |
| --- | --- |
| Tokio | Run asynchronous tasks and listen on a TCP socket |
| Axum | Route HTTP/1 requests and extract JSON bodies |
| Reqwest | Reuse an HTTP connection pool for local llama.cpp calls. TLS is disabled for this local connection. |
| Serde | Derive serialization and deserialization on Rust types |
| serde_json | Preserve input key order through the initial JSON shape check |
| IndexMap | Preserve the received order of criteria when assigning letters |
| clap | Parse hierarchical command-line arguments |
| serde_yaml | Read the YAML configuration file |
| jsonschema | Validate the YAML configuration against the committed schema |

The entry point declares these modules. All six modules participate in a successful run.

```rust
mod config;
mod decision;
mod http;
mod llama;
mod prompt;
mod systemone;
```

For example, `mod prompt;` tells the compiler to load `src/prompt.rs`. Inside `decision.rs`, `use crate::prompt::build;` brings the name `build` into scope. A module can contain several types, functions, method implementations and tests.

| Rust syntax | How to read it in R2D2 |
| --- | --- |
| `struct` | Fields stored together, such as a label's letter and response key |
| `enum` | One of several variants, each with its own fields |
| `impl LlamaClient` | Methods attached to the client type |
| `fn` | A function. Use a free function for calculations that need no object state. |
| `pub(crate)` | Other modules in this crate may use the item. Struct fields have their own visibility. |
| `&self`, `&str`, `&[Label]` | Borrow the client, text or a slice of labels without taking ownership |
| `async fn`, `.await` | A call produces a future. Awaiting lets Tokio run other ready work while I/O is pending. |
| `Result<T, E>` | A fallible operation returns a value of type T or an error of type E |

See the Rust Book on [module files and visibility](https://doc.rust-lang.org/book/ch07-02-defining-modules-to-control-scope-and-privacy.html) and [methods](https://doc.rust-lang.org/book/ch05-03-method-syntax.html).

## Model the wire format directly

Use a tagged enum so each variant carries the appropriate criteria. Use an insertion-ordered map for the fixture's choice labels. Enable the `serde` feature on `indexmap`.

```rust
use indexmap::IndexMap;
use serde::Deserialize;

#[derive(Deserialize)]
#[serde(tag = "type", rename_all = "lowercase")]
pub(crate) enum Question {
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

Serde uses the JSON field `type` to select the enum variant. For example, `"type": "noul"` becomes `Question::Noul`. Use `deny_unknown_fields` on closed request types to match the public schema. Check lengths separately because deserializing a vector alone does not enforce the OpenAPI bounds.

## Read the call sites

The handler borrows the shared client. The loop borrows each question while building the prompt and moves it into the evaluator after the network call. The `?` operator returns a read error immediately so the caller never receives partial results.

```rust
// prompt.rs
pub(crate) struct Label {
    pub(crate) letter: char,
    pub(crate) key: String,
}
pub(crate) enum PromptProfile {
    R2d2V1,
    ColeV1,
    ColibriV1,
    ColibriV2,
}
pub(crate) fn build(profile: PromptProfile, state: &str, question: &Question) -> (String, Vec<Label>)

// llama.rs
pub(crate) struct Observation {
    pub(crate) probabilities: HashMap<char, f64>,
    pub(crate) input_tokens: u64,
    pub(crate) output_tokens: u64,
}
impl LlamaClient {
    pub(crate) async fn read(&self, prompt: &str, labels: &[Label]) -> Result<Observation, ReadError>
}

// decision.rs
fn evaluate(question: Question, labels: Vec<Label>, p: &HashMap<char, f64>) -> Answer
pub(crate) async fn decide(client: &LlamaClient, profile: PromptProfile, request: Request) -> Result<Response, ReadError>
```

Request loop in `decide` (simplified token accounting):

```rust
for (id, question) in request.questions {
    let (text, labels) = prompt::build(profile, &request.state, &question);
    let obs = client.read(&text, &labels).await?;
    let answer = evaluate(question, labels, &obs.probabilities);
    answers.insert(id, answer);
    usage.input_tokens += obs.input_tokens;
    usage.output_tokens += obs.output_tokens;
}
```

The loop takes ownership of each ID and question. It can still borrow the other request fields. The label vector stays alive across the await. Inserting the ID into the answer map moves it there without a clone. At the end of each iteration the temporary prompt and observation drop out of scope.

The [Reqwest client](https://docs.rs/reqwest/latest/reqwest/struct.Client.html) owns a shared connection pool. Cloning the client handle for Axum state reuses that pool. Derive `Clone` on the wrapper when all its fields support cloning.

See the [implementation checkpoints](architecture.md#first-implementation-checkpoints) for where each test belongs.
