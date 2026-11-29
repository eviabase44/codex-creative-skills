# Continuity ledger

## Reference register

| Asset ID / actual file | Reference role | Fixed facts | State shown | Scene applicability | Conflicts / resolution |
|---|---|---|---|---|---|

Roles can include identity, anatomy, wardrobe construction, worn state, material detail, location, or look. Keep provider IDs in a separate mapping, with the service/project and verification status. Do not carry the source archive's character token into a different cast.

## Fixed character record

```text
Character ID / name:
Fixed appearance anchors:
Wardrobe construction and accessories, including anatomical sides:
Reference files actually available:
Allowed story-driven identity/costume changes:
```

## Shot states

| Shot ID | Start state | Action causing change | End state | Incoming/outgoing match | Evidence status |
|---|---|---|---|---|---|

Start/end state can include:

- Body position/orientation, support surface, gaze target and emotional stage.
- Left-hand object, right-hand object, prop positions, remaining contents.
- Clothing condition, openings, wetness/dirt/damage, accessory visibility.
- Subject travel in world and screen space, camera side of axis, focus target.
- Fixed light-source location and time/weather.

Use only scene-relevant fields. A watch on the left wrist does not become a right-wrist watch because it appears screen-right. A light fixed west of the character does not move east when the camera reverses.

## Cut inspection

Inspect the outgoing action before the cut and the incoming continuation after it. Check whether the action repeats, disappears, jumps phase, or changes hands. Allow overlap chosen for readability and purposeful temporal ellipses; label them in edit notes.

For a material insert, identify the parent shot and retain the same garment, hand, object state, movement phase, and light source. Check that the detail is geometrically plausible: a wrist from another side or a dry shoe immediately after a puddle may break the link.

## Review report

| Shot / timecode | Observed fact or prospective risk | Evidence examined | Viewer effect | Minimal fix | Status |
|---|---|---|---|---|---|

Use `observed`, `prompt conflict`, or `unverified` as evidence labels. Example: “Prompt conflict: accessory lock places the watch on the left wrist, while the insert describes the watch on the right hand. Correct the insert's anatomical side.” Do not claim the generated shot contains this error unless inspected.
