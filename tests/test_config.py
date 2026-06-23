import json
import pytest
from pathlib import Path
from sprite_forge.config import load_config


def write_config(tmp_path: Path, data: dict) -> Path:
    p = tmp_path / "cfg.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


MINIMAL = {
    "animation_name": "test",
    "frame_count": 8,
    "frame_width": 400,
    "frame_height": 400,
    "fps": 10,
    "padding": 40,
}


def test_load_minimal_config(tmp_path):
    cfg = load_config(write_config(tmp_path, MINIMAL))
    assert cfg.animation_name == "test"
    assert cfg.frame_count == 8
    assert cfg.frame_width == 400
    assert cfg.fps == 10
    assert cfg.resampling == "lanczos"


def test_missing_required_field(tmp_path):
    data = {**MINIMAL}
    del data["frame_count"]
    with pytest.raises(ValueError, match="frame_count"):
        load_config(write_config(tmp_path, data))


def test_invalid_resampling(tmp_path):
    data = {**MINIMAL, "resampling": "cubic_xyz"}
    with pytest.raises(ValueError, match="resampling"):
        load_config(write_config(tmp_path, data))


def test_negative_frame_count(tmp_path):
    data = {**MINIMAL, "frame_count": 0}
    with pytest.raises(ValueError, match="frame_count"):
        load_config(write_config(tmp_path, data))


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_config(Path("nonexistent_config.json"))


def test_invalid_json(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{broken json", encoding="utf-8")
    with pytest.raises(ValueError, match="JSON"):
        load_config(p)


def test_effects_defaults_when_omitted(tmp_path):
    cfg = load_config(write_config(tmp_path, MINIMAL))
    assert cfg.effects.translate_y.enabled is False
    assert cfg.effects.glow.enabled is False


def test_glow_color_parsed(tmp_path):
    data = {**MINIMAL, "effects": {"glow": {"enabled": True, "color": "#FF0000"}}}
    cfg = load_config(write_config(tmp_path, data))
    assert cfg.effects.glow.color == "#FF0000"
    assert cfg.effects.glow.enabled is True
