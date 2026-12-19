#!/usr/bin/env python3
"""Color only the scales of the original upstream Asagi koi animation.

The upstream GIF is the artwork source. This script never draws, resizes,
redesigns, or replaces the fish silhouette; it only tints existing body pixels.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import math
import statistics
from pathlib import Path
from typing import Any

from PIL import Image, ImageSequence

from generate_evolution import scale_language_assignments

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "koi" / "koi.gif"
TARGET = ROOT / "koi" / "koi-dashboard.gif"
STATS = ROOT / "koi" / "evolution.json"
VIEWPORT = 320

# Scale cells are located from the original frame's non-orange body pixels,
# using their principal axis. This adapts to small per-frame swimming motion.
SCALE_PITCH = 4.8
SCALE_RADIUS = 2.15


def parse_color(value: str) -> tuple[int, int, int]:
    value = str(value or "").strip()
    if len(value) != 7 or not value.startswith("#"):
        raise ValueError(f"Invalid language color: {value!r}")
    try:
        return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))
    except ValueError as error:
        raise ValueError(f"Invalid language color: {value!r}") from error


def centered_frame(frame: Image.Image, viewport: int = VIEWPORT) -> Image.Image:
    """Use the exact original dashboard crop; do not rescale the fish."""
    rgba = frame.convert("RGBA")
    bounds = rgba.getchannel("A").getbbox()
    if not bounds:
        return Image.new("RGBA", (viewport, viewport), (0, 0, 0, 0))
    left, top, right, bottom = bounds
    center_x = (left + right) / 2
    center_y = (top + bottom) / 2
    crop_box = (
        round(center_x - viewport / 2),
        round(center_y - viewport / 2),
        round(center_x + viewport / 2),
        round(center_y + viewport / 2),
    )
    return rgba.crop(crop_box)


def _scale_cells(image: Image.Image) -> list[list[tuple[int, int]]]:
    """Find scale-sized patches in the original body without drawing new geometry."""
    rgba = image.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size
    body_pixels: list[tuple[int, int, int, int]] = []

    for y in range(height):
        for x in range(width):
            red, green, blue, alpha = pixels[x, y]
            if alpha < 128 or max(red, green, blue) < 90:
                continue
            # The source Asagi's orange/red fins and tail are not body scales.
            if red > green * 1.35 and green < 175 and blue < 170:
                continue
            # Preserve dark linework, eye details and outlines.
            if max(red, green, blue) - min(red, green, blue) < 8 and max(red, green, blue) < 125:
                continue
            body_pixels.append((x, y, red, green))

    if len(body_pixels) < 80:
        return []

    # PCA finds the long axis of the original body from the actual artwork,
    # rather than relying on a newly drawn or fixed-position fish template.
    mean_x = sum(point[0] for point in body_pixels) / len(body_pixels)
    mean_y = sum(point[1] for point in body_pixels) / len(body_pixels)
    covariance_xx = sum((point[0] - mean_x) ** 2 for point in body_pixels) / len(body_pixels)
    covariance_yy = sum((point[1] - mean_y) ** 2 for point in body_pixels) / len(body_pixels)
    covariance_xy = sum((point[0] - mean_x) * (point[1] - mean_y) for point in body_pixels) / len(body_pixels)
    angle = 0.5 * math.atan2(2 * covariance_xy, covariance_xx - covariance_yy)
    ux, uy = math.cos(angle), math.sin(angle)
    # Standardize the direction: tail-to-head runs toward the upper-right.
    if ux < 0:
        ux, uy = -ux, -uy
    if uy > 0:
        ux, uy = -ux, -uy
    nx, ny = -uy, ux

    projected = []
    for x, y, _red, _green in body_pixels:
        rx, ry = x - mean_x, y - mean_y
        along = rx * ux + ry * uy
        across = rx * nx + ry * ny
        projected.append((along, across, x, y))

    min_along = min(point[0] for point in projected)
    max_along = max(point[0] for point in projected)
    if max_along - min_along < 45:
        return []

    def percentile(values: list[float], fraction: float) -> float:
        ordered = sorted(values)
        index = min(len(ordered) - 1, max(0, round((len(ordered) - 1) * fraction)))
        return ordered[index]

    cells: list[list[tuple[int, int]]] = []
    step_index = 0
    along = min_along + 8.0
    while along < max_along - 12.0:
        strip = [point[1] for point in projected if abs(point[0] - along) <= 4.2]
        if len(strip) >= 10:
            low = percentile(strip, 0.10)
            high = percentile(strip, 0.90)
            center = (low + high) / 2
            half_width = (high - low) / 2
            row_limit = int((half_width - SCALE_RADIUS - 0.8) / SCALE_PITCH)
            stagger = SCALE_PITCH / 2 if step_index % 2 else 0.0

            for row in range(-row_limit, row_limit + 1):
                across = center + row * SCALE_PITCH + stagger
                if abs(across - center) > half_width - SCALE_RADIUS:
                    continue
                center_x = mean_x + ux * along + nx * across
                center_y = mean_y + uy * along + ny * across
                patch = [
                    (x, y)
                    for p_along, p_across, x, y in projected
                    if (p_along - along) ** 2 + (p_across - across) ** 2 <= SCALE_RADIUS ** 2
                ]
                if len(patch) >= 4:
                    cells.append(patch)

        step_index += 1
        along += SCALE_PITCH

    # A source pixel can belong to one scale only.
    occupied: set[tuple[int, int]] = set()
    unique_cells: list[list[tuple[int, int]]] = []
    for patch in cells:
        fresh = [point for point in patch if point not in occupied]
        if len(fresh) >= 4:
            unique_cells.append(fresh)
            occupied.update(fresh)
    return unique_cells

def _tint_pixel(original: tuple[int, int, int, int], target: tuple[int, int, int]) -> tuple[int, int, int, int]:
    red, green, blue, alpha = original
    hue, saturation, _ = colorsys.rgb_to_hsv(*(channel / 255 for channel in target))
    _, _, brightness = colorsys.rgb_to_hsv(red / 255, green / 255, blue / 255)
    # Preserve the source pixel's light/shadow, but use the actual GitHub hue.
    saturation = max(0.48, min(0.90, saturation))
    brightness = max(0.34, min(1.0, brightness * 1.04))
    tinted = colorsys.hsv_to_rgb(hue, saturation, brightness)
    # A small source-color blend retains the original Asagi texture.
    result = tuple(
        max(0, min(255, round(0.86 * tinted[index] * 255 + 0.14 * original[index])))
        for index in range(3)
    )
    return (*result, alpha)


def recolor_scale_pixels(image: Image.Image, languages: list[dict[str, Any]]) -> tuple[Image.Image, int]:
    """Tint only existing scale pixels; alpha, silhouette and all other pixels stay fixed."""
    if not languages:
        raise ValueError("No language data was supplied; refusing to publish an uncolored koi.")
    for language in languages:
        parse_color(language.get("color", ""))

    source = image.convert("RGBA")
    output = source.copy()
    cells = _scale_cells(source)
    if len(cells) < len(languages):
        raise RuntimeError(
            f"Only {len(cells)} original body scale patches were detected for "
            f"{len(languages)} languages; refusing to omit language colors."
        )

    assignments = scale_language_assignments(languages, len(cells))
    pixels = output.load()
    for patch, language_index in zip(cells, assignments):
        target = parse_color(languages[language_index]["color"])
        for x, y in patch:
            pixels[x, y] = _tint_pixel(pixels[x, y], target)

    if source.getchannel("A").tobytes() != output.getchannel("A").tobytes():
        raise AssertionError("Scale recoloring changed the original fish silhouette.")
    return output, len(cells)


def _gif_frame(rgba: Image.Image) -> Image.Image:
    """Encode transparency without changing the original fish geometry."""
    alpha = rgba.getchannel("A")
    indexed = rgba.convert("RGB").quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    palette = indexed.getpalette() or []
    palette = (palette + [0] * 768)[:768]
    palette[765:768] = [255, 0, 255]
    indexed.putpalette(palette)
    transparent_mask = alpha.point(lambda value: 255 if value == 0 else 0)
    indexed.paste(255, mask=transparent_mask)
    return indexed


def prepare_dashboard_gif(source_path: Path, target_path: Path, stats: dict[str, Any]) -> tuple[int, int]:
    if not source_path.exists():
        raise SystemExit(f"Missing original upstream koi GIF: {source_path}")
    languages = stats.get("languages") or []
    if not languages:
        raise SystemExit("The evolution snapshot contains no languages; refusing to alter the fish.")

    source = Image.open(source_path)
    frames: list[Image.Image] = []
    durations: list[int] = []
    scale_count = 0

    for frame in ImageSequence.Iterator(source):
        centered = centered_frame(frame)
        colored, count = recolor_scale_pixels(centered, languages)
        scale_count = max(scale_count, count)
        frames.append(_gif_frame(colored))
        durations.append(frame.info.get("duration", source.info.get("duration", 70)))

    if not frames:
        raise SystemExit("The original koi GIF contained no frames.")

    frames[0].save(
        target_path,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        transparency=255,
        disposal=2,
        optimize=False,
    )
    return len(frames), scale_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Recolor only the original Asagi koi scales.")
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--target", type=Path, default=TARGET)
    parser.add_argument("--stats", type=Path, default=STATS)
    args = parser.parse_args()

    if not args.stats.exists():
        raise SystemExit(f"Missing language/contribution snapshot: {args.stats}")
    stats = json.loads(args.stats.read_text(encoding="utf-8"))
    frame_count, scale_count = prepare_dashboard_gif(args.source, args.target, stats)
    print(
        f"Created {args.target} by recoloring {scale_count} existing scale patches "
        f"across {frame_count} original frames; fish silhouette, fins, tail and animation preserved."
    )


if __name__ == "__main__":
    main()
