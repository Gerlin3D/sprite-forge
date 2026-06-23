from __future__ import annotations
from PIL import Image
from .models import AnimationConfig, FrameParams
from .effects.transform import prepare_sprite, apply_transform, RESAMPLING_MAP
from .effects.glow import create_glow_layer


def generate_frame(
    source: Image.Image,
    config: AnimationConfig,
    params: FrameParams,
) -> Image.Image:
    """Compose a single animation frame onto a transparent canvas."""
    frame = Image.new("RGBA", (config.frame_width, config.frame_height), (0, 0, 0, 0))
    resample = RESAMPLING_MAP[config.resampling]

    base_sprite = prepare_sprite(source, config)
    transformed = apply_transform(
        base_sprite,
        scale_x=params.scale_x,
        scale_y=params.scale_y,
        rotation_degrees=params.rotation_degrees,
        resample=resample,
    )

    cx = (config.frame_width - transformed.width) // 2 + int(params.translate_x)
    cy = (config.frame_height - transformed.height) // 2 + int(params.translate_y)

    if config.effects.glow.enabled and params.glow_intensity > 0:
        glow = create_glow_layer(
            transformed,
            config.effects.glow,
            intensity=params.glow_intensity,
            size=(config.frame_width, config.frame_height),
        )
        frame.alpha_composite(glow)

    frame.alpha_composite(transformed, (cx, cy))
    return frame
