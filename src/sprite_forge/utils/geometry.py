from __future__ import annotations
import math


def fit_size(
    src_width: int,
    src_height: int,
    frame_width: int,
    frame_height: int,
    padding: int,
) -> tuple[int, int]:
    """Return (w, h) that fits src proportionally inside frame minus padding."""
    available_w = frame_width - 2 * padding
    available_h = frame_height - 2 * padding
    if available_w <= 0 or available_h <= 0:
        raise ValueError(
            f"Padding {padding} is too large for frame {frame_width}x{frame_height}"
        )
    ratio = min(available_w / src_width, available_h / src_height)
    return (max(1, int(src_width * ratio)), max(1, int(src_height * ratio)))


def diagonal_size(width: int, height: int) -> float:
    return math.sqrt(width ** 2 + height ** 2)


def expand_for_rotation(width: int, height: int, max_rotation_degrees: float) -> tuple[int, int]:
    """Return minimum canvas size so object with given max rotation never clips."""
    diag = math.ceil(diagonal_size(width, height))
    return (diag, diag)
