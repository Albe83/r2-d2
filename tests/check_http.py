"""Replay System One requests through R2D2 and the llama.cpp mock over HTTP."""

import json
import os
import subprocess
from http.client import HTTPConnection

from http.server import ThreadingHTTPServer
from threading import Thread

from check_contracts import ROOT, cases, compare, contract
from llama_mock import fixtures, handler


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
    for name, body, _, expected in cases(request, response):
        result = post(address, json.dumps(body), 200)
        schema.validate(result)
        compare(result, expected, name)
        print(name, "OK")
    errors.validate(post(address, json.dumps(dict(request, state="unknown fixture")), 502))
    for bad in [[], ["m", "s", request["questions"]], {}, dict(request, state={}),
                dict(request, model=""), dict(request, extra=True)]:
        errors.validate(post(address, json.dumps(bad), 422))
    errors.validate(post(address, "{", 400))
    errors.validate(post(address, "{}", 415, "text/plain"))
    errors.validate(post(address, json.dumps("x" * 2_200_000), 413))
    print("HTTP error responses OK")


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    schema, records = fixtures()
    with ThreadingHTTPServer(("127.0.0.1", 0), handler(schema, records)) as mock:
        thread = Thread(target=mock.serve_forever)
        thread.start()
        try:
            run(mock.server_port)
        finally:
            mock.shutdown()
            thread.join()


def run(port):
    server = subprocess.Popen(
        [ROOT / "target/debug/r2d2"],
        env=dict(os.environ, R2D2_SERVER_LISTEN="127.0.0.1:0",
                 R2D2_LLAMA_URL=f"http://127.0.0.1:{port}/v1/chat/completions"),
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        address = server.stderr.readline().strip().split("http://", 1)[1]
        check(address)
    finally:
        server.terminate()
        server.wait()


if __name__ == "__main__":
    main()
