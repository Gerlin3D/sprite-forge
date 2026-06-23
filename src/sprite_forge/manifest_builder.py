from __future__ import annotations
import json
from pathlib import Path
from .models import AnimationConfig


def build_manifest(
    config: AnimationConfig,
    spritesheet_filename: str,
    frame_filenames: list[str],
) -> dict:
    return {
        "name": config.animation_name,
        "frameWidth": config.frame_width,
        "frameHeight": config.frame_height,
        "frameCount": config.frame_count,
        "fps": config.fps,
        "spritesheet": spritesheet_filename,
        "layout": config.spritesheet.layout,
        "frames": frame_filenames,
    }


def save_manifest(manifest: dict, path: Path) -> None:
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
