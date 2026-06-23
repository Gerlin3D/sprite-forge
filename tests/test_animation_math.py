import math
import pytest
from sprite_forge.models import AnimationConfig, EffectsConfig, EffectParams, ScaleParams, GlowParams, SpritesheetConfig
from sprite_forge.effects.base import compute_frame_params


def make_config(
    frame_count=8,
    tx_amp=0.0, ty_amp=10.0, rot_amp=4.0,
    scale_amp=0.025, scale_offset=math.pi / 2,
    glow_min=0.45, glow_max=0.9, glow_offset=math.pi / 2,
) -> AnimationConfig:
    return AnimationConfig(
        animation_name="test",
        frame_count=frame_count,
        frame_width=400,
        frame_height=400,
        fps=10,
        padding=40,
        effects=EffectsConfig(
            translate_x=EffectParams(enabled=True, amplitude=tx_amp),
            translate_y=EffectParams(enabled=True, amplitude=ty_amp),
            rotation=EffectParams(enabled=True, amplitude=rot_amp),
            scale=ScaleParams(enabled=True, amplitude=scale_amp, phase_offset=scale_offset),
            glow=GlowParams(
                enabled=True,
                minimum_intensity=glow_min,
                maximum_intensity=glow_max,
                phase_offset=glow_offset,
            ),
        ),
        spritesheet=SpritesheetConfig(),
    )


def test_phase_starts_at_zero():
    config = make_config()
    p = compute_frame_params(config, 0)
    assert p.phase == pytest.approx(0.0)


def test_phase_full_cycle():
    """Phases span [0, 2π) and the last frame does not reach 2π (no duplicate)."""
    config = make_config(frame_count=8)
    phases = [compute_frame_params(config, i).phase for i in range(8)]
    assert phases[0] == pytest.approx(0.0)
    assert phases[-1] == pytest.approx(2 * math.pi * 7 / 8)
    assert phases[-1] < 2 * math.pi


def test_seamless_cycle_translate_y():
    """Frame 0 and the frame after the last should produce the same ty (seamless loop)."""
    config = make_config(ty_amp=10.0)
    n = config.frame_count
    ty_0 = compute_frame_params(config, 0).translate_y
    # virtual "frame n" would be phase=2π → sin=0 → same as frame 0
    ty_virtual_next = math.sin(2 * math.pi) * 10.0
    assert ty_0 == pytest.approx(ty_virtual_next, abs=1e-9)


def test_scale_range():
    """Scale stays within [1 - amplitude, 1 + amplitude]."""
    config = make_config(scale_amp=0.025)
    scales = [compute_frame_params(config, i).scale_x for i in range(8)]
    assert all(0.974 <= s <= 1.026 for s in scales)


def test_glow_intensity_range():
    """Glow intensity stays within [min_intensity, max_intensity]."""
    config = make_config(glow_min=0.45, glow_max=0.9)
    intensities = [compute_frame_params(config, i).glow_intensity for i in range(8)]
    assert all(0.44 <= g <= 0.91 for g in intensities)


def test_rotation_range():
    """Rotation stays within [-amplitude, +amplitude] degrees."""
    config = make_config(rot_amp=4.0)
    rotations = [compute_frame_params(config, i).rotation_degrees for i in range(8)]
    assert all(-4.01 <= r <= 4.01 for r in rotations)


def test_disabled_effects_are_zero():
    config = AnimationConfig(
        animation_name="test",
        frame_count=8,
        frame_width=400,
        frame_height=400,
        fps=10,
        padding=40,
        effects=EffectsConfig(),
        spritesheet=SpritesheetConfig(),
    )
    for i in range(8):
        p = compute_frame_params(config, i)
        assert p.translate_x == 0.0
        assert p.translate_y == 0.0
        assert p.rotation_degrees == 0.0
        assert p.scale_x == 1.0
        assert p.glow_intensity == 0.0
