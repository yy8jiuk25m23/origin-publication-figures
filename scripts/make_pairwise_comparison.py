"""Create an equal-box, no-stretch comparison of two scientific figures."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def load_font(bold: bool, size: int):
    candidates = ("arialbd.ttf", "Arial Bold.ttf") if bold else ("arial.ttf", "Arial.ttf")
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


def paste_contained(canvas: Image.Image, source: Path, box: tuple[int, int, int, int]) -> None:
    x0, y0, width, height = box
    image = Image.open(source).convert("RGB")
    image = ImageOps.contain(image, (width, height), Image.Resampling.LANCZOS)
    x = x0 + (width - image.width) // 2
    y = y0 + (height - image.height) // 2
    canvas.paste(image, (x, y))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("origin", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", default="Reference vs Origin")
    parser.add_argument("--panel-width", type=int, default=1200)
    parser.add_argument("--panel-height", type=int, default=920)
    args = parser.parse_args()

    for path in (args.reference, args.origin):
        if not path.is_file():
            parser.error(f"Input image does not exist: {path}")

    margin, title_h, label_h, gap = 36, 68, 56, 28
    total_w = margin * 2 + args.panel_width * 2 + gap
    total_h = margin * 2 + title_h + label_h + args.panel_height
    canvas = Image.new("RGB", (total_w, total_h), "white")
    draw = ImageDraw.Draw(canvas)
    title_font = load_font(True, 30)
    label_font = load_font(True, 34)

    title_box = draw.textbbox((0, 0), args.title, font=title_font)
    draw.text(((total_w - title_box[2]) / 2, 20), args.title, fill="#202124", font=title_font)
    y_label = margin + title_h
    y_panel = y_label + label_h

    for index, (label, path) in enumerate((("Reference", args.reference), ("Origin", args.origin))):
        x = margin + index * (args.panel_width + gap)
        label_box = draw.textbbox((0, 0), label, font=label_font)
        draw.text((x + (args.panel_width - label_box[2]) / 2, y_label), label, fill="#202124", font=label_font)
        draw.rectangle((x, y_panel, x + args.panel_width, y_panel + args.panel_height), outline="#D0D0D0", width=2)
        paste_contained(canvas, path, (x, y_panel, args.panel_width, args.panel_height))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output)
    print(args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

