"""Validate the structure of an Origin scientific-figure delivery bundle."""

from __future__ import annotations

import argparse
import json
import struct
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        signature = handle.read(8)
        if signature != PNG_SIGNATURE:
            raise ValueError("invalid PNG signature")
        length = struct.unpack(">I", handle.read(4))[0]
        chunk = handle.read(4)
        if chunk != b"IHDR" or length < 8:
            raise ValueError("missing PNG IHDR")
        return struct.unpack(">II", handle.read(8))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--stem", help="Require <stem>.opju/.pdf/.png")
    parser.add_argument("--min-width", type=int, default=1000)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = args.directory.resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")

    stems = [args.stem] if args.stem else sorted({p.stem for p in root.glob("*.opju")})
    failures: list[str] = []
    figures: list[dict[str, object]] = []
    if not stems:
        failures.append("no OPJU files found")

    for stem in stems:
        record: dict[str, object] = {"stem": stem}
        for suffix in (".opju", ".pdf", ".png"):
            path = root / f"{stem}{suffix}"
            if not path.is_file() or path.stat().st_size == 0:
                failures.append(f"missing or empty: {path.name}")
            else:
                record[suffix[1:]] = {"bytes": path.stat().st_size}
        pdf = root / f"{stem}.pdf"
        if pdf.is_file() and pdf.read_bytes()[:5] != b"%PDF-":
            failures.append(f"invalid PDF header: {pdf.name}")
        png = root / f"{stem}.png"
        if png.is_file():
            try:
                width, height = png_dimensions(png)
                record["png"] = {"bytes": png.stat().st_size, "width": width, "height": height}
                if width < args.min_width:
                    failures.append(f"PNG narrower than {args.min_width}px: {png.name} ({width}px)")
            except (OSError, ValueError, struct.error) as exc:
                failures.append(f"invalid PNG {png.name}: {exc}")
        figures.append(record)

    manifest = root / "manifest.json"
    if manifest.is_file():
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            failures.append(f"invalid manifest.json: {exc}")

    result = {"directory": str(root), "figures": figures, "failures": failures, "ok": not failures}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Checked {len(stems)} figure bundle(s) in {root}")
        for failure in failures:
            print(f"FAIL: {failure}")
        if not failures:
            print("PASS: required OPJU/PDF/PNG artifacts are present and structurally readable")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

