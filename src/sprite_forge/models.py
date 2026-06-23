from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class EffectParams:
    enabled: bool = False
    amplitude: float = 0.0
    phase_offset: float = 0.0


@dataclass
class GlowParams:
    enabled: bool = False
    color: str = "#FFFFFF"
    blur_radius: float = 18.0
    minimum_intensity: float = 0.45
    maximum_intensity: float = 0.9
    phase_offset: float = 0.0


@dataclass
class ScaleParams:
    enabled: bool = False
    amplitude: float = 0.025
    phase_offset: float = 0.0


@dataclass
class EffectsConfig:
    translate_x: EffectParams = field(default_factory=EffectParams)
    translate_y: EffectParams = field(default_factory=EffectParams)
    rotation: EffectParams = field(default_factory=EffectParams)
    scale: ScaleParams = field(default_factory=ScaleParams)
    glow: GlowParams = field(default_factory=GlowParams)


@dataclass
class SpritesheetConfig:
    layout: str = "horizontal"
    columns: int = 8
    spacing: int = 0


@dataclass
class AnimationConfig:
    animation_name: str
    frame_count: int
    frame_width: int
    frame_height: int
    fps: int
    padding: int
    resampling: str = "lanczos"
    effects: EffectsConfig = field(default_factory=EffectsConfig)
    spritesheet: SpritesheetConfig = field(default_factory=SpritesheetConfig)


@dataclass
class FrameParams:
    index: int
    phase: float
    translate_x: float
    translate_y: float
    rotation_degrees: float
    scale_x: float
    scale_y: float
    glow_intensity: float
