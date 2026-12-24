# System One load test

- Service: `h2o-lightning-4b`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Suite/seed pool: `standard` / `42` (200 fixed requests, sha256 `d25ac4730674935d0b9867cba28c9dfcfbf8eb0e26fe720bbd941fcdb456dd86`)
- Requests per level: `200`
- Warmup requests: `10`
- Mode: closed-loop concurrency, no automatic retries, timeout `120.0 s`
- Started: `2026-12-24T00:44:36.396570Z`; finished: `2026-12-24T00:53:40.592879Z`

Client-side latency is measured from request send to response read on persistent HTTP connections. Token rates use usage returned by the service.

| Concurrency | Requests | Valid | Failures | Wall s | Req/s | Latency mean ms | p50 ms | p95 ms | p99 ms | Total tokens | Tokens/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 200 | 200 | 0 | 106.64 | 1.88 | 533.2 | 523.1 | 645.2 | 733.0 | 29537 | 276.98 |
| 2 | 200 | 200 | 0 | 106.32 | 1.88 | 1060.8 | 1050.8 | 1221.3 | 1336.0 | 29537 | 277.82 |
| 4 | 200 | 200 | 0 | 106.75 | 1.87 | 2126.3 | 2124.4 | 2357.0 | 2521.4 | 29537 | 276.70 |
| 8 | 200 | 200 | 0 | 108.35 | 1.85 | 4304.2 | 4323.6 | 4645.0 | 4862.5 | 29537 | 272.60 |
| 16 | 200 | 200 | 0 | 111.08 | 1.80 | 8679.5 | 8793.3 | 9456.9 | 9468.4 | 29537 | 265.91 |
