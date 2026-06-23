from __future__ import annotations
import math
from ..models import AnimationConfig, FrameParams


def compute_frame_params(config: AnimationConfig, frame_index: int) -> FrameParams:
    """Compute all animation parameters for a single frame using a sine cycle."""
    n = config.frame_count
    phase = 2 * math.pi * frame_index / n

    fx = config.effects.translate_x
    fy = config.effects.translate_y
    fr = config.effects.rotation
    fs = config.effects.scale
    fg = config.effects.glow

    tx = math.sin(phase + fx.phase_offset) * fx.amplitude if fx.enabled else 0.0
    ty = math.sin(phase + fy.phase_offset) * fy.amplitude if fy.enabled else 0.0
    rot = math.sin(phase + fr.phase_offset) * fr.amplitude if fr.enabled else 0.0

    if fs.enabled:
        scale_val = 1.0 + math.sin(phase + fs.phase_offset) * fs.amplitude
    else:
        scale_val = 1.0

    if fg.enabled:
        raw = math.sin(phase + fg.phase_offset)
        mid = (fg.minimum_intensity + fg.maximum_intensity) / 2
        half = (fg.maximum_intensity - fg.minimum_intensity) / 2
        glow_intensity = mid + raw * half
    else:
        glow_intensity = 0.0

    return FrameParams(
        index=frame_index,
        phase=phase,
        translate_x=tx,
        translate_y=ty,
        rotation_degrees=rot,
        scale_x=scale_val,
        scale_y=scale_val,
        glow_intensity=glow_intensity,
    )
