"""Replay every mock interaction over HTTP and verify the resulting observations."""

import json
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from threading import Thread

from check_contracts import cases, contract
from llama_mock import fixtures, handler


def call(address, body=None, expected=200):
    client = HTTPConnection(*address, timeout=5)
    try:
        if body is None:
            client.request("GET", "/health")
        else:
            client.request("POST", "/completion", json.dumps(body), {"Content-Type": "application/json"})
        response = client.getresponse()
        data = json.load(response)
        assert response.status == expected, (response.status, data)
        return data
    finally:
        client.close()


def check(address, records):
    (request, _), (response, _) = contract("systemone.yaml", "/v1/systemone")
    (_, _), (routing, schema) = contract("llama-cpp.yaml", "/completion")
    probes = {name: probe for name, probe, _ in records.values()}
    assert call(address) == {"status": "ok"}
    for case, body, observed, _ in cases(request, response):
        for key in reversed(body["questions"]):
            result = call(address, probes[f"{case}/{key}"])
            schema.validate(result)
            candidates = result["completion_probabilities"][0]["top_probs"]
            assert len(candidates) == len(observed[key]["probabilities"])
            assert observed[key] == {
                "sampled": result["content"],
                "input_tokens": result["tokens_evaluated"],
                "output_tokens": result["tokens_predicted"],
                "probabilities": {row["token"]: row["prob"] for row in candidates},
            }, (case, key)

    probe = probes["incident/routing"]
    assert call(address, probe) == routing
    for change in ({"prompt": "unknown"}, {"n_probs": 2}, {"grammar": "root ::= [ABD]"},
                   {"post_sampling_probs": False}, {"n_predict": 2}):
        assert "error" in call(address, {**probe, **change}, 422)
    assert call(address, probe) == routing
    print(f"Passed {len(probes)} prompts, replay and negative checks.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    schema, records = fixtures()
    with ThreadingHTTPServer(("127.0.0.1", 0), handler(schema, records)) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            check(server.server_address, records)
        finally:
            server.shutdown()
            thread.join()
