# Placement job and frame mapping

Keep one job per insertion in a single continuous shot. Paths resolve relative to the job file. A full video may contain many such jobs. Record shot boundaries and original-to-conformed frame mapping outside this compact schema when needed; do not force a complex retimed timeline into it.

Example for a static 3D asset from 1 to 3 seconds in a 24 fps, 120-frame plate:

```json
{
  "schema_version": 1,
  "plate": "plate.mov",
  "asset": "object.glb",
  "mode": "object3d",
  "fps": "24/1",
  "frame_count": 120,
  "width": 1920,
  "height": 1080,
  "in_frame": 24,
  "out_frame": 72,
  "reference_frame": 36,
  "placement": "On the table, behind the actor's hand",
  "material_intent": "Matte ceramic, retain supplied color",
  "requested_time": "00:00:01:00 to 00:00:03:00, elapsed from plate start",
  "static_asset": true,
  "blender": {
    "base_scene": "tracked-lit-scene.blend",
    "output_scene": "insert-v001.blend",
    "camera": "SolvedCamera",
    "anchor": "TableAnchor",
    "scene_frame_zero": 1,
    "location": [0, 0, 0],
    "rotation_degrees": [0, 0, 0],
    "scale": [1, 1, 1]
  }
}
```

Required fields through `placement` are checked by `vfx_job.py check`. Modes are `planar`, `curved`, and `object3d`. The `blender` section is required only for the native scene helper, which accepts `object3d` and static GLB/GLTF/OBJ assets. `material_intent` and `requested_time` are human-readable context. Material descriptions are not automatically translated into shaders by the helper.

Frames are zero-based decoded display frames of the declared plate, with an exclusive `out_frame`. `[24,72)` contains 48 frames. `reference_frame` may be anywhere inside the plate; it need not be the insertion start or lie inside the interval. A mark at that frame identifies placement, not a screen-space anchor for every frame.

`scene_frame_zero` is the Blender frame corresponding to plate frame zero. With `scene_frame_zero: 1`, the example appears at Blender frames 25 through 72 inclusive, and disappears at 73. Set it to the actual solve's mapping. The helper requires scene rate, dimensions and square-pixel geometry to agree with the job. It does not rescale, retime, or re-solve the camera.

## Timecode

```text
python3 scripts/vfx_job.py timecode 00:00:12:08 --fps 24/1
python3 scripts/vfx_job.py timecode '00:01:00;02' --fps 30000/1001
python3 scripts/vfx_job.py timecode 12.5 --fps 24000/1001 --rounding nearest
```

`HH:MM:SS:FF` means non-drop-frame labels; `HH:MM:SS;FF` explicitly means drop-frame. The drop-frame helper supports 30000/1001 and 60000/1001 and rejects the omitted labels at non-tenth minutes. Decimal values mean elapsed seconds, not timecode labels. Exact decimal conversion rejects a subframe position unless `--rounding floor`, `ceil`, or `nearest` is supplied. Fractional rates remain rational, never rounded to 24/30/60. Subtract the actual embedded start label or timeline offset before using these frame indices.

Do not infer constant frame rate from average and nominal rates alone. `probe --scan-frames` examines all available presentation timestamps and reports timing variation (allowing one time-base tick for timestamp quantization). `check --probe` rejects confirmed variable timing and unverified timing for a multi-frame plate. For VFR, normalize to an explicitly chosen working rate while preserving duration/audio sync and save the original PTS-to-working-frame map; the job then refers to that working plate. Inspect rotation and non-square pixels before tracking. The helper requires an upright square-pixel working plate rather than silently transforming the footage.

These checks establish frame bookkeeping, not correct camera geometry or a convincing composite.
