#!/usr/bin/env python3
"""Read image metadata without modifying it. Requires Pillow.
Exit: 0 read/pass, 1 read failure, 2 pixel constraint mismatch.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def dimensions(value):
    try:
        width, height = value.lower().split("x")
        return positive_int(width), positive_int(height)
    except (ValueError, argparse.ArgumentTypeError):
        raise argparse.ArgumentTypeError("use positive WIDTHxHEIGHT pixels") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--min-long-edge", type=positive_int)
    parser.add_argument("--min-width", type=positive_int)
    parser.add_argument("--min-height", type=positive_int)
    parser.add_argument("--exact-size", type=dimensions)
    args = parser.parse_args()
    try:
        from PIL import Image
    except ImportError:
        print(json.dumps({"error": "Pillow is required in the active Python environment."}))
        return 1
    path = args.image.expanduser().resolve()
    try:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            image.load()
            stored_width, stored_height = image.size
            orientation = int(image.getexif().get(274, 1))
            width, height = image.size
            if orientation in (5, 6, 7, 8):
                width, height = height, width
            checks = {}
            if args.min_long_edge is not None:
                checks["min_long_edge"] = max(width, height) >= args.min_long_edge
            if args.min_width is not None:
                checks["min_width"] = width >= args.min_width
            if args.min_height is not None:
                checks["min_height"] = height >= args.min_height
            if args.exact_size is not None:
                checks["exact_size"] = (width, height) == args.exact_size
            report = {
                "path": str(path), "format": image.format,
                "stored_width": stored_width, "stored_height": stored_height,
                "exif_orientation": orientation,
                "display_width": width, "display_height": height,
                "megapixels": round(width * height / 1000000, 4),
                "mode": image.mode,
                "has_alpha_or_transparency": "A" in image.getbands() or "transparency" in image.info,
                "has_icc_profile": bool(image.info.get("icc_profile")),
                "dpi_metadata": image.info.get("dpi"),
                "frames": getattr(image, "n_frames", 1),
                "bytes": path.stat().st_size, "sha256": digest.hexdigest(),
                "constraints": {"min_long_edge": args.min_long_edge,
                    "min_width": args.min_width, "min_height": args.min_height,
                    "exact_size": args.exact_size},
                "checks": checks, "target_met": all(checks.values()) if checks else None,
                "scope": "Pixel metadata only; does not certify realism, sharpness or native generation. Animated files use the first frame.",
            }
        print(json.dumps(report, indent=2))
        return 0 if not checks or all(checks.values()) else 2
    except Exception as error:
        print(json.dumps({"path": str(path), "error": str(error)}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
