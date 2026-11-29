---
name: hybrid-editing
description: Ask who or what to replace in an existing video shot, map the replacement references, and write Seedance 2.5 hybrid-editing prompts that preserve source action, timing, and camera work. Use for character, wardrobe, prop, and environment replacements, including video-reference plus character-sheet workflows in Weave.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Hybrid Editing

Turn an existing shot and replacement references into a focused Seedance 2.5 editing prompt. The source video supplies the performance and cinematography; replacement assets supply only the attributes the user wants changed. This skill prepares prompts and setup guidance. It does not generate footage merely because it was invoked.

Default to Seedance 2.5 in Weave for this user's workflow unless the current request specifies another host. Do not switch generators without being asked. A source video plus character sheets is a valid input arrangement; an additional first-frame image is not mandatory.

## 1. Ask what changes

Use the conversation and supplied assets first. When the replacement is unspecified, ask this before writing a final prompt:

> Who or what should I replace in the shot, what should it become, and which image or character sheet defines each replacement?

If helpful, offer character, clothing, object, or environment as short choices. Ask through an available user-input tool, otherwise in chat. Do not repeat information the user already supplied. If all mappings are clear, proceed directly. Ask only a targeted follow-up when a source subject, target identity, or allowed change remains ambiguous. A necessary unanswered mapping stays pending; do not invent it.

For example, “replace the woman beside the door with the character in Image 1” is enough to begin. “Replace both people with these three sheets” requires clarification.

## 2. Establish the replacement map

Inspect the source and relevant replacement images when accessible. Identify each source subject by a stable visible descriptor and its initial location or first appearance, then give it a consistent label. Do not identify a real person by name from their appearance. Track the same subject through crossings, cuts, occlusions, exits, and re-entry. Position labels alone, such as “the person on the left,” may become ambiguous as people move.

Record only what matters:

| Source element | Replacement reference | Allowed changes | Preserved behavior or relationship |
|---|---|---|---|
| Performer A, initially beside the doorway | Image 1 | Face, hair, specified clothing | A's performance, path, timing, and interactions |
| Mug held by Performer B | Image 2 | Mug design and material | Grip, contact, trajectory, orientation, and placement |

For a simple replacement, a sentence is sufficient. For multiple characters or objects, name every mapping separately. Do not use “Images 1–4 correspond to the four people respectively.” Reuse the platform's actual asset labels and ordering; a written tag does not attach or connect an asset.

If assets cannot be inspected, ask for the missing source or reference when necessary, or draft from the user's description with the limitation stated. Still frames cannot establish movement or timing. Do not invent timestamps, lens metadata, failure diagnoses, or observed behavior from unseen footage.

### Character sheets

- State that multiple panels or views depict one character, when they do. If several sheets belong to one character, bind them explicitly to that same replacement. Preserve the source cast count and each person's screen time, unless the user asks otherwise.
- Assign only the intended identity, hair, clothing, or design attributes to the sheet. If the user asks for a complete character replacement from a sheet without more detail, assume face, hair, and outfit come from it and briefly state that assumption. A face-only change preserves source clothing and body appearance.
- The source video controls pose through time, expression changes, gaze, gesture timing, interaction, and camera. The sheet's turnaround poses, expression samples, background, typography, panel layout, and view order do not direct the shot.
- A sheet is not automatically a first frame or a storyboard. Do not animate its panels, introduce duplicate characters, or instruct a turnaround unless requested.
- Multi-view sheets are supported; do not blame them categorically. If a result suggests conflicting pose or outfit cues, propose a controlled comparison using one consistent view while holding the video and prompt constant. Describe this as a diagnostic, not a guaranteed improvement.

### Other replacement types

- **Wardrobe:** Specify garments and accessories that change. Preserve identity, anatomy, performance, and interactions. Let fabric follow the source body motion.
- **Objects:** Specify which instance changes, its owner, count, grip, support surface, and relevant contact or occlusion. Preserve its path and state changes. Flag a material incompatibility, such as replacing a handheld cup with a full-size bicycle, and ask which constraint may change instead of promising both exact action and incompatible geometry.
- **Environment:** Preserve performer action, positions, foreground props, support surfaces, usable distances, and camera trajectory. The new environment must accommodate existing contact and movement. Preserve source lighting unless relighting is requested; if it is, keep that exception explicit.
- **Removal:** If explicitly requested, describe what fills the vacated area and preserve unrelated action. Ask only when removing a contact partner would make the intended action unclear. Do not invent a replacement.

## 3. Preserve the shot's direction

Before writing or revising video direction, read the available companion skills if not already read in this conversation:

