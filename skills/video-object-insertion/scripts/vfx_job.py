#!/usr/bin/env python3
"""Read-only footage, environment, frame timing and insertion-job checks."""
import argparse
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, check=False)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"Command failed: {args[0]}")
    return result.stdout


def rate(value):
    if not isinstance(value, str):
        raise ValueError("fps must be a rational string, such as 24000/1001")
    value = Fraction(value)
    if value <= 0:
        raise ValueError("fps must be positive")
    return value


def integer(value, name):
    if type(value) is not int:
        raise ValueError(f"{name} must be an integer")
    return value


def resolve(base, value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("File paths must be nonempty strings")
    return (base / Path(value).expanduser()).resolve()


def timecode(value, fps, rounding="exact"):
    match = re.fullmatch(r"(\d+):(\d{2}):(\d{2})([:;])(\d{2,3})", value)
    if match:
        hours, minutes, seconds, sep, frames = match.groups()
        hours, minutes, seconds, frames = map(int, (hours, minutes, seconds, frames))
        nominal = round(fps)
        if nominal <= 0 or minutes >= 60 or seconds >= 60 or frames >= nominal:
            raise ValueError("Invalid timecode fields")
        total = ((hours * 3600 + minutes * 60 + seconds) * nominal) + frames
        if sep == ";":
            if fps not in (Fraction(30000, 1001), Fraction(60000, 1001)):
                raise ValueError("Drop-frame requires 30000/1001 or 60000/1001")
            drop = 2 if nominal == 30 else 4
            if minutes % 10 and seconds == 0 and frames < drop:
                raise ValueError("This label is omitted by drop-frame timecode")
            total_minutes = hours * 60 + minutes
            total -= drop * (total_minutes - total_minutes // 10)
        return total
    try:
        exact = Fraction(value) * fps
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("Use elapsed seconds or HH:MM:SS:FF / HH:MM:SS;FF") from exc
    if exact < 0:
        raise ValueError("Negative elapsed time is not supported")
    if exact.denominator == 1:
        return int(exact)
    if rounding == "floor":
        return math.floor(exact)
    if rounding == "ceil":
        return math.ceil(exact)
    if rounding == "nearest":
        return math.floor(exact + Fraction(1, 2))
    raise ValueError("Elapsed time falls between frames; choose an explicit rounding mode")


def doctor():
    found = {}
    for name in ("ffmpeg", "ffprobe", "blender"):
        path = shutil.which(name)
        if not path and name == "blender":
            candidate = Path("/Applications/Blender.app/Contents/MacOS/Blender")
            path = str(candidate) if candidate.exists() else None
        found[name] = {"path": path, "version": None}
        if path:
            flag = "--version" if name == "blender" else "-version"
            result = subprocess.run([path, flag], capture_output=True, text=True, timeout=20)
            lines = (result.stdout + result.stderr).splitlines()
            found[name]["version"] = next((x for x in lines if x.lower().startswith(name + " ")), None)
            found[name]["version_exit_code"] = result.returncode
    applications = Path("/Applications")
    found["possible_gui_tools"] = sorted(p.name for p in applications.iterdir()
        if any(x in p.name.lower() for x in ("after effects", "resolve", "blender", "cinema 4d"))) if applications.exists() else []
    found["note"] = "Discovery only; launch, rendering, plugin features and licenses are unverified."
    return found


def probe(path, scan=False):
    binary = shutil.which("ffprobe")
    if not binary:
        raise ValueError("ffprobe is unavailable")
    path = Path(path).resolve()
    if not path.is_file():
        raise ValueError(f"Missing video: {path}")
    data = json.loads(run([binary, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
    video = next((s for s in data["streams"] if s.get("codec_type") == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    if video is None:
        raise ValueError("No video stream found")
    fields = ("index", "codec_name", "width", "height", "pix_fmt", "sample_aspect_ratio", "display_aspect_ratio", "r_frame_rate", "avg_frame_rate", "time_base", "start_time", "duration", "nb_frames", "color_space", "color_transfer", "color_primaries", "color_range", "field_order", "tags", "side_data_list")
    output = {"path": str(path), "video": {k: video[k] for k in fields if k in video},
              "audio": [{k: s.get(k) for k in ("index", "codec_name", "sample_rate", "channels", "start_time", "duration")} for s in data["streams"] if s.get("codec_type") == "audio"],
              "format_duration": data.get("format", {}).get("duration"), "timing": {"scanned": False, "variable_timing": None}}
    if scan:
        frame_data = json.loads(run([binary, "-v", "error", "-select_streams", str(video["index"]), "-show_frames", "-show_entries", "frame=best_effort_timestamp", "-of", "json", str(path)]))
        frames = frame_data.get("frames", [])
        timestamps = [int(f["best_effort_timestamp"]) for f in frames if "best_effort_timestamp" in f]
        steps = [b - a for a, b in zip(timestamps, timestamps[1:])]
        valid = len(timestamps) == len(frames) and bool(timestamps)
        deltas = Counter(steps)
        # Integer PTS can alternate by a single time-base tick at a constant rate.
        variable = (min(steps) <= 0 or max(steps) - min(steps) > 1) if steps and valid else None
        observed = Fraction(len(timestamps) - 1, timestamps[-1] - timestamps[0]) / Fraction(video["time_base"]) if len(timestamps) > 1 and timestamps[-1] > timestamps[0] else None
        output["timing"] = {"scanned": True, "decoded_frame_count": len(frames), "complete_timestamps": valid,
            "first_pts": timestamps[0] if timestamps else None, "last_pts": timestamps[-1] if timestamps else None,
            "delta_tick_counts": dict(deltas.most_common(12)), "distinct_delta_count": len(deltas),
            "variable_timing": variable, "observed_fps": str(observed) if observed else None}
    return output


def load_job(path, media_probe=False):
    path = Path(path).resolve()
    job = json.loads(path.read_text())
    if not isinstance(job, dict) or type(job.get("schema_version")) is not int or job["schema_version"] != 1:
        raise ValueError("Expected a schema_version 1 job object")
    if job.get("mode") not in ("planar", "curved", "object3d"):
        raise ValueError("mode must be planar, curved or object3d")
    fps = rate(job["fps"])
    count = integer(job["frame_count"], "frame_count")
    start = integer(job["in_frame"], "in_frame")
    end = integer(job["out_frame"], "out_frame")
    ref = integer(job["reference_frame"], "reference_frame")
    if not 0 <= start < end <= count or not 0 <= ref < count:
        raise ValueError("Frame interval/reference lies outside the plate or interval is empty")
    for key in ("width", "height"):
        if integer(job[key], key) <= 0:
            raise ValueError(f"{key} must be positive")
    if not isinstance(job.get("placement"), str) or not job["placement"].strip():
        raise ValueError("A placement description is required")
    for key in ("plate", "asset"):
        if not resolve(path.parent, job[key]).is_file():
            raise ValueError(f"Missing {key}: {job[key]}")
    details = None
    if media_probe:
        details = probe(resolve(path.parent, job["plate"]), scan=True)
        video, timing = details["video"], details["timing"]
        if (video["width"], video["height"]) != (job["width"], job["height"]):
            raise ValueError("Plate dimensions disagree with job")
        if timing["decoded_frame_count"] != count:
            raise ValueError("Actual decoded frame count disagrees with job")
        if count > 1 and timing["variable_timing"] is not False:
            raise ValueError("Variable or unverified timing: create and document a CFR working plate")
        for side in video.get("side_data_list", []):
            if float(side.get("rotation", 0)) % 360:
                raise ValueError("Normalize plate orientation and retain coordinate mapping before tracking")
        if float(video.get("tags", {}).get("rotate", 0)) % 360:
            raise ValueError("Normalize plate orientation before tracking")
        sar = video.get("sample_aspect_ratio")
        if sar not in (None, "N/A", "0:1", "1:1"):
            raise ValueError("Use a documented square-pixel working plate")
        observed = timing.get("observed_fps") or video.get("avg_frame_rate")
        if observed and observed != "0/0":
            discrepancy = abs(Fraction(observed) - fps) / fps
            if discrepancy > Fraction(1, 100000):
                raise ValueError("Plate frame rate disagrees with job")
    return job, {"status": "valid", "visual_quality": "not_checked", "frame_interval": [start, end],
        "insert_frame_count": end - start, "insert_duration_seconds": str(Fraction(end - start) / fps),
        "probe": details}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    p = sub.add_parser("probe"); p.add_argument("video"); p.add_argument("--scan-frames", action="store_true")
    p = sub.add_parser("check"); p.add_argument("job"); p.add_argument("--probe", action="store_true")
    p = sub.add_parser("timecode"); p.add_argument("value"); p.add_argument("--fps", required=True)
    p.add_argument("--rounding", choices=("exact", "floor", "ceil", "nearest"), default="exact")
    args = parser.parse_args()
    try:
        if args.command == "doctor": result = doctor()
        elif args.command == "probe": result = probe(args.video, args.scan_frames)
        elif args.command == "check": _, result = load_job(args.job, args.probe)
        else:
            fps = rate(args.fps)
            frame = timecode(args.value, fps, args.rounding)
            result = {"frame": frame, "fps": str(fps), "elapsed_seconds": str(Fraction(frame) / fps)}
        print(json.dumps(result, indent=2))
    except (ValueError, KeyError, OSError, ZeroDivisionError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
