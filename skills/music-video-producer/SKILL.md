---
name: music-video-producer
description: Plan and coordinate AI music video production from a supplied song or concept, including song mapping, visual motifs, coverage, shot prompts, and edit timing. Use for a complete music video or a substantial song section; retain narrower skills for isolated camera or acting questions.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Music Video Producer

Turn the actual soundtrack and the user's idea into a producible film plan. Scale the work to the request: a concept needs concepts; a production request needs assets and an edit. Planning alone does not establish that footage was generated or reviewed.

## Direction and scope

For shot lists, prompts, storyboards, or direction revisions, read and apply the available sibling skills `../camera-language/SKILL.md` and `../eye-candy/SKILL.md`. For characters use `../ai-acting-director/SKILL.md`; for photographic work use `../image-bible/SKILL.md` and its approved style guide. Resolve these from the installed skills root when necessary. If unavailable, disclose that and use the explicit camera, continuity, cut, and performance fields below without claiming those skills were applied.

Carry their guidance into one coherent deliverable, avoiding duplicate shot tables. Preserve the user's cast, visual style, reference-recreation requirements, song, duration, and platform. The photographic default is warm, tactile editorial realism with motivated light, believable materials, relaxed behavior, and women given equal creative weight in unspecified varied casting. Flash and fashion remain optional branches. This skill does not load a LoRA.

## Establish the audio truth

- Identify the exact master and version. Measure the local file rather than trusting a filename, model summary, or claimed duration. Keep alternate masters separate; BPM from one version does not establish the tempo of another.
- Listen to the track when playback is available. Use waveform/transcription evidence for section and vocal boundaries, then verify important cuts by ear. Label phrase-level captions as phrases; do not infer exact word boundaries from them. If listening is unavailable, mark the map provisional.
- Map the requested passage into sections and meaningful cues. Use rational frame rate and integer edit frames, with exclusive out points. Convert from measured audio time consistently and disclose any end rounding. Do not stretch the song or accelerate speech to fit an assumed length.
- If no audio is provided, progress with a clearly provisional concept and approximate beat map; request the audio only when exact timing or sync depends on it.

## Build the film

1. Define a one-sentence dramatic idea and an observable change. Build visual motifs with an introduction, variation, and payoff; use a restriction only when it protects this film's meaning. Read [motifs and source lessons](references/motifs-and-source.md) for the extracted example.
2. Establish fixed character/world/look facts separately from changing state. Use `$continuity-supervisor` for a multi-shot state ledger or review. Choose camera and light logic that serve the current brief; do not impose the archive's backlight or handheld treatment.
3. Allocate coverage by song section. Distinguish narrative action, singing, dance, reactions, and inserts. Support repeated choruses with progression rather than automatically repeating identical pictures. Give each proposed technique a story reason and each cut a designed outgoing/incoming frame or sound cue.
4. Set timeline duration, anticipated generation length, usable source range, and payoff for every production clip. Extra handles are useful where supported, not compulsory. Select the actual trim after reviewing the render; never remove the essential action just because the archive used head trims.
5. Write prompts using [the shot and timing templates](references/production-templates.md). One continuous take per generation is the portable default. If the chosen service currently supports multi-shot generation and the user wants it, number internal shots and specify their cut points and continuity; otherwise generate separate shots and assemble them in the edit.
6. Use `$performance-lipsync-director` for singing or dance work and `$video-finishing-handoff` for assembly and delivery. Use these only for the requested stages. A request for a full finished video should continue through generation, inspection, correction, and finishing when available and authorized.

## Production decisions

Before relying on a named generator, verify current official controls for duration, references, audio, resolution, and multi-shot behavior. Keep the creative brief separate from provider parameters. Reference IDs from another project are provenance, not portable identity controls. Existing authorization governs renders and spending; skill invocation alone adds neither.

When the song is the only intended soundtrack, use silent plates where supported or deliberately remove generated audio in the edit. Preserve required dialogue, ambience, or sound design if requested. Render a representative difficult shot or join first when it can prevent costly rework; do not impose a test render on a prompt-only task.

Review actual results for identity, state, action payoff, framing, light, cut compatibility, and rhythm. Correct the smallest failing part within the authorized budget. If a tool or input blocks completion, deliver completed work and identify the concrete missing dependency.

## Delivery

Return the requested artifact first. For a full plan include the visual thesis, concise continuity bible, measured/provisional song map, shot/cut table, prompts, and edit notes. Maintain consistent IDs across all of them. For a produced video include the playable export, source/edit manifest, and an honest record of what was visually and aurally checked.