- `~/.codex/skills/camera-language/SKILL.md`: inherit the source framing, camera path, perspective, screen direction, and continuity. Do not add a new lens, move, or angle by default.
- `~/.codex/skills/eye-candy/SKILL.md`: retain the source cut order, rhythm, and matched action at joins. Do not add transitions, speed ramps, or effects to improve an action-preservation brief.
- `~/.codex/skills/ai-acting-director/SKILL.md`: preserve observable performance, gaze targets, reactions, hand and prop states, and response timing. Do not add fresh emotional interpretation or gestures.
- `~/.codex/skills/image-bible/SKILL.md` for photographic work: the explicit source shot and supplied replacement references take precedence. Do not import new characters, room remixes, poses, or lighting into a preservation task. When the user leaves a new photographic appearance unspecified, use compatible natural directional light and believable skin and materials; never change action to satisfy a style default.

Apply the relevant guidance within this skill's compact output. Do not expand a single-shot replacement into an unsolicited storyboard or full production plan. If a companion is unavailable, disclose that briefly and apply the preservation rules here without claiming it was read.

## 4. Check the host only as needed

Read [Seedance and Weave notes](references/seedance-weave.md) when choosing a mode, giving settings, or troubleshooting configuration. Check current primary documentation or the connected model contract before naming available controls. Preserve a verified configuration already established in the conversation.

A Reference task guides a new generation; an Editing task modifies the input video. A node called “Reference” may also provide editing, depending on its exposed task settings. Prompt wording alone does not prove which backend task was submitted. Do not claim the user's mode is wrong without evidence. Missing controls in a connector do not prove they are missing from the web UI.

Do not block an otherwise clear prompt request solely because routing is unverified. Provide the prompt and one concise setup caveat. If given a Weave flow URL, use the available Weave connector to inspect its exposed inputs before asking the user to transcribe them. Do not claim that the exposed input contract reveals the whole internal node graph.

## 5. Write the prompt

Lead with the editing task and explicit replacements, then establish what each reference controls. Keep the prompt proportionate to the shot. Prefer positive preservation instructions and a few relevant exclusions over a generic artifact blacklist.

Use this as a flexible base, not a form that must retain every line:

```text
Edit @Video1. Replace [unambiguous source element] with
[replacement] from @Image1.

@Video1 supplies the complete performance and shot structure:
action order, timing, movement paths, pauses, interactions,
camera movement, framing, and cuts. Preserve these.

@Image1 supplies only [allowed appearance attributes].
[For a sheet: Its panels are views of one character, not poses
or a sequence to perform.]

The replacement inherits the original element's positions,
orientation, contact, occlusion, entrances, and exits at the
corresponding moments in @Video1.

Keep [unaffected cast, props, environment, lighting, or audio
that actually apply]. Change only [authorized scope].
```

Remove unused instructions and fill every bracket before delivery. Add each additional replacement as its own explicit mapping. If the user provides a fixed prompt or exact wording, preserve it except for the requested edits.

Do not rewrite all choreography when the video already defines it. If an observed failure needs a correction, add one concrete source-grounded action anchor, such as the hand that keeps holding a prop or a reaction that follows a cue. Integer-second timestamps may help identify an edit interval, but they are not a guarantee of frame-accurate motion. Preserve supplied dialogue and existing audio when in scope; do not invent speech, music, or sound design.

If the user explicitly permits camera, action, audio, or lighting changes, remove the conflicting lock and define that exception. The skill's defaults never override the user's requested change.

## 6. Deliver and diagnose

Return the ready-to-paste prompt prominently, followed only by useful reference mapping and verified setup notes. For simple cases, use one prompt block and a sentence of explanation. Explain any material assumption or unresolved limitation. Do not deliver a long generic checklist.

Before delivering, check that every replacement maps to a specific source instance, character-sheet views cannot be mistaken for extra cast, allowed changes do not contradict preserved behavior, and no invented action or camera move has entered the prompt. An instruction to preserve timing is an objective, not proof of exact preservation.

When debugging, inspect the result alongside the source if available. Separate identity drift, action changes, timing drift, contact failures, and camera changes. Revise the smallest relevant instruction or input. Suggest a short continuous-shot comparison or one consistent character view when it tests a specific hypothesis; do not prescribe repeated paid generations without a plan.

For genuinely frame-exact interactions that continue to fail, explain that keeping the original performance through masking/compositing may be necessary. Do not silently abandon the user's chosen Seedance workflow or claim a prompt guarantees identical frames. Generating, uploading, or modifying live workflows requires the user's request and the applicable tool's authorization rules; ordinary prompt delivery needs no extra approval.
