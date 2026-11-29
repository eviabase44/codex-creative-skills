# Motifs and source lessons

## Build a motif

Start from the idea, choose something the camera can see, then vary its meaning.
Record `meaning → first appearance → changed context → payoff → project-specific restriction`.
Avoid illustrating every lyric literally. A gesture, material, empty space, lighting relationship, or repeated composition can carry an idea across different scenes.

In KING OF NUTTEN, the project describes dignity in having nothing. Its crown is expressed through a sun halo, chalk, a practical bulb, and a hand tracing empty air. Empty pockets recur in different circumstances; open hands provide a closing image. This is a useful example of a coherent motif system. A ban on a physical crown belongs to that story alone.

## Provenance

Extracted on 2026-10-06 from the user-provided `KING_OF_NUTTEN_COMPLETE.zip`:

- `07_DOCS/00_PRODUCTION_BIBLE.md`: concept, character/world rules, song map, edit plan.
- `07_DOCS/01_PROMPTS_film_01-05.md`, `02_PROMPTS_film_06-10.md`, `03_PROMPTS_film_11-15.md`: fifteen production-clip prompts, some with internal cuts.
- `07_DOCS/04_PROMPTS_dance.md`: three coverage prompts combining full-body movement, material inserts, and portrait or distant coverage.
- `07_DOCS/manifest.json`, `shotlist.csv`, `05_AUDIO/song_vocal_timings.json`, `04_EDIT_timeline_pieces/concat_order.txt`: timing and handoff evidence.

The supplied final file was probed as 1920×1080, 24 fps, H.264/AAC, 182.000 seconds. The extraction reviewed production documents and file metadata; it did not establish frame-by-frame adherence, lip-sync quality, or the quality of every generation. Treat “100% matches” in original prompts as an aspiration, not verified performance.

## Generalize with these corrections

- The caption JSON contains 99 phrase-level entries, spanning 30.12–171.86 seconds. It is not a complete word-level alignment and does not independently establish all musical sections.
- The archive describes a separate 215-second / approximately 102 BPM master for dance. The cut uses the 182-second master. Do not transfer duration or groove measurements between versions without checking.
- The concat file contains original build paths, not portable archive paths. Rebuild it from the actual edit files.
- Raw-source URLs and final lip-synced versions are distinct; select the conformed replacement when recreating the delivered cut.
- Embedded service reference tokens and `seedance_2_5` settings were recorded by the source documents. Their availability, portability, and current API validity were not verified.
- Hard cuts, handheld motion, strong backlight, no fill, Caribbean locations, and the specific cast/wardrobe are an optional project treatment. They are not defaults for unrelated briefs.
- Some archive directions are internally difficult or inconsistent. Validate anatomy versus screen direction, feasible framing, material state changes, and action timing rather than inheriting every number literally.

The generalized workflows, frame-based checks, and reusable templates in this pack are adaptations. They were not supplied as ready-made skills in the archive.
