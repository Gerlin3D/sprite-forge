from __future__ import annotations
from PIL import Image, ImageDraw, ImageFont


PREVIEW_SPACING = 8
LABEL_HEIGHT = 16
BACKGROUND = (40, 40, 40, 255)
LABEL_COLOR = (220, 220, 220, 255)


def build_preview(frames: list[Image.Image]) -> Image.Image:
    """Arrange frames in a contact sheet with frame index labels."""
    if not frames:
        raise ValueError("No frames to preview")

    fw, fh = frames[0].size
    n = len(frames)

    total_w = (fw + PREVIEW_SPACING) * n - PREVIEW_SPACING
    total_h = fh + LABEL_HEIGHT + PREVIEW_SPACING

    preview = Image.new("RGBA", (total_w, total_h), BACKGROUND)
    draw = ImageDraw.Draw(preview)

    try:
        font = ImageFont.load_default(size=12)
    except TypeError:
        font = ImageFont.load_default()

    for i, frame in enumerate(frames):
        x = i * (fw + PREVIEW_SPACING)
        preview.alpha_composite(frame, (x, 0))
        label = str(i)
        draw.text((x + fw // 2, fh + 2), label, fill=LABEL_COLOR, font=font, anchor="mt")

    return preview
