"""Local fixture server for R2D2's llama.cpp chat completions contract."""

import argparse
import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from string import ascii_uppercase

from check_contracts import cases, contract


def render(state, question):
    """Independent reference for the user message produced by src/prompt.rs."""
    if question["type"] == "choice":
        options = [key if desc is None else f"{key} - {desc}"
                   for key, desc in question["criteria"].items()]
    elif question["type"] == "noul":
        options = ["Yes", "No"]
    else:
        options = question["criteria"]
    lines = "\n".join(f"{letter}. {text}" for letter, text in zip(ascii_uppercase, options))
    return (f"Select one option. Reply with its letter only.\n\nState:\n{state}\n\n"
            f"Question:\n{question['instructions']}\n\nOptions:\n{lines}\n\nAnswer:")


def log_probability(probability):
    if probability <= 0:
        return -1_000_000_000.0
    return math.log(probability)


def readout(observation):
    # Return candidates by probability, independently of label and sampled order.
    ranked = sorted(observation["probabilities"].items(), key=lambda item: -item[1])
    sampled = observation["sampled"]
    return {
        "choices": [
            {
                "message": {"role": "assistant", "content": sampled},
                "logprobs": {
                    "content": [
                        {
                            "token": sampled,
                            "logprob": log_probability(observation["probabilities"][sampled]),
                            "top_logprobs": [
                                {"token": token, "logprob": log_probability(probability)}
                                for token, probability in ranked
                            ],
                        }
                    ]
                },
            }
        ],
        "usage": {
            "prompt_tokens": observation["input_tokens"],
            "completion_tokens": observation["output_tokens"],
        },
    }


def fixtures():
    (request, _), (response, _) = contract("systemone.yaml", "/v1/systemone")
    (probe, schema), (_, output) = contract("llama-cpp.yaml", "/v1/chat/completions")
    records = {}
    for case, body, observations, _ in cases(request, response):
        for key, question in body["questions"].items():
            prompt = render(body["state"], question)
            if prompt in records:
                raise ValueError(f"Ambiguous prompt in {case}/{key}")
            observation = observations[key]
            count = len(observation["probabilities"])
            grammar = f"root ::= [{ascii_uppercase[:count]}]"
            top_logprobs = max(100, 20 * count)
            expected = dict(
                probe,
                messages=[{"role": "user", "content": prompt}],
                grammar=grammar,
                top_logprobs=top_logprobs,
            )
            reply = readout(observation)
            schema.validate(expected)
            output.validate(reply)
            records[prompt] = (f"{case}/{key}", expected, reply)
    return schema, records


def handler(schema, records):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, data):
            body = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/health":
                return self.reply(200, {"status": "ok"})
            self.reply(404, {"error": "Unknown route"})

        def do_POST(self):
            if self.path != "/v1/chat/completions":
                return self.reply(404, {"error": "Unknown route"})
            if self.headers.get_content_type() != "application/json":
                return self.reply(415, {"error": "Expected application/json"})
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 2 * 1024 * 1024:
                    return self.reply(400, {"error": "Invalid Content-Length"})
                body = json.loads(self.rfile.read(size))
            except ValueError:
                return self.reply(400, {"error": "Invalid JSON"})

            error = next(schema.iter_errors(body), None)
            if error:
                return self.reply(422, {"error": error.message, "path": error.json_path})
            prompt = body["messages"][0]["content"]
            record = records.get(prompt)
            if record is None:
                return self.reply(422, {"error": "No fixture matches this prompt"})
            name, expected, reply = record
            for field in ("grammar", "top_logprobs"):
                if body[field] != expected[field]:
                    return self.reply(422, {"error": f"Expected {field} = {expected[field]}"})
            self.log_message("fixture %s", name)
            self.reply(200, reply)

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8081)
    parser.add_argument("--print-request", metavar="CASE/QUESTION")
    args = parser.parse_args()
    schema, records = fixtures()
    if args.print_request:
        for name, request, _ in records.values():
            if name == args.print_request:
                print(json.dumps(request, indent=2, ensure_ascii=False))
                return
        parser.error("Choose one of " + ", ".join(row[0] for row in records.values()))

    with ThreadingHTTPServer(("127.0.0.1", args.port), handler(schema, records)) as server:
        print(f"llama.cpp mock on http://127.0.0.1:{server.server_port} ({len(records)} prompts)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
