#!/usr/bin/env python3
"""Prepare the dashboard assets from the upstream Git Koi Action output.

The original koi/koi.gif remains untouched for the profile README. This script:
- centers each frame into koi/koi-dashboard.gif for independent aquarium motion;
- reads the exact snapshot collected by the upstream Action;
- writes a small, public-safe koi/koi-data.json containing only language shares,
  GitHub language colors, and the total contribution count used by the renderer.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "koi" / "koi.gif"
TARGET = ROOT / "koi" / "koi-dashboard.gif"
DATA_TARGET = ROOT / "koi" / "koi-data.json"
VIEWPORT = 320


def prepare_centered_gif() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Missing upstream koi GIF: {SOURCE}")

    source = Image.open(SOURCE)
    frames = []
    durations = []

    for frame in ImageSequence.Iterator(source):
        rgba = frame.convert("RGBA")
        alpha = rgba.getchannel("A")
        bounds = alpha.getbbox()
        if bounds:
            left, top, right, bottom = bounds
            center_x = (left + right) / 2
            center_y = (top + bottom) / 2
            crop_box = (
                round(center_x - VIEWPORT / 2),
                round(center_y - VIEWPORT / 2),
                round(center_x + VIEWPORT / 2),
                round(center_y + VIEWPORT / 2),
            )
            centered = rgba.crop(crop_box)
        else:
            centered = Image.new("RGBA", (VIEWPORT, VIEWPORT), (0, 0, 0, 0))

        # Reserve palette index 255 for transparency; quantize opaque pixels to 255 colors.
        alpha = centered.getchannel("A")
        indexed = centered.convert("RGB").quantize(colors=255, method=Image.Quantize.MEDIANCUT)
        palette = indexed.getpalette() or []
        palette = (palette + [0] * 768)[:768]
        palette[765:768] = [255, 0, 255]  # unused transparent magenta entry
        indexed.putpalette(palette)
        transparent_mask = alpha.point(lambda value: 255 if value == 0 else 0)
        indexed.paste(255, mask=transparent_mask)

        frames.append(indexed)
        durations.append(frame.info.get("duration", source.info.get("duration", 70)))

    if not frames:
        raise SystemExit("The upstream koi GIF contained no frames.")

    frames[0].save(
        TARGET,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        transparency=255,
        disposal=2,
        optimize=False,
    )
    print(f"Created {TARGET} ({len(frames)} frames, {VIEWPORT}x{VIEWPORT})")


def create_dashboard_data(snapshot_path: Path) -> None:
    if not snapshot_path.exists():
        raise SystemExit(f"Missing upstream snapshot: {snapshot_path}")

    snapshot: dict[str, Any] = json.loads(snapshot_path.read_text(encoding="utf-8"))
    repositories = snapshot.get("repositories") or []
    distinct: dict[int, dict[str, Any]] = {}
    for repo in repositories:
        repo_id = int(repo["repository_id"])
        previous = distinct.get(repo_id)
        if previous is not None and previous != repo:
            raise SystemExit(f"Conflicting repository observations for ID {repo_id}")
        distinct[repo_id] = repo

    counts: dict[str, int] = {}
    for repo in distinct.values():
        if str(repo.get("visibility", "")).lower() != "public" or repo.get("is_fork"):
            continue
        language = repo.get("primary_language")
        if language:
            counts[language] = counts.get(language, 0) + 1

    eligible_count = sum(counts.values())
    shares = {
        language: count / eligible_count
        for language, count in sorted(counts.items())
    } if eligible_count else {}

    colors = snapshot.get("language_colors") or {}
    # The public dashboard needs only the colour strings, never account IDs,
    # repository IDs/names, or the full dated contribution history.
    safe_colors = {
        language: color if isinstance(color, str) else None
        for language, color in colors.items()
        if language in counts
    }

    history = snapshot.get("contribution_history") or {}
    total_contributions = sum(
        int(day.get("contribution_count", 0))
        for day in (history.get("days") or [])
    )

    payload = {
        "schema_version": 1,
        "observed_on": history.get("observed_on"),
        "total_contributions": total_contributions,
        "eligible_repository_count": eligible_count,
        "language_repository_counts": dict(sorted(counts.items())),
        "language_shares": shares,
        "language_colors": safe_colors,
    }
    DATA_TARGET.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Created {DATA_TARGET} ({eligible_count} eligible repositories, {total_contributions} contributions)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", type=Path, required=True, help="Path to the snapshot collected by the upstream Git Koi Action")
    args = parser.parse_args()
    prepare_centered_gif()
    create_dashboard_data(args.snapshot)


if __name__ == "__main__":
    main()
