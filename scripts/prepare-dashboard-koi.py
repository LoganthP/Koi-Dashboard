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
from pathlib import Path
from typing import Any

from PIL import Image, ImageSequence

from generate_evolution import scale_language_assignments

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "koi" / "koi.gif"
TARGET = ROOT / "koi" / "koi-dashboard.gif"
STATS = ROOT / "koi" / "evolution.json"
VIEWPORT = 320

# The original Asagi artwork faces upper-right. These coordinates describe
# only its existing body, after the same 320px centering crop used previously.
# Tail, head/eyes, dorsal and pectoral fins are deliberately outside this mask.
BODY_TAIL = (104.0, 190.0)
BODY_HEAD = (263.0, 108.0)
SCALE_PITCH = 4.6
SCALE_RADIUS = 2.05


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
    """Locate existing scale-sized patches inside the original koi body."""
    rgba = image.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size

    dx = BODY_HEAD[0] - BODY_TAIL[0]
    dy = BODY_HEAD[1] - BODY_TAIL[1]
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux

    cells: list[list[tuple[int, int]]] = []
    step_count = 34
    for step in range(step_count):
        t = 0.075 + step * 0.025
        center_x = BODY_TAIL[0] + dx * t
        center_y = BODY_TAIL[1] + dy * t
        body_radius = 6.0 + 18.0 * math.sin(math.pi * t) ** 0.72
        stagger = SCALE_PITCH / 2 if step % 2 else 0.0
        row_limit = int((body_radius - 2.5) / SCALE_PITCH)

        for row in range(-row_limit, row_limit + 1):
            offset = row * SCALE_PITCH + stagger
            if abs(offset) > body_radius - 2.5:
                continue
            sx = center_x + nx * offset
            sy = center_y + ny * offset
            patch: list[tuple[int, int]] = []
            radius_sq = SCALE_RADIUS * SCALE_RADIUS

            for py in range(max(0, math.floor(sy - SCALE_RADIUS)), min(height, math.ceil(sy + SCALE_RADIUS + 1))):
                for px in range(max(0, math.floor(sx - SCALE_RADIUS)), min(width, math.ceil(sx + SCALE_RADIUS + 1))):
                    if (px - sx) ** 2 + (py - sy) ** 2 > radius_sq:
                        continue
                    red, green, blue, alpha = pixels[px, py]
                    if alpha < 128 or max(red, green, blue) < 62:
                        continue
                    # The original orange/red fins and tail remain untouched.
                    if red > green * 1.42 and green < 160 and blue < 155:
                        continue
                    # Keep the original dark linework, eye details and outlines.
                    if max(red, green, blue) - min(red, green, blue) < 8 and max(red, green, blue) < 100:
                        continue
                    patch.append((px, py))

            if len(patch) >= 4:
                cells.append(patch)

    # The same source pixel must never be assigned to two neighboring scales.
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
