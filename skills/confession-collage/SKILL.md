---
name: confession-collage
description: "Plan, revise or review a vertical first-person video or recurring series in the Confession Collage style. Use for spoken stories with timed captions, original inserts and a final reveal, including requests for a timing match or remix. Rendering requires a compatible user-supplied project."
---

# Confession Collage

Use this workflow for the requested video edit. For a static collage or an unrelated reference, use the workflow appropriate to that brief.

## Keep a series consistent

Before writing a new episode, review the current series notes and approved character references. Use the original performance to match the speaker’s pace, pauses and emphasis. Use the latest approved edits to time cuts, captions and reveals. List the problems, surprises and endings already used.

- Keep the speaker’s wardrobe, microphone and one-person delivery consistent. When showing a product, use a real recording of the action and its result.
- Change the setting or relationship and give the speaker a fresh problem from their own experience. Aim for a new development roughly every three seconds. End on a visible consequence.
- Reuse saved takes when replaying or revising an edit. Export each revision to a fresh folder. If the project combines 24 fps footage with 12 fps mattes, align them by elapsed time. Each matte frame covers two footage frames. Watch the reveal at normal speed and check the caption cues and sound against the action.

## Map the story

1. Keep the supplied script, language and performer. Assess the first three seconds without the brand and write down what the viewer would want to see next. Label this as an editorial judgment unless there is actual viewer feedback.
2. Choose a short headline and identify what matters to the speaker. Pair each spoken claim with the exact insert or list entry that supports it. Use a counter only for a meaningful, verified number. Plan a two-part chapter title, identify the sender if a message appears and reserve the strongest evidence for the reveal.
3. For one test, prepare one cut. For variants, prepare a version that follows the reference timing and a remix with its own rhythm. Use original or cleared inserts. Label mockups and never invent product evidence, claims or testimonials.
4. Without a renderer, hand off an edit plan with the spoken line, intended frame range, caption, insert and source for each beat. Flag missing inputs and estimated timing.

## Prepare the inputs

Use a trusted local project supplied by the user. Read its schema, cast list and timing notes. Build a fresh `story.json` using its example format and typeset artwork. If supported, use `--text` for a quick script test.

- Use `--actor` for a silent casting or timing preview. A casting board cannot deliver new dialogue. For a voiced edit, supply a single performance with `--footage` or ordered clips with `--takes`.
- If new takes are requested, confirm permission to use the performer’s likeness and voice, the available tools and the budget. Use the approved portrait and exact lines, leaving a clean pause after each take. Check existing jobs before retrying any uncertain submission. Report missing footage or mismatched voices.
- Unless the brief specifies otherwise, keep one speaker in an eye-level vertical phone shot, speaking casually to one friend. Keep the microphone below the mouth and maintain its appearance, the wardrobe, room, light and eyeline. Let the speaker react to the evidence and save the laugh for the turn. Capture objects, receipts or product events as separate inserts.

## Render and revise

The optional [Bash launcher](scripts/run) forwards arguments to the executable `run` in the supplied project. Review and trust the external executable before using it. Replace the example project path with its absolute directory and adjust the launcher path if you installed elsewhere. Run from the project root with a fresh output directory for each cut. The filenames below are fictional.

```sh
export CC_HOME="/path/to/your/rendering-project"
LAUNCHER="${CODEX_HOME:-$HOME/.codex}/skills/confession-collage/scripts/run"
cd "$CC_HOME" || exit 1
"$LAUNCHER" --script story.json --mode match --out outputs/match
"$LAUNCHER" --script story.json --mode remix --seed 0 --out outputs/remix
"$LAUNCHER" --script story.json --takes first.mp4 last.mp4 --proof screen.mp4 --plate room.jpg --out outputs/cut
"$LAUNCHER" --timeline outputs/cut/timeline.json --out outputs/revision
```

For a script change, regenerate from the story. For precise revisions, edit a copy of the timeline's shots, captions and story. Check boundaries in whole frames at 12 fps. Use word cues when available and mark estimated caption sync otherwise.

## Inspect the cut

Review the playable `edit.mp4` alongside `frames.jpg`, `review.json` and `frame-map.json`. Check the mouth, hands, microphone, hair, expressions and object continuity. Correct caption overlaps, inaccurate text, premature reveals and unintended cuts. Deliver the review MP4 and editable timeline privately.

For an explicit Copycat v3 comparison, use `--pilot open` or `--pilot proof` with a matching excerpt. Compare the reference on the left with the new version on the right. Keep the reference out of the deliverable. Record the file hashes and leave approval pending until the reviewer confirms that version. Do not publish from this workflow.
