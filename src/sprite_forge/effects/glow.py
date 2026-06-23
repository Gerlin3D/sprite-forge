from __future__ import annotations
from PIL import Image, ImageFilter
from ..models import GlowParams
from ..utils.colors import hex_to_rgba


def create_glow_layer(
    sprite: Image.Image,
    params: GlowParams,
    intensity: float,
    size: tuple[int, int],
) -> Image.Image:
    """Build a glow layer the same size as the output canvas.

    Extracts the alpha channel from *sprite*, tints it with params.color,
    blurs it, and scales intensity.  Returns an RGBA image.
    """
    alpha = sprite.split()[3]

    glow_color = hex_to_rgba(params.color, alpha=0)[:3]

    colored = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    colored.paste(Image.new("RGB", sprite.size, glow_color), mask=alpha)

    blurred = colored.filter(ImageFilter.GaussianBlur(radius=params.blur_radius))

    r, g, b, a = blurred.split()
    a_scaled = a.point(lambda v: int(v * intensity))
    blurred = Image.merge("RGBA", (r, g, b, a_scaled))

    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    cx = (size[0] - blurred.width) // 2
    cy = (size[1] - blurred.height) // 2
    canvas.alpha_composite(blurred, (cx, cy))
    return canvas
