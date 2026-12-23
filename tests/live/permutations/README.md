# Permutation run against the live llama.cpp chat endpoint

Raw HTTP request and response bodies captured on 2026-12-23 against the local
`POST /v1/chat/completions` backend. Request files contain the exact JSON bytes
sent; response files contain the exact JSON bytes received. No normalization was
applied to the saved files.

- Endpoint: `http://127.0.0.1:8080/v1/chat/completions`
- Model sent in request: `r2d2` (the backend responds with its loaded alias)
- `stream=false`, `max_tokens=1`, `reasoning_effort="none"`
- `logprobs=true`, `top_logprobs=max(100, 20 * alternatives)`
- `grammar="root ::= [<labels>]"` with labels assigned A, B, C, ... in the
  permuted order shown in `manifest.json`
- Sampling: `temperature=1.0`, `top_k=0`, `top_p=1.0`, `min_p=0.0`,
  `repeat_penalty=1.0`

## Cases

| Prefix | Source | Question | Permutations |
| --- | --- | --- | --- |
| `routing` | `examples/request.json` | `routing` | all 6 permutations of `sre`, `developer`, `helpdesk` |
| `queue` | `tests/cases/choice-first.json` | `queue` | all 2 permutations of `zulu`, `alpha` |
| `mixed-unicode-coda` | `tests/cases/mixed-unicode.json` | `coda/IT` | all 6 permutations of `utenti`, `reti`, `sviluppo` |
| `choice-26` | `tests/cases/choice-26.json` | `target` | 4 permutations of 26 queues: forward, reverse, rotate by 1, rotate by 13 |

## Files

- `manifest.json`: capture metadata, mapping from response labels to semantic
  keys, permutation order, endpoint settings, HTTP status, file paths.
- `requests/<id>.json`: raw request body for that permutation.
- `responses/<id>.json`: raw response body for that permutation.
