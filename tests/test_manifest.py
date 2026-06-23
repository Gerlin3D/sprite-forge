import json
from pathlib import Path
from sprite_forge.models import AnimationConfig, EffectsConfig, SpritesheetConfig
from sprite_forge.manifest_builder import build_manifest, save_manifest


def make_config() -> AnimationConfig:
    return AnimationConfig(
        animation_name="crystal-idle",
        frame_count=8,
        frame_width=400,
        frame_height=400,
        fps=10,
        padding=40,
        effects=EffectsConfig(),
        spritesheet=SpritesheetConfig(layout="horizontal"),
    )


def test_manifest_fields():
    cfg = make_config()
    m = build_manifest(cfg, "crystal-spritesheet.png", [f"frames/crystal_{i:03d}.png" for i in range(8)])
    assert m["name"] == "crystal-idle"
    assert m["frameWidth"] == 400
    assert m["frameHeight"] == 400
    assert m["frameCount"] == 8
    assert m["fps"] == 10
    assert m["layout"] == "horizontal"
    assert m["spritesheet"] == "crystal-spritesheet.png"
    assert len(m["frames"]) == 8


def test_manifest_frame_order():
    cfg = make_config()
    filenames = [f"frames/crystal_{i:03d}.png" for i in range(8)]
    m = build_manifest(cfg, "sheet.png", filenames)
    assert m["frames"][0] == "frames/crystal_000.png"
    assert m["frames"][7] == "frames/crystal_007.png"


def test_manifest_save_load(tmp_path):
    cfg = make_config()
    filenames = [f"frames/crystal_{i:03d}.png" for i in range(8)]
    manifest = build_manifest(cfg, "sheet.png", filenames)
    out = tmp_path / "manifest.json"
    save_manifest(manifest, out)
    loaded = json.loads(out.read_text(encoding="utf-8"))
    assert loaded == manifest
