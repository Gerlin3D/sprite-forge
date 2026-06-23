from __future__ import annotations
import json
from pathlib import Path
from .models import (
    AnimationConfig, EffectsConfig, SpritesheetConfig,
    EffectParams, GlowParams, ScaleParams,
)


def _parse_effect(data: dict) -> EffectParams:
    return EffectParams(
        enabled=bool(data.get("enabled", False)),
        amplitude=float(data.get("amplitude", 0.0)),
        phase_offset=float(data.get("phase_offset", 0.0)),
    )


def _parse_scale(data: dict) -> ScaleParams:
    return ScaleParams(
        enabled=bool(data.get("enabled", False)),
        amplitude=float(data.get("amplitude", 0.025)),
        phase_offset=float(data.get("phase_offset", 0.0)),
    )


def _parse_glow(data: dict) -> GlowParams:
    return GlowParams(
        enabled=bool(data.get("enabled", False)),
        color=str(data.get("color", "#FFFFFF")),
        blur_radius=float(data.get("blur_radius", 18.0)),
        minimum_intensity=float(data.get("minimum_intensity", 0.45)),
        maximum_intensity=float(data.get("maximum_intensity", 0.9)),
        phase_offset=float(data.get("phase_offset", 0.0)),
    )


def _parse_effects(data: dict) -> EffectsConfig:
    return EffectsConfig(
        translate_x=_parse_effect(data.get("translate_x", {})),
        translate_y=_parse_effect(data.get("translate_y", {})),
        rotation=_parse_effect(data.get("rotation", {})),
        scale=_parse_scale(data.get("scale", {})),
        glow=_parse_glow(data.get("glow", {})),
    )


def _parse_spritesheet(data: dict) -> SpritesheetConfig:
    layout = str(data.get("layout", "horizontal"))
    if layout not in ("horizontal", "vertical", "grid"):
        raise ValueError(f"Invalid spritesheet layout: {layout!r}")
    return SpritesheetConfig(
        layout=layout,
        columns=int(data.get("columns", 8)),
        spacing=int(data.get("spacing", 0)),
    )


VALID_RESAMPLING = {"lanczos", "bicubic", "nearest"}


def load_config(path: Path) -> AnimationConfig:
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Config is not valid JSON: {exc}") from exc

    required = ("animation_name", "frame_count", "frame_width", "frame_height", "fps", "padding")
    for field in required:
        if field not in raw:
            raise ValueError(f"Config is missing required field: {field!r}")

    frame_count = int(raw["frame_count"])
    frame_width = int(raw["frame_width"])
    frame_height = int(raw["frame_height"])
    fps = int(raw["fps"])
    padding = int(raw["padding"])

    if frame_count < 1:
        raise ValueError(f"frame_count must be >= 1, got {frame_count}")
    if frame_width < 1 or frame_height < 1:
        raise ValueError(f"frame dimensions must be positive, got {frame_width}x{frame_height}")
    if fps < 1:
        raise ValueError(f"fps must be >= 1, got {fps}")
    if padding < 0:
        raise ValueError(f"padding must be >= 0, got {padding}")

    resampling = str(raw.get("resampling", "lanczos")).lower()
    if resampling not in VALID_RESAMPLING:
        raise ValueError(f"resampling must be one of {VALID_RESAMPLING}, got {resampling!r}")

    return AnimationConfig(
        animation_name=str(raw["animation_name"]),
        frame_count=frame_count,
        frame_width=frame_width,
        frame_height=frame_height,
        fps=fps,
        padding=padding,
        resampling=resampling,
        effects=_parse_effects(raw.get("effects", {})),
        spritesheet=_parse_spritesheet(raw.get("spritesheet", {})),
    )
