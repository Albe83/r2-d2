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
python3 -m unittest discover -s benchmarks/tests -v  # offline benchmark tests
```

ChaosNLI benchmark (Python stdlib, data/results ignored):

```sh
python3 benchmarks/prepare.py
python3 benchmarks/run.py --suite smoke --seed 42 --endpoint http://127.0.0.1:8082/v1/systemone --model qwen4-35b --output benchmarks/results/baseline-smoke
python3 benchmarks/evaluate.py --input benchmarks/results/baseline-smoke
python3 benchmarks/compare.py --a benchmarks/results/baseline-smoke --b benchmarks/results/cole-v1-smoke --output benchmarks/results/comparison-smoke
```

- Python deps are not vendored; if `.venv` is missing:
  `python3 -m venv .venv && .venv/bin/python -m pip install openapi-spec-validator==0.9.0 PyYAML jsonschema`
- `check_http.py` asserts on `__debug__`: never run it with `python -O`.
- Focused Rust tests: `cargo test --locked decision::tests` (also `prompt`, `llama`, `systemone`, `http`, `config`). `cargo test --locked -- --skip loopback_` skips the only test that opens a socket. `cargo test --locked incident_prompts -- --nocapture` is the only way to see rendered prompts (server deliberately never logs request text).

## Non-obvious constraints

- Fixtures in `tests/cases/*.json` and `examples/` are the independent source of truth (`request` / `observations` / `response`). Never regenerate expected `response` values from the Rust implementation; `check_contracts.py` recomputes them and `--actual <dir>` compares saved HTTP bodies (1e-6 tolerance, missing file fails).
- Question and choice order is semantic, not cosmetic: `prompt::build` assigns labels A–Z in received order. Keep `serde_json/preserve_order` + `IndexMap`; sorting would break `choice-first`/`choice-last` and 26-choice fixtures.
- Answer math must use the returned probability distribution, not the sampled token. `llama.rs` must match candidates by exact label, require every expected letter exactly once, and tolerate only small rounding corrections; the mock deliberately samples a non-winning letter in `incident/routing`.
- Configuration precedence is CLI > env > YAML > defaults, per field. YAML is hierarchical (`server.listen`, `prompt.profile`, `llama.url`, `llama.timeout`, `llama.model`, `llama.reasoning_effort`, `llama.sampling.*`) and validated at runtime against `config.schema.json` (embedded with `include_str!`). Env names follow `R2D2_<PATH>` with underscores (e.g. `R2D2_SERVER_LISTEN`, `R2D2_PROMPT_PROFILE`, `R2D2_LLAMA_SAMPLING_TEMPERATURE`); CLI flags follow `--<path-with-dashes>` (e.g. `--server-listen`, `--prompt-profile`, `--llama-sampling-temperature`). There is no legacy `R2D2_LISTEN`. `prompt.profile` is `r2d2-v1` (default control), `cole-v1`, `colibri-v1` or `colibri-v2` (experimental user-message renderings); unknown values are rejected. Historical artifacts named `prompt-v1` correspond to `cole-v1` without any message change. File lookup is `--config` > `R2D2_CONFIG` > `./r2d2.yaml`; a missing default file is ignored, explicit/invalid files fail. Validation lives in both schema and `config.rs`: `llama.url` must be `http://` with a host and a path ending in `/chat/completions`, model non-empty, reasoning in `none|low|medium|high`, temperature ≥ 0, top_k ≥ 0, top_p/min_p in [0,1], repeat_penalty > 0, all floats finite.
- R2D2 uses only the OpenAI-compatible chat route `POST /v1/chat/completions`: it sends the prompt as a single user message with configured `model` and `reasoning_effort` (default `none`), one-letter grammar, `max_tokens: 1`, `logprobs`/`top_logprobs`, and configured sampling parameters (`temperature`, `top_k`, `top_p`, `min_p`, `repeat_penalty`). Protocol fields (`grammar`, `stream`, `logprobs`, `max_tokens`, initial top-logprobs budget `max(100, 20*labels)`, retry cap 4096) stay fixed in code. Grammar constrains sampling but not the reported logprobs, so collect every label, retry with a larger top-logprobs budget if one is missing, and renormalize over labels (never treat a missing label as zero). The server applies the model chat template. Timeout is configurable (default 30 s), no redirects or retries on failed HTTP calls (except the larger top-logprobs retry on missing labels). `reqwest` has no TLS feature enabled.
- Error mapping is part of the contract: malformed JSON 400, oversized 413, wrong content type 415, invalid structure/bounds 422, backend/readout failure 502, timeout 504; always `{"error": "..."}`. `deny_unknown_fields` is intentional.
- Mock (`tests/llama_mock.py`) serves `/health` and `POST /v1/chat/completions` only, recognizes the 15 exact fixture prompts, and returns 422 for unknown prompts or mismatched grammar/top_logprobs. It has no model/tokenizer; token counts are synthetic.
- `Containerfile` builds a `scratch` image from `Cargo.toml`, `Cargo.lock`, `config.schema.json`, `src/`, and `container/r2d2.yaml` only (see `.dockerignore`); any new build input must be added there. The image's default listener comes from `/etc/r2d2/r2d2.yaml` (`server.listen: 0.0.0.0:8082`), which is the working-directory `./r2d2.yaml`; there is no listener `ENV` in the image.

## Architecture

Flow: `src/config.rs` (CLI/env/YAML resolution and schema validation) → `src/main.rs` (startup) → `src/http.rs` (single route `POST /v1/systemone`) → `src/systemone.rs` (Serde types + validation) → `src/decision.rs` (loops questions sequentially, `evaluate` pure math) → `src/prompt.rs` (prompt + letter table) → `src/llama.rs` (backend client/parser). Service is stateless across requests; previous answers never enter later prompts. Unit tests live inline beside code under `#[cfg(test)]`.

Details: `docs/architecture.md`, `docs/request-flow.md`, `docs/llama-cpp.md`, `docs/rust.md`, contracts in `api/`. When changing public JSON or backend wire format, update the matching OpenAPI file in `api/` and run `tests/check_contracts.py`.
