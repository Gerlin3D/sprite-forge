from __future__ import annotations
from pathlib import Path
from PIL import Image


def load_image(path: Path) -> Image.Image:
    if not path.exists():
        raise FileNotFoundError(f"Input image not found: {path}")

    try:
        img = Image.open(path)
        img.load()
    except Exception as exc:
        raise ValueError(f"Cannot open image {path}: {exc}") from exc

    img = img.convert("RGBA")
    return _crop_to_content(img)


def _crop_to_content(img: Image.Image) -> Image.Image:
    """Remove transparent borders, return original if fully transparent."""
    bbox = img.getbbox()
    if bbox is None:
        return img
    return img.crop(bbox)
