"""Validate the OpenAPI documents and their paired happy-path examples."""

import argparse
import json
from string import ascii_uppercase
from math import exp, isclose
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate

ROOT = Path(__file__).resolve().parents[1]
API = ROOT / "api"


def contract(name, path):
    spec = yaml.safe_load((API / name).read_text(encoding="utf-8"))
    validate(spec)
    validator = Draft202012Validator(spec)
    op = spec["paths"][path]["post"]

    def example(message):
        media = message["content"]["application/json"]
        if "example" in media:
            data = media["example"]
        else:
            file = API / media["examples"]["incident"]["externalValue"]
            data = json.loads(file.read_text(encoding="utf-8"))
        validator.evolve(schema=media["schema"]).validate(data)
        return data, validator.evolve(schema=media["schema"])

    return example(op["requestBody"]), example(op["responses"]["200"])


def check_case(request, observed, response):
    assert response["model"] == request["model"]
    assert request["questions"].keys() == response["answers"].keys() == observed.keys()
    for key, question in request["questions"].items():
        answer = response["answers"][key]
        assert answer["type"] == question["type"]
        raw = observed[key]["probabilities"]
        assert set(raw) == set(ascii_uppercase[:len(raw)])
        assert observed[key]["sampled"] in raw
        assert observed[key]["output_tokens"] == 1
        assert all(0 <= p <= 1 for p in raw.values())
        assert isclose(sum(raw.values()), 1)
        if question["type"] == "noul":
            assert set(raw) == {"A", "B"} and answer["noul"] == raw["A"]
            continue
        criteria = question["criteria"]
        n = len(criteria)
        assert len(raw) == n
        keys = list(criteria) if question["type"] == "choice" else list(map(str, range(n)))
        p = {name: raw[chr(65 + i)] for i, name in enumerate(keys)}
        assert answer["probabilities"] == p
        assert isclose(answer["confidence"], (n * max(p.values()) - 1) / (n - 1), abs_tol=1e-6)
        if question["type"] == "choice":
            assert answer["choice"] == max(p, key=p.get)
        else:
            assert answer["legend"] == dict(zip(keys, criteria))
            assert isclose(answer["score"], sum(int(i) * v for i, v in p.items()))
    for counter in ("input_tokens", "output_tokens"):
        assert response["usage"][counter] == sum(row[counter] for row in observed.values())


def compare(actual, expected, path):
    if isinstance(expected, dict):
        assert isinstance(actual, dict) and actual.keys() == expected.keys(), path
        for key, value in expected.items():
            compare(actual[key], value, f"{path}.{key}")
    elif isinstance(expected, list):
        assert isinstance(actual, list) and len(actual) == len(expected), path
        for index, (actual_item, expected_item) in enumerate(zip(actual, expected)):
            compare(actual_item, expected_item, f"{path}[{index}]")
    elif isinstance(expected, (float, int)):
        assert isclose(actual, expected, abs_tol=1e-6, rel_tol=0), path
    else:
        assert actual == expected, path


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def cases(request, response):
    yield "incident", request, read(ROOT / "examples/observations.json"), response
    for path in sorted((ROOT / "tests/cases").glob("*.json")):
        data = read(path)
        yield path.stem, data["request"], data["observations"], data["response"]


def check(actual_dir):
    (request, request_schema), (response, response_schema) = contract("systemone.yaml", "/v1/systemone")
    (_, _), (readout, _) = contract("llama-cpp.yaml", "/v1/chat/completions")
    count = 0
    for name, body, observed, expected in cases(request, response):
        print(f"Checking {name}")
        request_schema.validate(body)
        response_schema.validate(expected)
        check_case(body, observed, expected)
        if name == "incident":
            content = readout["choices"][0]["logprobs"]["content"][0]
            candidates = content["top_logprobs"]
            assert content["token"] == observed["routing"]["sampled"]
            assert len(candidates) == len(observed["routing"]["probabilities"])
            probabilities = {c["token"]: exp(c["logprob"]) for c in candidates}
            for token, probability in observed["routing"]["probabilities"].items():
                assert isclose(probabilities[token], probability, abs_tol=1e-6)
        if actual_dir is not None:
            actual = read(actual_dir / f"{name}.json")
            response_schema.validate(actual)
            compare(actual, expected, name)
        count += 1
    print(f"Passed {count} cases and both OpenAPI contracts.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actual", type=Path, help="Directory of response bodies from a stub-backed run")
    check(parser.parse_args().actual)
