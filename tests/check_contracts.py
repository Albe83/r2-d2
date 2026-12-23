"""Validate the OpenAPI documents and their paired happy-path examples."""

import json
from math import isclose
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
        return data

    return example(op["requestBody"]), example(op["responses"]["200"])


def check():
    request, response = contract("systemone.yaml", "/v1/systemone")
    probe, readout = contract("llama-cpp.yaml", "/completion")
    observed = json.loads((ROOT / "examples/observations.json").read_text(encoding="utf-8"))
    candidates = readout["completion_probabilities"][0]["top_probs"]
    assert len(candidates) == probe["n_probs"]
    assert {c["token"]: c["prob"] for c in candidates} == observed["routing"]["probabilities"]
    assert response["model"] == request["model"]
    assert request["questions"].keys() == response["answers"].keys() == observed.keys()
    for key, question in request["questions"].items():
        answer = response["answers"][key]
        assert answer["type"] == question["type"]
        raw = observed[key]["probabilities"]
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


if __name__ == "__main__":
    check()
    print("Both OpenAPI documents, examples and decision calculations passed.")
