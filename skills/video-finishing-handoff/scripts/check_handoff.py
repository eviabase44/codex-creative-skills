#!/usr/bin/env python3
"""Validate a local linear video handoff; never change media or execute manifest text."""

import argparse
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


class AuditError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise AuditError(message)


def integer(value, label, minimum=0):
    require(type(value) is int and value >= minimum,
            f"{label} must be an integer >= {minimum}")
    return value


def rate(value, label):
    require(isinstance(value, str), f"{label} must be a rational string")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError):
        raise AuditError(f"{label} is not a valid rate") from None
    require(result > 0, f"{label} must be positive")
    return result


def seconds(value, label):
    require(type(value) in (int, float), f"{label} must be numeric seconds")
    require(math.isfinite(value) and value >= 0, f"{label} must be finite and nonnegative")
    return Fraction(str(value))


def media_path(root, value, label):
    require(isinstance(value, str) and value, f"{label} must be a relative file path")
    require(not any(c in value for c in ("\n", "\r", "\x00", "\\")),
            f"{label} contains unsupported path characters")
    p = Path(value)
    require(not p.is_absolute() and "://" not in value, f"{label} must be a local relative path")
    resolved = (root / p).resolve()
    require(resolved.is_relative_to(root), f"{label} escapes the project directory")
    require(resolved.is_file(), f"{label} is missing: {value}")
    return resolved


