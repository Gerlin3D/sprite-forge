from __future__ import annotations
import math
from PIL import Image
from ..models import AnimationConfig
from ..utils.geometry import fit_size


RESAMPLING_MAP = {
    "lanczos": Image.Resampling.LANCZOS,
    "bicubic": Image.Resampling.BICUBIC,
    "nearest": Image.Resampling.NEAREST,
}


def prepare_sprite(
    source: Image.Image,
    config: AnimationConfig,
) -> Image.Image:
    """Fit source into frame, shrinking further if rotation would cause clipping."""
    resample = RESAMPLING_MAP[config.resampling]
    max_rot = abs(config.effects.rotation.amplitude) if config.effects.rotation.enabled else 0.0

    fit_w, fit_h = fit_size(
        source.width, source.height,
        config.frame_width, config.frame_height,
        config.padding,
    )

    if max_rot > 0:
        diag = math.ceil(math.sqrt(fit_w ** 2 + fit_h ** 2))
        extra = max(0, (diag - min(fit_w, fit_h)) // 2)
        available_w = config.frame_width - 2 * config.padding - 2 * extra
        available_h = config.frame_height - 2 * config.padding - 2 * extra
        if available_w > 0 and available_h > 0:
            ratio = min(available_w / source.width, available_h / source.height)
            fit_w = max(1, int(source.width * ratio))
            fit_h = max(1, int(source.height * ratio))

    return source.resize((fit_w, fit_h), resample)


def apply_transform(
    sprite: Image.Image,
    scale_x: float,
    scale_y: float,
    rotation_degrees: float,
    resample: Image.Resampling,
) -> Image.Image:
    """Scale and rotate sprite; rotation uses BICUBIC (LANCZOS unsupported by Pillow rotate)."""
    w = max(1, int(sprite.width * scale_x))
    h = max(1, int(sprite.height * scale_y))
    transformed = sprite.resize((w, h), resample)

    if rotation_degrees != 0.0:
        transformed = transformed.rotate(
            rotation_degrees,
            resample=Image.Resampling.BICUBIC,
            expand=True,
        )

    return transformed
