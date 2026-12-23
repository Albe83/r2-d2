"""Start the debug binary and check the fixed responses over loopback HTTP."""

import json
import os
import subprocess
from http.client import HTTPConnection

from check_contracts import ROOT, cases, contract


def post(address, body, expected, content_type="application/json"):
    client = HTTPConnection(address, timeout=5)
    try:
        client.request("POST", "/v1/systemone", body, {"Content-Type": content_type})
        response = client.getresponse()
        assert response.status == expected, (expected, response.status)
        return json.load(response)
    finally:
        client.close()


def check(address):
    (request, _), (response, schema) = contract("systemone.yaml", "/v1/systemone")
    errors = schema.evolve(schema={"$ref": "#/components/schemas/Error"})
    for name, body, _, _ in cases(request, response):
        result = post(address, json.dumps(body), 200)
        schema.validate(result)
        assert result["model"] == body["model"]
        assert result["answers"].keys() == body["questions"].keys()
        assert result["usage"] == {"input_tokens": 0, "output_tokens": 0}
        for key, question in body["questions"].items():
            answer = result["answers"][key]
            assert answer["type"] == question["type"]
            if answer["type"] == "noul":
                assert answer["noul"] == 0.5
                continue
            if answer["type"] == "choice":
                keys = list(question["criteria"])
                assert answer["choice"] == keys[0]
            else:
                legend = {str(i): text for i, text in enumerate(question["criteria"])}
                assert answer["legend"] == legend
                assert answer["score"] == 0
                keys = list(legend)
            assert answer["confidence"] == 1
            assert answer["probabilities"] == {k: float(i == 0) for i, k in enumerate(keys)}
        print(name, "OK")

    for bad in [[], ["m", "s", request["questions"]], {}, dict(request, state={}),
                dict(request, model=""), dict(request, extra=True)]:
        errors.validate(post(address, json.dumps(bad), 422))
    errors.validate(post(address, "{", 400))
    errors.validate(post(address, "{}", 415, "text/plain"))
    errors.validate(post(address, json.dumps("x" * 2_200_000), 413))
    print("HTTP error responses OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    server = subprocess.Popen(
        [ROOT / "target/debug/r2d2"],
        env=dict(os.environ, R2D2_LISTEN="127.0.0.1:0"),
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        address = server.stderr.readline().strip().split("http://", 1)[1]
        check(address)
    finally:
        server.terminate()
        server.wait()
