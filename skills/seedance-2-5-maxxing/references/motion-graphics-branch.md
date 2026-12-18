# Motion graphics branch: copycat, image-copycat and the motion study

Seedance renders people, rooms and plates. Everything graphic in a Base44 film (UI, type cards, lockups, end cards, notification bubbles, floating cards, split panels, kinetic type, symbol stings) is motion graphics and is never asked of Seedance. the project owner’s rule (Oct 5 2026): those elements go through the Codex skills copycat and image-copycat, informed by the Base44 motion study. This branch runs in parallel with steps 5 to 7 and feeds the build sheet's composite plan.

## Where the pieces live

| Piece | Path | Role |
|---|---|---|
| copycat | `copycat/SKILL.md`, `references/frame-replacement.md`, `references/motion-reconstruction.md`, `references/after-effects.md`, `scripts/analyze_reference.py` | Default: export every frame of a motion reference, edit the source frames with the new content, reassemble on the original timeline. Texture, grunge, creases and imperfections are fidelity, not decoration. Native editable reconstruction only when asked. |
| copycat2 | `copycat2/` (+ `scripts/review_gate.py`, `tests/`) | Same job with proof samples and an executable review gate; use when the project owner asks for Copycat2 or for fidelity verification. Never switch silently from copycat. |
| image-copycat | `image-copycat/SKILL.md`, `references/video-index.json` (nine films, 486 segments), `references/source-register.md`, `references/motion.md`, `scripts/reference_post.py` | Adapt an approved frame or segment of the nine Base44 films (B44-01 to B44-09) into a post or companion asset: pick the source composition, replace content inside it, never invent a layout. `shortlist --query` to find candidates, then inspect real frames. |
| Base44 motion study | `[user-supplied source]` | The measured source audit of the nine films. Read `audit/effective-guidance.md` first (Audit 02 corrections supersede inherited broad claims). `audit/data/shot-recipes.json` = measured mechanism recipes (proposed, not verified native templates). `audit/data/brief-contract.json` = how a supported claim connects to UI proof, shot purpose, camera and continuity fields, graphic layers, sound and joins. `audit/data/effective-rule-overrides.json` = machine-readable corrections. `evidence/source-audit.json`, per-film `*-measurements.json`, `*-timestamps.csv`, `*-12fps-frame-map.csv`, loudness. `media/` holds 960 px proxies, not fidelity masters. |
| Originals | `[user-supplied source]` (films), `00_source/figma/` (asset kit) | Fidelity masters and the official logo, symbols and textures. |
| The Claude-side twin | `copycat/` and `base44-motion-v1` | Same workflow on this side; base44-motion-v1 holds the frozen rules and AE tooling. The motion study's audit corrects some of v1's inherited claims (late onsets exist; no universal beat prohibition; mix targets are delivery choices). |

## When the branch runs

- The brief has a composite: a device screen, a notification bubble, a floating card, a prompt-box match cut, an end card, supers or captions. Seedance supplies a dark, white or green-screen plate; the graphic is built here.
- The brief names a reference animation to copy ("like this GIF", "same motion as", "use copycat"). Copycat owns the motion; Seedance only supplies any photographic plate that the reference's photographic slots need.
- The brief is a Base44 post or companion asset derived from a film frame. image-copycat owns it end to end.
- A brand film mixes live plates with the paper world (type cards, UI on paper, lockup). The plate comes from this skill's main pipeline; the paper world comes from the motion study's recipes and base44-motion-v1.

## How it runs

1. **Classify the job** per the audit's first rule: exact copy, source-frame content replacement, native editable reconstruction, or new brand story. Declare what must be identical and what may change, in the build sheet.
2. **Find the source motion.** For a Base44-native element, `python3 ~/.codex/skills/image-copycat/scripts/reference_post.py shortlist --query '<element and visual need>'`, then inspect the real frames of the shortlisted segment in `brand-motion/00_source/`. For an external reference, `python3 ~/.codex/skills/copycat/scripts/analyze_reference.py <ref> --out <work>/reference` and read the contact sheets plus dense frames around every cut.
3. **Measure, do not eyeball.** Use the study's measurements for Base44 segments (onsets, holds, curve samples, frame maps) and the motion-copy method for external references (per-frame background fraction, pure-background column runs for true scale, `tblend=difference` for hold vs move, grid-phase unwrap instead of FFT phase correlation on periodic grids). Bake measured per-frame curves into lookup tables rather than fitting a bezier.
4. **Write the recipe into the build sheet's composite plan**: source segment or reference, frame range and cadence (native 24/25 fps for exact copies; 12 fps only as a separately requested derivative sampled by time), locked elements, replaceable slots, replacement content, fonts (Dazzed SemiBold display, Geist body, actual font files), logo as artwork, textures (dot screen and paper grain on grounds, grunge on symbols, none on UI), sound cues.
5. **Build with copycat**: edit source frames by default; prove the hardest moving replacement with a short sample before scaling; keep the source-to-output frame map; preserve holds and stepped motion; no added smoothing or crossfades.
6. **Marry it to the Seedance plate**: track the plate's screen or surface (rigid per-frame fit, no chaining; Savitzky-Golay smoothing; occluder masks for fingers and bezels), match focus by the plate's edge-width measure, let the plate's light and grain through (multiply blend), keep bubbles off the face (per-frame face track), re-time audio with any re-timed segment, verify onset vs cut.
7. **QA as copycat does**: aligned source and result at the same size and time, typography and logo fidelity, texture, old-content remnants, encoded dimensions, cadence, duration, full decode, audio tail. For image-copycat jobs run its `verify` and deliver `result.json` with the before/after.

## Rules that travel with the branch

- Source fidelity beats generic dynamism: do not add a whip, morph or transition absent from the reference; a 2D graphic has no photographic camera.
- A recipe from `shot-recipes.json` is a proposed mechanism until it has been built, compared, reopened and rendered again.
- Copy capacity is part of every template: longer copy means new chunking or layout, never a silently shrunk hierarchy; vertical delivery is a composition check, not a crop.
- Claims connect to UI proof through the brief contract; older films do not establish current product capabilities.
- Keep review notes out of the artwork and out of the Seedance prompt.
- The motion study, the nine films and the Figma kit are approved reference material; that does not make a new output approved for publication. the project owner reviews the first of every format.
