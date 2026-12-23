"""Replay every mock interaction over HTTP and verify the resulting observations."""

import json
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from math import exp, isclose
from threading import Thread

from check_contracts import cases, compare, contract
from llama_mock import fixtures, handler


def call(address, body=None, expected=200):
    client = HTTPConnection(*address, timeout=5)
    try:
        if body is None:
            client.request("GET", "/health")
        else:
            client.request(
                "POST",
                "/v1/chat/completions",
                json.dumps(body),
                {"Content-Type": "application/json"},
            )
        response = client.getresponse()
        data = json.load(response)
        assert response.status == expected, (response.status, data)
        return data
    finally:
        client.close()


def check(address, records):
    (request, _), (response, _) = contract("systemone.yaml", "/v1/systemone")
    (_, _), (routing, schema) = contract("llama-cpp.yaml", "/v1/chat/completions")
    probes = {name: probe for name, probe, _ in records.values()}
    assert call(address) == {"status": "ok"}
    for case, body, observed, _ in cases(request, response):
        for key in reversed(body["questions"]):
            result = call(address, probes[f"{case}/{key}"])
            schema.validate(result)
            choice = result["choices"][0]
            content = choice["logprobs"]["content"][0]
            candidates = content["top_logprobs"]
            expected = observed[key]
            assert len(candidates) == len(expected["probabilities"])
            assert choice["message"]["content"] == expected["sampled"]
            assert content["token"] == expected["sampled"]
            assert result["usage"]["prompt_tokens"] == expected["input_tokens"]
            assert result["usage"]["completion_tokens"] == expected["output_tokens"]
            probabilities = {row["token"]: exp(row["logprob"]) for row in candidates}
            assert set(probabilities) == set(expected["probabilities"])
            for token, probability in expected["probabilities"].items():
                assert isclose(probabilities[token], probability, abs_tol=1e-12), (case, key, token)

    probe = probes["incident/routing"]
    compare(call(address, probe), routing, "incident/routing")
    for change in (
        {"messages": [{"role": "user", "content": "unknown"}]},
        {"top_logprobs": 2},
        {"grammar": "root ::= [ABD]"},
        {"reasoning_effort": "turbo"},
        {"max_tokens": 2},
    ):
        assert "error" in call(address, {**probe, **change}, 422)
    compare(call(address, probe), routing, "incident/routing")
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
