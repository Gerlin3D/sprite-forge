from __future__ import annotations
from pathlib import Path
from PIL import Image
from .models import AnimationConfig


def build_spritesheet(frames: list[Image.Image], config: AnimationConfig) -> Image.Image:
    if not frames:
        raise ValueError("Cannot build spritesheet from empty frame list")

    fw, fh = frames[0].size
    for i, f in enumerate(frames):
        if f.size != (fw, fh):
            raise ValueError(
                f"Frame {i} size {f.size} differs from frame 0 size {(fw, fh)}"
            )

    layout = config.spritesheet.layout
    spacing = config.spritesheet.spacing
    n = len(frames)

    if layout == "horizontal":
        sheet_w = fw * n + spacing * (n - 1)
        sheet_h = fh
        sheet = Image.new("RGBA", (sheet_w, sheet_h), (0, 0, 0, 0))
        for i, frame in enumerate(frames):
            sheet.alpha_composite(frame, (i * (fw + spacing), 0))

    elif layout == "vertical":
        sheet_w = fw
        sheet_h = fh * n + spacing * (n - 1)
        sheet = Image.new("RGBA", (sheet_w, sheet_h), (0, 0, 0, 0))
        for i, frame in enumerate(frames):
            sheet.alpha_composite(frame, (0, i * (fh + spacing)))

    elif layout == "grid":
        cols = config.spritesheet.columns
        rows = (n + cols - 1) // cols
        sheet_w = fw * cols + spacing * (cols - 1)
        sheet_h = fh * rows + spacing * (rows - 1)
        sheet = Image.new("RGBA", (sheet_w, sheet_h), (0, 0, 0, 0))
        for i, frame in enumerate(frames):
            col = i % cols
            row = i // cols
            sheet.alpha_composite(frame, (col * (fw + spacing), row * (fh + spacing)))

    else:
        raise ValueError(f"Unknown layout: {layout!r}")

    return sheet
