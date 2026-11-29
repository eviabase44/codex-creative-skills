# Manifest and checks

The helper covers a **single video track of sequential hard cuts using silent pieces and one continuous audio master**. Use another timeline format for clip audio, overlaps, transitions, layered compositions, or retiming. It never launches a shell from manifest content or reads remote URLs.

## Schema version 1

Copy and adapt [the example manifest](../assets/manifest-example.json). Its media filenames are illustrative and must be replaced with actual files before validation.

- `schema_version`: integer `1`.
- `timeline_fps`: positive rational string, such as `"24"` or `"30000/1001"`.
- `total_frames`: positive integer; frame 0 is the beginning and all out points are exclusive.
- `width`, `height`: positive output dimensions.
- `master_audio`: existing relative path under the project root (the manifest's directory).
- `master_offset_seconds`: nonnegative start point within the recording; defaults to 0.
- `shots`: ordered array of objects with unique `id`, integer `timeline_in_frame`, `timeline_out_frame`, and an existing relative `edit_file` containing exactly the used video piece.
- Optional `source_file`: existing relative raw or replacement source. If supplying trim metadata, provide all of `source_in_frame`, `source_out_frame`, and `source_fps`. This checker supports no retiming; source range duration must agree with timeline duration within one timeline frame. Retimed edits require a richer record and another validation path.
- Optional `lip_sync`: object with `audio_in_seconds` and `audio_out_seconds` in the full master. These must map to the shot's timeline range plus master offset, within one timeline frame. Store service padding separately in production notes; these fields describe the final unpadded edit.

Additional production metadata is allowed and ignored by the checker. It cannot certify such metadata. Relative media paths must remain inside the project directory, including symlink resolution. Missing files, URLs, absolute paths, and escaping paths are rejected.

## Usage

```bash
python3 scripts/check_handoff.py /absolute/path/to/project/manifest.json
python3 scripts/check_handoff.py /absolute/path/to/project/manifest.json --check-media
python3 scripts/check_handoff.py /absolute/path/to/project/manifest.json --check-media --write-concat /absolute/path/to/project/concat_order.txt
```

Resolve `scripts/check_handoff.py` from this skill's directory. Python 3 standard library suffices for structural checks. `--check-media` additionally needs `ffprobe` on PATH and counts decoded video frames, which may take time. It checks nominal/average rate, frame count, dimensions, absence of audio in silent edit pieces, and master audio coverage. Source trim endpoints are also checked when source media probing is enabled. It does not prove constant cadence, matching codecs, color interpretation, stream-copy compatibility, acting quality, or lip-sync.

`--write-concat` requires `--check-media` and writes only after validation passes. It creates a new list, refuses to overwrite any existing file, uses paths relative to that list, and requires the list to sit inside the project. Apostrophes and spaces are escaped for ffconcat syntax; line breaks and backslashes in media paths are rejected for portability. No media is changed. The generated list can be used in an appropriate FFmpeg workflow after checking stream compatibility; do not assume `-c copy` is valid just because frame counts match.

Exit code 0 means the requested checks passed, 1 means the manifest/media failed, and 2 means invocation or dependency failure. Output is JSON describing exactly what was checked.
