from validate_comfy_workflow import validate_workflow


def test_valid_minimal_workflow():
    workflow = {
        "1": {"class_type": "CheckpointLoader", "inputs": {}},
        "2": {"class_type": "KSampler", "inputs": {"model": ["1", 0]}},
    }
    errors, warnings = validate_workflow(workflow, version=None, workflow_type=None)
    assert errors == []


def test_dangling_link_detected():
    workflow = {
        "1": {"class_type": "KSampler", "inputs": {"model": ["missing-node", 0]}},
    }
    errors, _ = validate_workflow(workflow, version=None, workflow_type=None)
    assert any("missing upstream node" in e for e in errors)


def test_missing_class_type_detected():
    workflow = {"1": {"inputs": {}}}
    errors, _ = validate_workflow(workflow, version=None, workflow_type=None)
    assert any("missing class_type" in e for e in errors)


def test_audio_only_requires_nodes():
    workflow = {
        "1": {"class_type": "CheckpointLoader", "inputs": {}},
    }
    errors, _ = validate_workflow(workflow, version=None, workflow_type="audio_only")
    assert any("audio_only" in e and "missing required" in e for e in errors)


def test_audio_only_passes_with_required_nodes():
    workflow = {
        "1": {"class_type": "LTXVAudioOnlyModel", "inputs": {}},
        "2": {"class_type": "LTXVAudioOnlyEmptyVideoLatent", "inputs": {}},
    }
    errors, _ = validate_workflow(workflow, version=None, workflow_type="audio_only")
    assert errors == []


def test_version_mismatch_detected():
    workflow = {
        "1": {"class_type": "CheckpointLoader", "inputs": {"ckpt_name": "ltx-2.5-22b-dev-transformer-bf16.safetensors"}},
    }
    errors, _ = validate_workflow(workflow, version="2.3", workflow_type=None)
    assert any("2.5-line file marker" in e or "file marker" in e for e in errors)
