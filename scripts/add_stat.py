#!/usr/bin/env python3
"""Add a Google Fonts-compliant STAT table to static TTF fonts in place.

Usage:
    python scripts/add_stat.py fonts/ttf/*.ttf

For each font file, this script inspects OS/2.usWeightClass and the italic
indicators (head.macStyle bit 1 or post.italicAngle != 0), builds a STAT
table with the wght (Weight) and ital (Italic) axes holding the single
value that describes that font, and writes the updated font back to disk.
"""

from __future__ import annotations

import glob
import sys
from collections.abc import Sequence
from io import BytesIO
from pathlib import Path
from typing import Any

from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont

ITALIC_MAC_STYLE_BIT = 1 << 1
ELIDABLE_AXIS_VALUE_NAME = 0x2


def build_axes(weight: int, is_italic: bool) -> list[dict[str, Any]]:
    """Return STAT axis definitions for one static font (wght + ital).

    Static fonts must carry a single axis value per axis, describing the
    font itself (Font Bakery: STAT_in_statics, opentype/STAT/ital_axis).
    """
    if weight >= 700:
        weight_value: dict[str, Any] = {"value": 700, "name": "Bold"}
    else:
        weight_value = {
            "value": 400,
            "name": "Regular",
            "flags": ELIDABLE_AXIS_VALUE_NAME,
            "linkedValue": 700,
        }
    if is_italic:
        italic_value: dict[str, Any] = {"value": 1, "name": "Italic"}
    else:
        italic_value = {
            "value": 0,
            "name": "Roman",
            "flags": ELIDABLE_AXIS_VALUE_NAME,
            "linkedValue": 1,
        }
    return [
        {"tag": "wght", "name": "Weight", "ordering": 0, "values": [weight_value]},
        {"tag": "ital", "name": "Italic", "ordering": 1, "values": [italic_value]},
    ]


def is_font_italic(tt_font: TTFont) -> bool:
    """Return True if the font is marked italic in head.macStyle or post.italicAngle."""
    mac_style_italic = bool(tt_font["head"].macStyle & ITALIC_MAC_STYLE_BIT)
    italic_angle_nonzero = tt_font["post"].italicAngle != 0
    return mac_style_italic or italic_angle_nonzero


def add_stat_to_font(font_path: Path) -> tuple[int, bool]:
    """Add a STAT table to a font file in place and return (weight, is_italic)."""
    buffer = BytesIO()
    with TTFont(font_path, lazy=False) as tt_font:
        weight = int(tt_font["OS/2"].usWeightClass)
        is_italic = is_font_italic(tt_font)
        buildStatTable(tt_font, build_axes(weight, is_italic), elidedFallbackName=2)
        tt_font.save(buffer)
    font_path.write_bytes(buffer.getvalue())
    return weight, is_italic


def resolve_paths(args: Sequence[str]) -> list[Path]:
    """Expand any shell globs (e.g. on Windows) and verify every file exists."""
    paths: list[Path] = []
    for arg in args:
        if glob.has_magic(arg):
            matched = sorted(Path(p) for p in glob.glob(arg) if Path(p).is_file())
            if not matched:
                raise FileNotFoundError(f"No font files matched pattern: {arg}")
            paths.extend(matched)
        else:
            path = Path(arg)
            if not path.is_file():
                raise FileNotFoundError(f"Font file not found: {arg}")
            paths.append(path)
    return paths


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point for adding STAT tables to one or more TTF files."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(
            "Error: no font files provided.\n"
            "Usage: python scripts/add_stat.py fonts/ttf/*.ttf",
            file=sys.stderr,
        )
        return 1

    try:
        font_paths = resolve_paths(args)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if not font_paths:
        print("Error: no font files to process.", file=sys.stderr)
        return 1

    for font_path in font_paths:
        weight, is_italic = add_stat_to_font(font_path)
        style = "italic" if is_italic else "roman"
        print(f"{font_path.name}: wght={weight}, ital={1 if is_italic else 0} ({style})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
