# AGENTS.md

Single Rust crate (edition 2024, locked deps) producing the `r2d2` binary. Python is only for offline contract/HTTP checks; no CI config exists.

## Commands (from repo root, in this order)

```sh
cargo build --locked
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
.venv/bin/python tests/check_contracts.py   # offline, no servers
.venv/bin/python tests/check_llama_mock.py
.venv/bin/python tests/check_http.py        # requires cargo build first; spawns mock + target/debug/r2d2
```

- Python deps are not vendored; if `.venv` is missing:
  `python3 -m venv .venv && .venv/bin/python -m pip install openapi-spec-validator==0.9.0 PyYAML jsonschema`
- `check_http.py` asserts on `__debug__`: never run it with `python -O`.
- Focused Rust tests: `cargo test --locked decision::tests` (also `prompt`, `llama`, `systemone`, `http`, `config`). `cargo test --locked -- --skip loopback_` skips the only test that opens a socket. `cargo test --locked incident_prompts -- --nocapture` is the only way to see rendered prompts (server deliberately never logs request text).

## Non-obvious constraints

- Fixtures in `tests/cases/*.json` and `examples/` are the independent source of truth (`request` / `observations` / `response`). Never regenerate expected `response` values from the Rust implementation; `check_contracts.py` recomputes them and `--actual <dir>` compares saved HTTP bodies (1e-6 tolerance, missing file fails).
- Question and choice order is semantic, not cosmetic: `prompt::build` assigns labels A–Z in received order. Keep `serde_json/preserve_order` + `IndexMap`; sorting would break `choice-first`/`choice-last` and 26-choice fixtures.
- Answer math must use the returned probability distribution, not the sampled token. `llama.rs` must match candidates by exact label, require every expected letter exactly once, and tolerate only small rounding corrections; the mock deliberately samples a non-winning letter in `incident/routing`.
- Configuration precedence is CLI > env > YAML > defaults, per field. YAML is hierarchical (`server.listen`, `llama.url`, `llama.timeout`, `llama.model`, `llama.reasoning_effort`, `llama.sampling.*`) and validated at runtime against `config.schema.json` (embedded with `include_str!`). Env names follow `R2D2_<PATH>` with underscores (e.g. `R2D2_SERVER_LISTEN`, `R2D2_LLAMA_SAMPLING_TEMPERATURE`); CLI flags follow `--<path-with-dashes>` (e.g. `--server-listen`, `--llama-sampling-temperature`). There is no legacy `R2D2_LISTEN`. File lookup is `--config` > `R2D2_CONFIG` > `./r2d2.yaml`; a missing default file is ignored, explicit/invalid files fail. Validation lives in both schema and `config.rs`: model non-empty, reasoning in `none|low|medium|high`, temperature ≥ 0, top_k ≥ 0, top_p/min_p in [0,1], repeat_penalty > 0, all floats finite.
- `llama.url` selects the backend route by path: endings `/chat/completions` use the OpenAI-compatible chat route, anything else uses native `POST /completion`. Native sends the plain prompt ending `Answer:` (no chat template) with a one-token grammar and reads `completion_probabilities`. Chat sends the configured `model` and `reasoning_effort` (default `none`), one-letter grammar, `max_tokens: 1` and `logprobs`/`top_logprobs`; grammar constrains sampling but not the reported logprobs, so collect every label, retry with a larger top-logprobs budget if one is missing, and renormalize over labels (never treat a missing label as zero). Both routes forward configured `temperature`, `top_k`, `top_p`, `min_p` and `repeat_penalty`; protocol fields (`grammar`, `stream`, `logprobs`, `post_sampling_probs`, `n_probs`, one-token limit, top-logprobs budget) stay fixed in code. Timeout is configurable (default 30 s), no redirects or retries on failed HTTP calls. `reqwest` has no TLS feature enabled. If a deployment exposes only the OpenAI-compatible chat gateway, configure the `/v1/chat/completions` path because native `/completion` may return 404.
- Error mapping is part of the contract: malformed JSON 400, oversized 413, wrong content type 415, invalid structure/bounds 422, backend/readout failure 502, timeout 504; always `{"error": "..."}`. `deny_unknown_fields` is intentional.
- Mock (`tests/llama_mock.py`) only recognizes the 15 exact fixture prompts; unknown prompts/mismatched grammars/candidate counts return 422. It has no model/tokenizer; token counts are synthetic.
- `Containerfile` builds a `scratch` image from `Cargo.toml`, `Cargo.lock`, `config.schema.json`, `src/`, and `container/r2d2.yaml` only (see `.dockerignore`); any new build input must be added there. The image's default listener comes from `/etc/r2d2/r2d2.yaml` (`server.listen: 0.0.0.0:8082`), which is the working-directory `./r2d2.yaml`; there is no listener `ENV` in the image.

## Architecture

Flow: `src/config.rs` (CLI/env/YAML resolution and schema validation) → `src/main.rs` (startup) → `src/http.rs` (single route `POST /v1/systemone`) → `src/systemone.rs` (Serde types + validation) → `src/decision.rs` (loops questions sequentially, `evaluate` pure math) → `src/prompt.rs` (prompt + letter table) → `src/llama.rs` (backend client/parser). Service is stateless across requests; previous answers never enter later prompts. Unit tests live inline beside code under `#[cfg(test)]`.

Details: `docs/architecture.md`, `docs/request-flow.md`, `docs/llama-cpp.md`, `docs/rust.md`, contracts in `api/`. When changing public JSON or backend wire format, update the matching OpenAPI file in `api/` and run `tests/check_contracts.py`.
