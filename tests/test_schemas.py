import json
from pathlib import Path

import jsonschema
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = REPO_ROOT / "schemas"


@pytest.mark.parametrize("schema_path", sorted(SCHEMAS_DIR.glob("*.schema.json")), ids=lambda p: p.name)
def test_schema_is_valid_json_schema(schema_path):
    schema = json.loads(schema_path.read_text())
    jsonschema.Draft202012Validator.check_schema(schema)


def _load(name):
    return json.loads((SCHEMAS_DIR / name).read_text())


def test_generation_request_valid_t2v():
    schema = _load("generation-request.schema.json")
    instance = {
        "model": "ltx-2-3-fast",
        "mode": "t2v",
        "prompt": "A quiet street at dawn.",
        "resolution": "1080p",
        "durationSeconds": 5,
    }
    jsonschema.Draft202012Validator(schema).validate(instance)


def test_generation_request_retake_requires_source_job_id():
    schema = _load("generation-request.schema.json")
    instance = {
        "model": "ltx-2-3-pro",
        "mode": "retake",
        "prompt": "Same shot, softer light.",
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft202012Validator(schema).validate(instance)


def test_generation_request_a2v_requires_1080p():
    schema = _load("generation-request.schema.json")
    instance = {
        "model": "ltx-2-3-pro",
        "mode": "a2v",
        "prompt": "Lip-synced dialogue.",
        "resolution": "4k",
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft202012Validator(schema).validate(instance)


def test_shot_contract_functional_shortcut():
    schema = _load("shot-contract.schema.json")
    instance = {
        "shotId": "shot-01",
        "functional": True,
        "functionalDescription": "Product rotates 360 degrees on a turntable.",
    }
    jsonschema.Draft202012Validator(schema).validate(instance)


def test_shot_contract_narrative_requires_all_ten_elements():
    schema = _load("shot-contract.schema.json")
    instance = {
        "shotId": "shot-02",
        "functional": False,
        "function": "opener",
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft202012Validator(schema).validate(instance)


def test_take_review_rejected_requires_flaw():
    schema = _load("take-review.schema.json")
    instance = {
        "takeId": "take-01",
        "clipId": "clip-01",
        "status": "rejected",
        "matchesBrief": False,
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft202012Validator(schema).validate(instance)