def probe(path, count_frames=False):
    command = ["ffprobe", "-v", "error"]
    if count_frames:
        command.append("-count_frames")
    command += ["-show_streams", "-show_format", "-of", "json", str(path)]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        raise AuditError(f"Media probe timed out: {path.name}") from None
    require(result.returncode == 0, f"Media probe failed: {path.name}: {result.stderr.strip()[:400]}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        raise AuditError(f"Media probe returned invalid JSON: {path.name}") from None


def video_facts(path, data):
    streams = data.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    require(len(video) == 1, f"{path.name}: expected one video stream")
    stream = video[0]
    try:
        frames = int(stream["nb_read_frames"])
    except (KeyError, TypeError, ValueError):
        raise AuditError(f"{path.name}: decoded frame count unavailable") from None
    require(frames > 0, f"{path.name}: no decoded video frames")
    return stream, frames, any(s.get("codec_type") == "audio" for s in streams)


def matching_rate(stream, expected, label):
    for key in ("r_frame_rate", "avg_frame_rate"):
        actual = rate(stream.get(key), f"{label} {key}")
        require(actual == expected, f"{label}: {key} {actual} differs from {expected}")


def validate(manifest, check_media):
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise AuditError(f"Cannot read manifest: {exc}") from None
    require(isinstance(data, dict), "Manifest must be an object")
    require(type(data.get("schema_version")) is int and data["schema_version"] == 1,
            "schema_version must be 1")
    fps = rate(data.get("timeline_fps"), "timeline_fps")
    tolerance = 1 / fps
    total = integer(data.get("total_frames"), "total_frames", 1)
    width = integer(data.get("width"), "width", 1)
    height = integer(data.get("height"), "height", 1)
    offset = seconds(data.get("master_offset_seconds", 0), "master_offset_seconds")
    root = manifest.parent
    master = media_path(root, data.get("master_audio"), "master_audio")
    shots = data.get("shots")
    require(isinstance(shots, list) and shots, "shots must be a nonempty array")
    previous_out = 0
    ids = set()
    edits = []
    source_ranges = []
    for index, shot in enumerate(shots):
        label = f"shots[{index}]"
        require(isinstance(shot, dict), f"{label} must be an object")
        clip_id = shot.get("id")
        require(isinstance(clip_id, str) and bool(clip_id.strip()), f"{label}.id is required")
        require(clip_id not in ids, f"Duplicate shot ID: {clip_id}")
        ids.add(clip_id)
        start = integer(shot.get("timeline_in_frame"), f"{clip_id}.timeline_in_frame")
        end = integer(shot.get("timeline_out_frame"), f"{clip_id}.timeline_out_frame", 1)
        require(end > start, f"{clip_id}: out must be after in")
        require(start == previous_out,
                f"{clip_id}: gap or overlap; expected in {previous_out}, got {start}")
        previous_out = end
        edit = media_path(root, shot.get("edit_file"), f"{clip_id}.edit_file")
        edits.append((clip_id, edit, end - start))
        source = None
        if "source_file" in shot:
            source = media_path(root, shot["source_file"], f"{clip_id}.source_file")
        trim_keys = {"source_in_frame", "source_out_frame", "source_fps"}
        if trim_keys.intersection(shot):
            require(source is not None and trim_keys.issubset(shot),
                    f"{clip_id}: source trim needs source_file, in/out frames, and source_fps")
            source_in = integer(shot["source_in_frame"], f"{clip_id}.source_in_frame")
            source_out = integer(shot["source_out_frame"], f"{clip_id}.source_out_frame", 1)
            source_fps = rate(shot["source_fps"], f"{clip_id}.source_fps")
            require(source_out > source_in, f"{clip_id}: source out must be after in")
            require(abs((source_out - source_in) / source_fps - (end - start) / fps) <= tolerance,
                    f"{clip_id}: source range duration differs; retiming is unsupported")
            source_ranges.append((clip_id, source, source_out, source_fps))
        if "lip_sync" in shot:
            sync = shot["lip_sync"]
            require(isinstance(sync, dict), f"{clip_id}.lip_sync must be an object")
            audio_in = seconds(sync.get("audio_in_seconds"), f"{clip_id}.audio_in_seconds")
            audio_out = seconds(sync.get("audio_out_seconds"), f"{clip_id}.audio_out_seconds")
            require(audio_out > audio_in, f"{clip_id}: lip-sync audio out must be after in")
            require(abs(audio_in - (offset + start / fps)) <= tolerance and
                    abs(audio_out - (offset + end / fps)) <= tolerance,
                    f"{clip_id}: lip-sync audio window does not match the master/timeline mapping")
    require(previous_out == total,
            f"Timeline ends at frame {previous_out}; expected {total}")

    probed = 0
    if check_media:
        cache = {}

        def video_probe(path):
            if path not in cache:
                cache[path] = probe(path, count_frames=True)
            return cache[path]

        audio = probe(master)
        audio_streams = [s for s in audio.get("streams", []) if s.get("codec_type") == "audio"]
        require(len(audio_streams) == 1, "Master must have exactly one audio stream")
        raw_duration = audio_streams[0].get("duration") or audio.get("format", {}).get("duration")
        try:
            audio_duration = Fraction(str(raw_duration))
        except (ValueError, ZeroDivisionError):
            raise AuditError("Master audio duration unavailable") from None
        require(audio_duration + tolerance >= offset + total / fps,
                "Master audio does not cover the requested timeline and offset")
        for clip_id, path, expected_frames in edits:
            stream, frames, has_audio = video_facts(path, video_probe(path))
            matching_rate(stream, fps, clip_id)
            require(frames == expected_frames,
                    f"{clip_id}: decoded {frames} frames; expected {expected_frames}")
            require(stream.get("width") == width and stream.get("height") == height,
                    f"{clip_id}: dimensions differ from {width}x{height}")
            require(not has_audio, f"{clip_id}: edit piece contains audio; expected a silent plate")
        for clip_id, path, source_out, source_fps in source_ranges:
            stream, frames, _ = video_facts(path, video_probe(path))
            matching_rate(stream, source_fps, f"{clip_id} source")
            require(source_out <= frames, f"{clip_id}: source trim exceeds decoded source frames")
        probed = len(cache) + 1
    return {
        "valid": True,
        "scope": "linear hard-cut timeline, local paths, frame ranges, audio-window mapping",
        "shots": len(shots),
        "total_frames": total,
        "timeline_fps": str(fps),
        "duration_seconds": float(total / fps),
        "media_checked": check_media,
        "files_probed": probed,
        "visual_or_aural_quality_checked": False,
        "stream_copy_compatibility_checked": False,
    }, edits


def write_concat(target, root, edits):
    require(not target.is_symlink(), "Concat output must not be a symlink")
    target = target.resolve()
    require(target.is_relative_to(root), "Concat output must be inside the project directory")
    require(target.parent.is_dir(), "Concat output directory does not exist")
    lines = ["ffconcat version 1.0"]
    for _, path, _ in edits:
        relative = Path(os.path.relpath(path, target.parent)).as_posix()
        require(not any(c in relative for c in ("\n", "\r", "\\")), "Unsupported concat path")
        escaped = relative.replace("'", "'\\''")
        lines.append("file '" + escaped + "'")
    try:
        with target.open("x", encoding="utf-8") as out:
            out.write("\n".join(lines) + "\n")
    except FileExistsError:
        raise AuditError("Concat output already exists; choose a new filename") from None
    return str(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--check-media", action="store_true")
    parser.add_argument("--write-concat", type=Path)
    args = parser.parse_args()
    if args.write_concat and not args.check_media:
        parser.error("--write-concat requires --check-media")
    if args.check_media and not shutil.which("ffprobe"):
        print(json.dumps({"valid": False, "error": "ffprobe is required for --check-media"}))
        return 2
    try:
        manifest = args.manifest.resolve()
        result, edits = validate(manifest, args.check_media)
        if args.write_concat:
            result["concat_file"] = write_concat(args.write_concat, manifest.parent, edits)
        print(json.dumps(result, indent=2))
        return 0
    except (AuditError, OSError, OverflowError, RecursionError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, indent=2))
        return 1


if __name__ == "__main__":
    sys.exit(main())
