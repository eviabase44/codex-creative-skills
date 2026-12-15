# Project brief

Use a JSON object with `version: 2`. For a new story provide these fields explicitly; do not carry example content into a different app:

| Field | Meaning |
|---|---|
| `storyId`, `name`, `appName` | Story identifier, script person's name, app name |
| `device` | `desktop` or `mobile`, inferred from brief/footage |
| `prompt`, `followup` | Authored/exact opening and closeup prompt |
| `macro` | Three short text slots for the macro shot; source crop intentionally shows partial giant text |
| `features` | Three story-specific capability lines used in the build response |
| `suggestions` | Two context-specific suggestion chips |
| `files` | Story-specific file names; index 3 is the code insert's file label |
| `code` | Actual relevant code from the included prototype when a code insert is requested |
| `sequence` | Ordered module IDs; modules may repeat |
| `storyApp` | Matching App Design Library manifest for build/reveal; may be null while preparing |

Modules: `greeting` 21f; `send` 11f; `build` 25f; `code` 24f; `macro` 22f; `files` 5f; `screen` 12f. All are sampled at 12 fps. Reference presets: greeting/send/build/code; macro/files/code; screen/code. These short cuts are interchangeable inserts, not mandatory whole-ad structure.

For a build, `storyApp` must contain `storyId`, `appName`, `builder: "app-design-library"`, `prototype` and `stages: {chrome, layout, complete, mobileComplete}` with project-relative file paths. Capture mobile at 360×640 CSS pixels with scale factor 3 (or another true 9:16 native viewport), producing 1080×1920. Do not stretch a desktop screenshot. Source references, substitutions and real task verification belong in the app manifest/review page.

The standard module timings include an already partly typed opening, as observed in the reference. A brief requiring the full prompt from empty needs an explicitly revised typing timeline in the project copy. Save that timing alongside the brief and label the change honestly.

`render.cjs` writes silent video and an adjacent JSON render record. Use `--module` for a single shot, `--device` for a format override, and `--states /path/states.json` to export editable drawing commands for Figma synchronization. It overwrites the specified output; use an intentional task output path.
