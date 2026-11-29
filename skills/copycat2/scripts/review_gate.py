#!/usr/bin/env python3
"""Check Copycat2 review evidence and encoded media; does not grade aesthetics."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys


CORE_CHECKS = ("geometry", "perspective_layering", "appearance",
               "temporal_continuity", "transitions", "content")
FINAL_CHECKS = CORE_CHECKS + ("typography_branding", "attachments_cropping",
                            "story", "audio")
NON_WAIVABLE = {"geometry", "temporal_continuity", "content", "story"}
METHODS = {"source-frame-edit", "tracked-replacement", "native-reconstruction", "insert"}


class GateError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise GateError(message)


def digest(path):
    result = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def fingerprint(job):
    # Reviews are excluded so recording a review does not invalidate itself.
    contract = {key: job[key] for key in ("schema_version", "source", "target",
                                         "constraints", "assets", "shots")}
    return hashlib.sha256(json.dumps(contract, sort_keys=True, separators=(",", ":"),
                                    allow_nan=False).encode()).hexdigest()


def text(value):
    return isinstance(value, str) and bool(value.strip())


def integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def strings(value, label, allow_empty=False):
    require(isinstance(value, list) and (allow_empty or bool(value))
            and all(text(item) for item in value), f"{label}: expected a list of nonempty strings")


def file_ref(item, root, label):
    require(isinstance(item, dict) and text(item.get("path")), f"{label}: missing file path")
    path = (root / item["path"]).resolve()
    require(path.is_file() and path.stat().st_size > 0, f"{label}: missing or empty file: {path}")
    require(item.get("sha256") == digest(path), f"{label}: missing or stale SHA-256: {path}")
    return path


def command_json(command):
    completed = subprocess.run(command, check=True, capture_output=True, text=True)
    return json.loads(completed.stdout)


def probe(path):
    tool = shutil.which("ffprobe")
    require(tool is not None, "FFprobe is required to check media evidence")
    return command_json([tool, "-v", "error", "-count_frames", "-show_streams",
                         "-show_format", "-of", "json", str(path)])


def moving_media(path, label):
    metadata = probe(path)
    streams = [s for s in metadata.get("streams", []) if s.get("codec_type") == "video"]
    require(bool(streams), f"{label}: no video stream")
    require(int(streams[0].get("nb_read_frames", 0)) >= 2,
            f"{label}: provide a moving sample, not a single still")
    return metadata


def review_checks(record, required, label):
    checks = record.get("checks")
    require(isinstance(checks, dict), f"{label}: missing visual review")
    for name in required:
        item = checks.get(name, {})
        require(isinstance(item, dict) and text(item.get("observation")),
                f"{label}/{name}: missing specific inspection observation")
        status = item.get("status")
        require(status == "pass" or (status == "not_applicable" and name not in NON_WAIVABLE),
                f"{label}/{name}: failed, pending, missing or impermissibly waived")


def frame_range(value, maximum, label):
    require(isinstance(value, list) and len(value) == 2 and all(integer(v) for v in value)
            and 1 <= value[0] <= value[1] <= maximum, f"{label}: invalid inclusive frame range")
    return value


def validate(job, root, stage):
    require(job.get("schema_version") == 1, "Unsupported schema_version")
    require(stage in {"proof", "delivery"}, "Unknown stage")
    strings(job.get("constraints"), "constraints")
    source = job["source"]
    file_ref(source["media"], root, "reference media")
    timing_path = file_ref(source["timing"], root, "reference timing")
    timing = json.loads(timing_path.read_text())
    require(timing.get("summary", {}).get("source_sha256") == source["media"]["sha256"],
            "Reference timing belongs to a different or unidentified source; rerun analysis")
    source_frames = timing["frames"]
    require(bool(source_frames), "Empty reference timing")
    for index, row in enumerate(source_frames, 1):
        require(row.get("frame") == index and number(row.get("time_seconds"))
                and number(row.get("duration_seconds")) and row["duration_seconds"] > 0,
                f"Invalid reference timing at frame {index}")
        if index > 1:
            require(row["time_seconds"] > source_frames[index - 2]["time_seconds"],
                    "Reference timestamps must increase")
    target = job["target"]
    for key in ("width", "height", "frames"):
        require(integer(target.get(key)) and target[key] > 0, f"Invalid target {key}")
    fps = Fraction(str(target["fps"]))
    require(fps > 0, "Target FPS must be positive")
    require(target.get("audio") in {"required", "none"}, "Set target audio to required or none")
    duration = target["frames"] / float(fps)
    output_times = [(index / float(fps)) for index in range(target["frames"])]
    variable = "frame_times" in target
    if variable:
        output_times = target["frame_times"]
        require(isinstance(output_times, list) and len(output_times) == target["frames"]
                and all(number(t) for t in output_times) and output_times[0] == 0
                and all(b > a for a, b in zip(output_times, output_times[1:])),
                "Variable frame_times must be complete, increasing, and begin at zero")
        duration = target.get("duration_seconds")
        require(number(duration) and duration > output_times[-1], "Invalid variable-frame duration")
    audio_end = target.get("audio_end_seconds", duration)
    require(number(audio_end) and audio_end > 0, "Invalid audio_end_seconds")
    assets = job["assets"]
    require(isinstance(assets, list), "assets must be a list")
    asset_ids = set()
    for asset in assets:
        require(text(asset.get("id")) and asset["id"] not in asset_ids, "Missing or duplicate asset ID")
        require(text(asset.get("role")), f"{asset['id']}: missing asset role")
        file_ref(asset, root, f"asset {asset['id']}")
        asset_ids.add(asset["id"])
    shots = job["shots"]
    require(isinstance(shots, list) and bool(shots), "Missing shots")
    by_shot, next_frame = {}, 1
    for shot in shots:
        sid = shot.get("id")
        require(text(sid) and sid not in by_shot, "Missing or duplicate shot ID")
        require(text(shot.get("role")), f"{sid}: missing narrative role")
        start, end = frame_range(shot.get("output"), target["frames"], f"{sid}/output")
        require(start == next_frame, f"{sid}: output shot ranges must be ordered, contiguous and nonoverlapping")
        next_frame = end + 1
        method = shot.get("method")
        require(method in METHODS, f"{sid}: unsupported method")
        if method in {"insert", "native-reconstruction"}:
            require(text(shot.get("authorization")), f"{sid}: missing existing user authorization")
        if method == "insert":
            require(shot.get("source") is None, f"{sid}: insert must use null source range")
        else:
            frame_range(shot.get("source"), len(source_frames), f"{sid}/source")
        for key in ("change", "preserve", "risks"):
            strings(shot.get(key), f"{sid}/{key}", allow_empty=(key == "risks"))
        strings(shot.get("assets"), f"{sid}/assets", allow_empty=True)
        require(set(shot["assets"]) <= asset_ids, f"{sid}: unknown asset ID")
        by_shot[sid] = shot
    require(next_frame == target["frames"] + 1, "Shot ranges do not cover the full output")
    current = fingerprint(job)
    covered, proof_ids = set(), set()
    proofs = job.get("proofs")
    require(isinstance(proofs, list) and bool(proofs), "Missing moving proofs; full production is blocked")
    for proof in proofs:
        pid = proof.get("id")
        require(text(pid) and pid not in proof_ids, "Missing or duplicate proof ID")
        proof_ids.add(pid)
        require(proof.get("contract_sha256") == current, f"{pid}: stale proof contract")
        strings(proof.get("covers"), f"{pid}/covers")
        require(set(proof["covers"]) <= by_shot.keys(), f"{pid}: unknown covered shot")
        require(text(proof.get("coverage_reason")), f"{pid}: missing proof transfer rationale")
        strings(proof.get("risks_tested"), f"{pid}/risks_tested", allow_empty=True)
        for sid in proof["covers"]:
            require(set(by_shot[sid]["risks"]) <= set(proof["risks_tested"]),
                    f"{pid}: untested risks for {sid}")
        for key in ("preview", "comparison"):
            path = file_ref(proof[key], root, f"{pid}/{key}")
            moving_media(path, f"{pid}/{key}")
        review_checks(proof, CORE_CHECKS, pid)
        covered.update(proof["covers"])
    require(covered == set(by_shot), "Some shots have no applicable passing proof")
    if stage == "proof":
        return {"stage": stage, "status": "pass", "contract_sha256": current,
                "shots": len(shots), "proofs": len(proofs),
                "scope": "Evidence and coverage checked; visual judgments are recorded attestations."}

    delivery = job.get("delivery", {})
    require(delivery.get("contract_sha256") == current, "Missing or stale delivery contract")
    review_checks(delivery, FINAL_CHECKS, "delivery")
    comparison = file_ref(delivery["comparison"], root, "final aligned comparison")
    moving_media(comparison, "final aligned comparison")
    map_path = file_ref(delivery["frame_map"], root, "frame map")
    rows = json.loads(map_path.read_text())["frames"]
    require(len(rows) == target["frames"], "Frame-map length does not match target")
    for index, row in enumerate(rows, 1):
        require(row.get("output_frame") == index, f"Missing, duplicate or out-of-order output frame {index}")
        require(number(row.get("output_time")) and abs(row["output_time"] - output_times[index - 1]) <= 1e-6,
                f"Wrong output timestamp at frame {index}")
        sid = row.get("shot")
        require(sid in by_shot, f"Frame {index}: unknown shot")
        shot = by_shot[sid]
        require(shot["output"][0] <= index <= shot["output"][1], f"Frame {index}: wrong shot range")
        src = row.get("source_frame")
        if shot["method"] == "insert":
            require(src is None and row.get("source_time") is None, f"Frame {index}: fabricated insert provenance")
        else:
            require(integer(src) and shot["source"][0] <= src <= shot["source"][1],
                    f"Frame {index}: source frame outside selected range")
            require(number(row.get("source_time")) and
                    abs(row["source_time"] - source_frames[src - 1]["time_seconds"]) <= 1e-6,
                    f"Frame {index}: wrong source timestamp")
        for secondary in row.get("secondary_sources", []):
            require(integer(secondary) and 1 <= secondary <= len(source_frames),
                    f"Frame {index}: invalid secondary source")
    video_path = file_ref(delivery["video"], root, "final video")
    metadata = probe(video_path)
    videos = [s for s in metadata["streams"] if s.get("codec_type") == "video"]
    require(len(videos) == 1, "Expected one final video stream")
    video = videos[0]
    require((video.get("width"), video.get("height")) == (target["width"], target["height"]),
            "Encoded dimensions do not match target")
    if not variable:
        require(Fraction(video["avg_frame_rate"]) == fps, "Encoded FPS does not match target")
    require(int(video.get("nb_read_frames", 0)) == target["frames"], "Encoded frame count does not match target")
    require(abs(float(video["duration"]) - duration) <= 1e-4, "Encoded video duration does not match target")
    # Verify real presentation times; a matching average FPS can hide VFR jitter.
    ffprobe = shutil.which("ffprobe")
    actual = command_json([ffprobe, "-v", "error", "-select_streams", "v:0", "-show_frames",
                           "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", str(video_path)])
    require(len(actual["frames"]) == target["frames"], "Decoded timestamp count mismatch")
    for index, row in enumerate(actual["frames"]):
        require(abs(float(row["best_effort_timestamp_time"]) - output_times[index]) <= 1e-4,
                f"Encoded cadence/start-time mismatch at frame {index + 1}")
    audio = [s for s in metadata["streams"] if s.get("codec_type") == "audio"]
    if target["audio"] == "required":
        require(len(audio) == 1, "Expected one mixed audio stream")
        audio_start = float(audio[0].get("start_time", 0))
        require(abs(audio_start) <= 0.05, "Audio does not start with the timeline")
        require(abs(audio_start + float(audio[0]["duration"]) - audio_end) <= 0.05,
                "Audio tail does not match the explicit target")
    else:
        require(not audio, "Unexpected audio stream")
    ffmpeg = shutil.which("ffmpeg")
    require(ffmpeg is not None, "FFmpeg is required for full decode verification")
    subprocess.run([ffmpeg, "-v", "error", "-xerror", "-nostdin", "-i", str(video_path),
                    "-map", "0:v:0", "-map", "0:a?", "-f", "null", "-"],
                   check=True, capture_output=True, text=True)
    return {"stage": stage, "status": "pass", "contract_sha256": current,
            "shots": len(shots), "frames": target["frames"], "duration_seconds": duration,
            "scope": "Technical checks passed; visual quality rests on the recorded inspections."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", nargs="?", type=Path)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--stage", choices=("proof", "delivery"), default="proof")
    action.add_argument("--fingerprint", action="store_true")
    action.add_argument("--hash", dest="hash_file", type=Path)
    args = parser.parse_args()
    try:
        if args.hash_file:
            print(digest(args.hash_file))
            return 0
        if args.job is None:
            parser.error("job.json is required")
        job = json.loads(args.job.read_text())
        if args.fingerprint:
            print(fingerprint(job))
        else:
            print(json.dumps(validate(job, args.job.resolve().parent, args.stage), indent=2))
        return 0
    except (GateError, OSError, ValueError, KeyError, TypeError, AttributeError, ZeroDivisionError,
            subprocess.CalledProcessError) as error:
        detail = error.stderr.strip() if isinstance(error, subprocess.CalledProcessError) and error.stderr else str(error)
        print(json.dumps({"status": "blocked", "reason": detail}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
