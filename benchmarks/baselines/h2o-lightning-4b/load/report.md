# System One load test

- Service: `h2o-lightning-4b`
- Model: `h2o-lightning-4b`
- Endpoint: `http://127.0.0.1:8083/v1/systemone`
- Suite/seed pool: `standard` / `42` (200 fixed requests, sha256 `d25ac4730674935d0b9867cba28c9dfcfbf8eb0e26fe720bbd941fcdb456dd86`)
- Requests per level: `200`
- Warmup requests: `10`
- Mode: closed-loop concurrency, no automatic retries, timeout `120.0 s`
- Started: `2026-12-24T01:26:05.403144Z`; finished: `2026-12-24T01:27:35.962536Z`

Client-side latency is measured from request send to response read on persistent HTTP connections. Token rates use usage returned by the service.

| Concurrency | Requests | Valid | Failures | Wall s | Req/s | Latency mean ms | p50 ms | p95 ms | p99 ms | Total tokens | Tokens/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 200 | 200 | 0 | 16.80 | 11.91 | 84.0 | 83.3 | 89.7 | 97.2 | 29537 | 1758.42 |
| 2 | 200 | 200 | 0 | 17.84 | 11.21 | 177.9 | 177.9 | 190.7 | 198.2 | 29537 | 1655.97 |
| 4 | 200 | 200 | 0 | 18.06 | 11.07 | 359.5 | 355.8 | 405.7 | 438.6 | 29537 | 1635.42 |
| 8 | 200 | 200 | 0 | 18.32 | 10.91 | 729.7 | 708.9 | 852.7 | 867.5 | 29537 | 1611.91 |
| 16 | 200 | 200 | 0 | 18.68 | 10.70 | 1458.4 | 1468.0 | 1604.3 | 1729.7 | 29537 | 1580.85 |
