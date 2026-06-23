import pytest
from PIL import Image
from sprite_forge.models import AnimationConfig, EffectsConfig, SpritesheetConfig
from sprite_forge.spritesheet_builder import build_spritesheet


def make_frames(n: int, w: int = 100, h: int = 100) -> list[Image.Image]:
    return [Image.new("RGBA", (w, h), (i * 10, 0, 0, 255)) for i in range(n)]


def make_config(layout="horizontal", spacing=0, columns=4) -> AnimationConfig:
    return AnimationConfig(
        animation_name="test",
        frame_count=8,
        frame_width=100,
        frame_height=100,
        fps=10,
        padding=10,
        effects=EffectsConfig(),
        spritesheet=SpritesheetConfig(layout=layout, spacing=spacing, columns=columns),
    )


def test_horizontal_sheet_size():
    frames = make_frames(8, 100, 100)
    sheet = build_spritesheet(frames, make_config("horizontal"))
    assert sheet.size == (800, 100)


def test_horizontal_with_spacing():
    frames = make_frames(4, 100, 100)
    sheet = build_spritesheet(frames, make_config("horizontal", spacing=4))
    assert sheet.size == (4 * 100 + 3 * 4, 100)


def test_vertical_sheet_size():
    frames = make_frames(4, 100, 100)
    sheet = build_spritesheet(frames, make_config("vertical"))
    assert sheet.size == (100, 400)


def test_grid_sheet_size():
    frames = make_frames(6, 100, 100)
    sheet = build_spritesheet(frames, make_config("grid", columns=4))
    # 4 columns, 2 rows
    assert sheet.size == (400, 200)


def test_sheet_is_rgba():
    sheet = build_spritesheet(make_frames(4), make_config())
    assert sheet.mode == "RGBA"


def test_empty_frames_raises():
    with pytest.raises(ValueError):
        build_spritesheet([], make_config())


def test_mismatched_frame_sizes_raises():
    frames = [Image.new("RGBA", (100, 100)), Image.new("RGBA", (200, 100))]
    with pytest.raises(ValueError, match="size"):
        build_spritesheet(frames, make_config())
