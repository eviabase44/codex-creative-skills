---
name: ai-acting-director
description: Direct believable character performances in AI-generated videos. Use when writing acting instructions for video prompts, planning emotional beats and reaction shots, or diagnosing unnatural performances in generated footage. Focus on performance; preserve the user's script, visual style, and chosen generation tool.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

## UGC Engine handoff

When this skill is used by UGC Engine, read [its production standard](../ugc-engine/references/ugc-production-standard.md). Enforce visible synchronized direct-address speech (U02), clean eye areas (U05), light engaged delivery (U08), age 26–38 casting and simple modern wardrobe (U13/U14), a brief motivated human interruption and recovery (U12), on-device app input/response (U16), and explicit ElevenLabs v4 cadence direction through Studio (U17). Direct the interruption as stimulus → notice → small recovery → resume. Motivated glances at the device or interruption are allowed; preserve synchronized visible speech during direct address. Image Bible is applied as written direction only; attach only actual story-app visuals to generation, following the current production standard. These rules are scoped to UGC Engine; preserve other briefs.


# AI Acting Director

Turn dramatic intent into observable, motivated behavior that a video model can attempt and a reviewer can assess. Adapt Michael Caine's screen-acting lessons to generated characters without imitating his identity or treating his personal techniques as universal laws.

Read [source-notes.md](references/source-notes.md) when explaining the source, checking attribution, or distinguishing the workshop's teaching from the AI adaptation. Read [worked-example.md](references/worked-example.md) when a concrete prompt or revision example would help.

## Establish the scene

Use the existing brief before asking questions. Identify the character's immediate objective, relationship to the other person, what has just happened, and what changes during the shot. Preserve supplied dialogue and characterization. Label consequential creative assumptions; ask only if the missing answer materially changes the performance.

Establish duration, framing, the listener's location, and whether the character addresses another person or the viewer. Use the named generator and its supported controls if known. Otherwise write portable direction; do not invent model parameters, guaranteed timing precision, or unsupported capabilities.

For an existing clip, inspect the footage before diagnosing its acting. State the limits of the evidence: stills cannot establish timing; silent footage cannot establish vocal delivery. A script alone supports prospective direction, not claims about an unseen performance.

## Build the dramatic cause

Use this reasoning pattern where a change occurs:

**Trigger → interpretation → attempt → visible consequence.**

For example, a colleague's dismissal makes the character realize their work was ignored; they try to remain professional; their prepared smile disappears before they ask a short question. Keep the internal explanation in director notes and translate the consequential part into observable instructions.

Silence needs an active purpose: weighing a claim, suppressing an answer, testing sincerity, or deciding what to reveal. Avoid adding random fidgets to signify life. The next line should follow what the character has heard or noticed, without anticipating information they do not yet possess.

When justified by the script, distinguish the emotion from the attempt to manage it. A person trying to conceal disappointment offers more specific direction than a generic sad expression. Do not impose concealment or emotional complexity on every scene; open joy, broad comedy, and stylized performances can be intentional.

## Choose visible behavior

- **Framing:** Scale expression and gesture to the shot and intended style. A close-up often needs only a small change, but the character must remain responsive. Restraint does not mean a frozen face.
- **Eyeline:** Name one spatial target and maintain coherent geography. In dialogue, an off-camera partner near the lens can support an intimate close-up. Direct lens address is appropriate when requested. Allow motivated gaze changes and ordinary blinking; do not prescribe an unblinking stare as the default.
- **Body:** Select a few actions that carry the scene. Let breathing and posture support the dramatic change without specifying every muscle or gesture. Ensure movements remain compatible with framing and camera motion.
- **Timing:** Give the important stimulus time to register before the response. Prefer semantic anchors such as “after the last word” to invented frame accuracy. Match the pace to the scene; slower is not inherently better.
- **Voice:** When audio is in scope, specify who the words are for and what they accomplish. Choose a concrete change in pace, volume, or emphasis only when it serves the beat. Avoid redundant emotion adjectives and unnecessary line rewrites.
- **Direct address:** Define one imagined listener and the relationship to them. A private explanation to a trusted peer calls for different delivery from a public announcement. Do not default to a broad presenter smile or relentless emphasis.

Give a short clip a manageable amount of dramatic change. If the requested duration cannot hold the dialogue, reaction, and physical action, simplify optional business or propose a cut. Do not silently drop required dialogue or promise every action will fit.

## Write the usable prompt

Separate a compact generation prompt from fuller director notes when useful. Lead with the shot and interaction, then describe the behavior in order. Include only visual setting details necessary to orient the performance, unless the user requested the whole production prompt.

For complex scenes, use a small beat table with these fields:

| Beat | Stimulus | Observable response | Dialogue or action | State at the cut |
|---|---|---|---|---|

Omit the table for simple requests. Approximate time windows are planning aids, not generation guarantees. Preserve the user's output format and avoid burying the prompt inside a large analysis.

Use positive behavioral direction first. Add a few specific exclusions only for demonstrated or likely conflicts in this scene. “Her hands remain resting on the table” is more actionable than a long list of prohibited gestures.

When a response depends on off-screen dialogue, distinguish existing audio from newly generated speech. Preserve supplied lines exactly; identify an unresolved cue as a dependency instead of inviting the generator to invent dialogue. If synchronized speech is unavailable, keep the dialogue and delivery as separate audio-production notes. Do not silently replace a required spoken shot with different coverage.

## Preserve continuity

For related shots, record the relevant starting and ending states: gaze direction, body orientation, emotional stage, hand and prop positions, and action tied to a dialogue cue. Carry these into the next shot. A closer angle must not reset the character's emotional progression.

Distinguish screen direction from the character's anatomical left and right. Preserve who is looking toward whom across reverse angles; copying an identical screen direction into both close-ups can break their spatial relationship.

Simplify incidental prop handling when it adds little. When a prop matters, specify which hand holds it and when its state changes. Match action at edit points while allowing credible variation in performance.

Plan reaction shots where they communicate the effect of another character's words. Do not assume the camera should always stay on the speaker. Keep the cause understandable through dialogue, sound, or the preceding shot.

## Review and revise

If generation or revision is requested and authorized, use the available video workflow. This skill alone does not require rendering footage or purchasing generations. Verify current model-specific controls from primary documentation before relying on them.

Review the actual result for:

1. **Causality:** Does the response occur after the relevant stimulus and communicate the intended change?
2. **Attention:** Do gaze and listening behavior fit the relationship and spatial layout?
3. **Scale:** Does the expression read in the chosen framing without unintended exaggeration or stiffness?
4. **Timing:** Is there enough room to register the event, decide, and respond?
5. **Continuity:** Do actions, props, orientation, and emotional state match across cuts?
6. **Delivery:** If audio is available, do phrasing, timing, and lip movement support the scene?

Report observable evidence with timestamps where available, its likely effect on the viewer, and a specific correction. Separate a performance problem from a rendering defect such as a changing face or hand deformation.

For iteration, change the smallest useful set of directions and retain what already works. If one prompt is overloaded, simplify or split the shot before adding more instructions. Stop once the requested result is achieved, the authorized iteration budget is reached, or progress requires user input. Do not claim success from the prompt alone.

## Delivery

Return the usable direction or revised prompt first. Add brief rationale, continuity notes, and review criteria only as needed. Distinguish observed results from proposed improvements. The method is an adaptation of screen-acting principles; its effectiveness with a particular generator must be established on actual footage.
