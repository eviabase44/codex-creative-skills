# Review contract and executable checks

The gate is a local Python checker, not a visual judge or a security boundary. It rejects missing, failed or stale review evidence and invalid media. It cannot establish fidelity from file existence or attestations alone. Inspect the actual footage before marking a check passed. Never manufacture evidence, observations or source provenance.

Dependencies: Python 3.11+, FFmpeg and FFprobe on PATH. Pillow is optional for the analysis contact sheets. Paths in `job.json` resolve relative to its directory; absolute paths also work. Keep the job with the production work, not inside the installed skill. Use a current Copycat2 analysis so `timing.json` includes the reference media's SHA-256.

## Contract fields

Top-level fields:

- `schema_version`: `1`.
- `source`: `media` and `timing`, each a file reference `{ "path": "...", "sha256": "..." }`.
- `target`: `width`, `height`, `fps` (a rational string such as `"24000/1001"`), `frames`, and `audio` (`"required"` or `"none"`). The constant-rate duration is `frames / fps`. If preserving an audio tail beyond video, set `audio_end_seconds` to the intended endpoint; otherwise the expected audio endpoint equals video duration. A 50 ms encoding tolerance applies to audio only.
- For variable-rate video/GIF, also provide the complete `target.frame_times` list starting at zero, and `target.duration_seconds` including the last frame's hold. The gate checks actual presentation times, not average FPS, in this mode. `fps` remains the nominal rate. Choose constant versus variable cadence from the brief and source, never to make a failing encode pass.
- `constraints`: a nonempty list of the actual user requirements, including authorized timing/edit changes and fidelity expectations. Do not invent universal brand or format defaults.
- `assets`: list of file references with stable unique `id` and `role`. Include replacement artwork, supplied fonts/logos and rendering inputs needed to identify the reviewed result. Optional fields can record grouping, parent transforms, provenance and editability.
- `shots`: ordered contiguous final-output partitions. Each contains unique `id`, narrative `role`, inclusive `output: [first, last]`, inclusive `source: [first, last]`, `method`, `change`, `preserve`, `risks`, and `assets` (asset IDs). `change` and `preserve` are nonempty string lists. `risks` and `assets` may be empty where appropriate. Methods are `source-frame-edit`, `tracked-replacement`, `native-reconstruction`, and `insert`. Native reconstruction and inserts need an `authorization` string citing existing user intent; do not ask again for authorization already given. Inserts have `source: null`.
- `proofs`: the moving samples and actual inspection records below.
- `delivery`: the final evidence and actual inspection record below; omitted until delivery is ready.

Split final output into shot partitions even when transitions overlap; record secondary source frames in the per-frame map. This supplies a primary correspondence without pretending there was only one contributing source layer.

## Fingerprints

Generate a file's hash:

```sh
python3 scripts/review_gate.py --hash /absolute/path/to/file
```

After source, target, constraints, assets and shot decisions are recorded:

```sh
python3 scripts/review_gate.py /absolute/path/job.json --fingerprint
```

Store this result as `contract_sha256` on each review. Changing any contract field invalidates those reviews. Updating a preview, comparison, final video or frame map invalidates its file hash. Reinspect affected work before updating hashes or attestations. Hashes identify a reviewed version; they are not a substitute for reviewing it.

## Proof record

Each proof has unique `id`, `covers` (shot IDs), `coverage_reason`, `risks_tested` (all risks named by its covered shots), `contract_sha256`, and two hashed file references: `preview` and `comparison`. Both must be moving media with at least two decoded frames. The comparison aligns the sample to the source; for a new insert, show its surrounding transition or relevant design reference.

`checks` is an object with all six keys: `geometry`, `perspective_layering`, `appearance`, `temporal_continuity`, `transitions`, and `content`. Each entry has `status` and a concrete `observation` referring to the inspected time/frame and result. Status can be `pass`, `fail`, `pending`, or `not_applicable`; failure, pending or absence blocks the gate. Explain why a check does not apply. Geometry, temporal continuity and content cannot be waived.

Example of a single review observation, not a passing record to copy without inspection:

```json
{
  "perspective_layering": {
    "status": "pass",
    "observation": "At 0.25–1.5 seconds the footer follows all four screen corners and remains behind the crossing foreground panel."
  }
}
```

After actual inspection:

```sh
python3 scripts/review_gate.py /absolute/path/job.json --stage proof
```

Exit code 0 permits full production using the tested contract. Exit code 1 blocks it and identifies the first failure. Correct, reinspect and rerun until relevant checks pass. Do not bypass the gate to hide a failed method. Keep failure notes with the work so repeated retries have a concrete reason.

## Delivery record

`delivery` has `contract_sha256`, hashed `video`, `comparison`, and `frame_map` file references, and `checks`. The checks include the six proof keys plus `typography_branding`, `attachments_cropping`, `story`, and `audio`. Story cannot be waived. Audio or branding can be not applicable only when the actual brief makes that true. No passing prose is prefilled by the checker.

The frame-map file is `{ "frames": [...] }`. Every final frame appears exactly once in order, using one-based indices. Each row has:

```json
{
  "output_frame": 1,
  "output_time": 0.0,
  "shot": "shot-01",
  "source_frame": 25,
  "source_time": 1.0,
  "secondary_sources": []
}
```

`source_time` must equal the decoded source timestamp at `source_frame`; the example assumes a 24 fps source. Insert rows use null for both source fields. Repeats, selected passages and reversals may map to the same or earlier source frames; authorization and intended playback belong in the shot record. Secondary sources are optional one-based frame indices for overlapping source layers.

Run the final gate after visual and listening review:

```sh
python3 scripts/review_gate.py /absolute/path/job.json --stage delivery
```

This repeats proof/evidence checks, verifies complete mapping, inspects the actual encoded dimensions, frame count, cadence and duration, checks audio presence and its endpoint, and decodes the full file. It does not check lip sync, audibility, design quality, subjective smoothness or an exact-motion claim by itself. The report explicitly distinguishes these technical checks from the recorded visual judgments.

For environments without the required local tools, disclose which checks cannot run. Do not present a manual approximation as a passed executable gate. Provide a diagnostic or finish the missing checks in a supported environment before claiming verified delivery.
