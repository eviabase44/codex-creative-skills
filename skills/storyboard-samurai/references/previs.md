# Production previs and model handoff

Use for a full storyboard, a test of this skill, or a production handoff. The intended final video appearance must be visible in the images. A numbered grid of illustrative scenes is only an overview.

## Lock the visual world

Create and inspect a reference frame that establishes the cast, wardrobe, set, palette, materials, light direction, lens family, and composition. Distinguish face identity from changing paint, makeup, clothing state, and props. Register actual files by role; do not describe nonexistent character references as available.

Prove the difficult reveal or transition early. If it fails visually, repair it or change its execution before generating all supporting shots. A failed illusion must not become an approved image merely because its prompt described the desired effect.

## Coverage ledger

Map every meaningful on-screen action to a shot and an actual image. Include:

- Establishing/master geography and both sides of important interactions.
- Every script-relevant phone, screen, hand, product, object, and process insert.
- Reactions after their causes, including the human response to the prestige.
- Start and end states for consequential change; intermediate states where a join or reveal depends on them.
- Exact UI messages, labels, typography, assets, and the states in which they appear.

Do not replace an insert with a note saying “show app here.” A representative frame is enough for a simple continuous action; it is not enough for an interface changing states or a complex reveal. Panel count follows coverage, not the nine-panel homework.

## Generate assets, then assemble the board

Generate separate clean full-frame images with stable filenames such as `S05-A.png`. Keep shot numbers and annotations outside the pixels used as video-model inputs. A contact sheet is assembled from those originals, not cropped back into “full-size” assets. Save native resolution; report it accurately. Preserve the aspect ratio without silently cropping away story clues.

Use reference images for identity, wardrobe, location, and state continuity. Inspect actual outputs at useful size. Correct unreadable text, missing inserts, changed face or garment, wrong hands, inconsistent screen direction, or reveal mechanics that do not work. Track accepted, rejected, and conditional assets separately.

For UI, supply clean editable screen plates when readable text must survive video generation. The plates should follow the displayed look and exact copy. They are compositor inputs, not an excuse to leave a required screen absent from the visual board.

## Handoff for one continuous shot

Provide a self-contained prompt and a manifest entry with:

```json
{
  "shot_id": "S05",
  "start_seconds": 18,
  "duration_seconds": 6,
  "size": "INSERT",
  "lens": "85mm spherical",
  "angle": "frontal",
  "camera_motion": "locked",
  "keyframes": [
    {"id": "S05-A", "file": "frames/S05-A.png", "role": "start", "at_seconds": 0},
    {"id": "S05-B", "file": "frames/S05-B.png", "role": "end", "at_seconds": 6}
  ],
  "reference_assets": [],
  "state_in": "screen waiting for tap",
  "action": "tap; result appears; finger withdraws",
  "state_out": "result held readable",
  "dialogue": "",
  "sound": "single tap",
  "exit_cut": "straight cut after readable hold",
  "compositing": "track the supplied UI plate to the screen",
  "prompt_file": "prompts/S05.txt"
}
```

Use project-relative asset paths so the package travels. Store actual provider IDs separately if a named engine later requires them. Verify that all referenced files exist, every shot has visual coverage, and durations total correctly without counting multiple panels as multiple takes.

Each prompt carries identity, world, relevant state, camera, action, light, attention, and performance. Describe movement mechanically. Keep editing, screen replacement, sound mixing, and effects assembly outside the instruction for a single model take. Without a named model, remain provider-agnostic and make no unsupported claims about first/last-frame controls or clip length limits.

## Effects and difficult joins

Separate the intended composite from its source elements. Label clean plates, performer/wardrobe references, intermediate frames, and final-look targets. Give the compositor the order of operations, mask ownership, and the trigger for a reveal. Do not imply that an empty background plate is a successfully generated concealed performer.

For a match cut, check actual outgoing/incoming position, scale, and direction. For a concealed figure, inspect whether the figure is already obvious. For screen transitions, show both UI states. If exact geometry requires finishing work, name that dependency and supply the materials; do not certify a seamless generated join from prompts alone.

## Deliver and review

The complete package contains the hero and story foundation; pledge/turn/prestige with surprise analysis; continuous story run; shot coverage and cut reasons; visual and continuity bible; clean keyframes; per-shot model prompts; portable asset manifest; and the visual storyboard. Provide a readable overview plus large individual panels. A timed still-board preview is useful but must be labelled as a timing aid, not rendered video.

Inspect the assembled board as well as the source images. Record observed defects separately from untested video risks. Still frames establish the intended look and blocking; they cannot establish final acting timing, audio sync, temporal identity stability, or audience surprise. Preserve that distinction without burying the actual deliverable under caveats.
