from prompt_lint import lint_prompt


def test_clean_prompt_passes():
    result = lint_prompt(
        'A woman lowers her hands and goes still. Medium close-up, slow '
        'push-in that settles. Soft window light from screen-left. '
        'Sound: room tone, near-silence, no score.'
    )
    assert result.ok
    assert result.errors == []


def test_adjective_stacking_fails():
    result = lint_prompt(
        "epic cinematic shot, beautiful stunning breathtaking hyperrealistic 8k masterpiece"
    )
    assert not result.ok
    assert any("adjective-stacking" in e for e in result.errors)


def test_empty_prompt_fails():
    result = lint_prompt("")
    assert not result.ok
    assert "prompt is empty" in result.errors


def test_missing_sound_field_warns_not_errors():
    result = lint_prompt("A man walks across a plain grey room. Static wide shot.")
    assert result.ok
    assert any("sound" in w.lower() for w in result.warnings)


def test_explicit_missing_sound_field_errors():
    result = lint_prompt("A man walks across a room.", has_sound_field=False)
    assert not result.ok


def test_unquoted_dialogue_errors():
    result = lint_prompt(
        "A man turns to the camera and says something reassuring. Medium shot."
    )
    assert not result.ok
    assert any("unquoted" in e for e in result.errors)


def test_multi_beat_marker_warns():
    result = lint_prompt(
        'She opens the door, then she crosses the room, then she sits down. '
        'Sound: room tone.'
    )
    assert any("sequential-beat" in w for w in result.warnings)
