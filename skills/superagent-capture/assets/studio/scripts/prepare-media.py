#!/usr/bin/env python3
"""Prepare authorized source media inside an isolated Superagent project."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from PIL import Image
import mobile_ending

ROOT = Path(__file__).resolve().parents[1]


def supply(path, target, checksum=None):
    if checksum and hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
        raise SystemExit(f"Unexpected source checksum for {path.name}. See MEDIA.md.")
    if target.exists():
        if path.read_bytes() != target.read_bytes():
            raise SystemExit(f"Refusing to overwrite {target}. Start with a fresh project.")
        return
    target.parent.mkdir(exist_ok=True, parents=True)
    shutil.copyfile(path, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--opening", type=Path, required=True)
    parser.add_argument("--portrait", type=Path)
    args = parser.parse_args()
    if (ROOT.parent.parent / "SKILL.md").exists():
        parser.error("Run this from a project created by new-project.py.")
    with Image.open(args.opening) as img:
        if img.format != "PNG" or img.size != (1206, 2622):
            parser.error("The supplied welcome screen must be a 1206 × 2622 PNG.")
        img.verify()
    lib = json.loads((ROOT / "library.json").read_text())
    assets = ROOT / "assets"
    video = assets / "source.mp4"
    supply(args.source, video, lib["source"]["sha256"])
    supply(args.opening, ROOT / "opening/references/opening-source.png")
    supply(args.opening, assets / "opening.jpg.png")
    if args.portrait:
        supply(args.portrait, mobile_ending.ASSET, mobile_ending.SHA256)
        mobile_ending.verify_portrait_end(mobile_ending.ASSET)
    def extract(out, start, stop, *encoding):
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(video),
                        "-vf", f"trim=start_frame={start}:end_frame={stop},setpts=PTS-STARTPTS",
                        "-an", *encoding, str(out)], check=True)
    extract(ROOT / "opening/assets/preparing/%04d.png", 469, 494, "-start_number", "51")
    for module in lib["modules"]:
        name = module["id"]
        if name == "opening":
            continue
        first = module["start"]
        extract(assets / (name + ".jpg"), first, first + 1, "-frames:v", "1")
        if name in {"script-result", "proactive-message", "ending"}:
            stem = "ending-start" if name == "ending" else name
            extract(ROOT / "references" / (stem + ".png"), first, first + 1, "-frames:v", "1")
    out = assets / "superagent-ending-silent.mp4"
    extract(out, 1385, 1488, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17")
    print("Prepared local project assets. Inspect the matched cuts before delivery.")
    if not args.portrait:
        print("Portrait reflow requires its separate 103-frame master.")


if __name__ == "__main__":
    main()
