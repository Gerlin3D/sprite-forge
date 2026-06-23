from __future__ import annotations
from pathlib import Path
from PIL import Image

from .models import AnimationConfig
from .image_loader import load_image
from .effects.base import compute_frame_params
from .frame_generator import generate_frame
from .spritesheet_builder import build_spritesheet
from .manifest_builder import build_manifest, save_manifest
from .preview_builder import build_preview


def run(input_path: Path, config: AnimationConfig, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = output_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    print(f"Loading image: {input_path}")
    source = load_image(input_path)
    print(f"  Source size after crop: {source.width}x{source.height}")

    name = config.animation_name
    frames: list[Image.Image] = []
    frame_filenames: list[str] = []

    print(f"Generating {config.frame_count} frames...")
    for i in range(config.frame_count):
        params = compute_frame_params(config, i)
        frame = generate_frame(source, config, params)
        filename = f"{name}_{i:03d}.png"
        frame.save(frames_dir / filename, format="PNG")
        frames.append(frame)
        frame_filenames.append(f"frames/{filename}")
        print(f"  Frame {i:03d} — tx={params.translate_x:.1f} ty={params.translate_y:.1f} "
              f"rot={params.rotation_degrees:.2f}° scale={params.scale_x:.3f} "
              f"glow={params.glow_intensity:.2f}")

    print("Building spritesheet...")
    sheet = build_spritesheet(frames, config)
    sheet_filename = f"{name}-spritesheet.png"
    sheet.save(output_dir / sheet_filename, format="PNG")
    print(f"  Spritesheet: {sheet.width}x{sheet.height} saved as {sheet_filename}")

    print("Building manifest...")
    manifest = build_manifest(config, sheet_filename, frame_filenames)
    manifest_path = output_dir / f"{name}-manifest.json"
    save_manifest(manifest, manifest_path)

    print("Building preview...")
    preview = build_preview(frames)
    preview_path = output_dir / f"{name}-preview.png"
    preview.save(preview_path, format="PNG")
    print(f"  Preview: {preview.width}x{preview.height}")

    print(f"\nDone! Output in: {output_dir}")
