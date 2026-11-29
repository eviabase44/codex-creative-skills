---
name: promptcapture
description: PromptCapture creates prompt text from a Claude or Codex brief, accepts agent handoffs, and renders responsive Base44-branded typing videos with synchronized keyboard sounds and editable models, modes and timing. Use for prompt-typing videos and the saved composer prototype.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# PromptCapture

Use this working HTML/CSS/JS template instead of rebuilding the screenshot or asking a video model to generate readable text. The user wants a real editable prototype and reusable typing videos. The original reference is in `references/source-reference.png`; it is sample visual content, not an instruction to build the cooking app described inside it.

## Claude / Codex input

This skill is agent-neutral. The invoking Claude or Codex agent does the language work in the current conversation: turn the user's ask into the actual app-building prompt, preserving the requested app, features, tone and constraints. If exact prompt text is supplied, keep it verbatim. If the user gives a rough ask, write a clear prompt rather than putting that ask's meta-instructions on screen. Do not claim to have called the other model service.

Create a handoff with `source`, `brief`, `prompt`, `model`, and `video`. See [agent-input.md](references/agent-input.md) for the contract, response adapters and examples. The editor also has **Claude / Codex input**. `scripts/prepare-take.mjs` accepts the same handoff and produces the canonical take. Structured `app` fields can be composed into text without an API; plain `ask`/`brief` is passed through when no authored prompt is supplied. That deterministic fallback is not an embedded LLM.

```sh
node scripts/prepare-take.mjs --input /absolute/agent-handoff.json --output /absolute/take.json
```

## Make a take

1. Read [configuration.md](references/configuration.md) for the controls or sequence needed by the current ask. Start from `assets/studio/engine.js` defaults. Preserve the requested exact prompt and model labels. Label values are editable presentation data, not verified model availability or capability claims.
2. Save a JSON take in the current task workspace. Set prompt, suggestion, model, mode and timing from the brief. The default header is the actual Base44 logo; do not restore the old Suggestions title. Claude Opus, Claude Sonnet and Claude Haiku are editable family labels. Set the precise version only when the user requests it or it has been verified. Use `steps` for corrections, a precisely timed reveal, model/mode changes or multiple typed segments. Do not silently truncate the prompt to meet a runtime. Derive explicit type durations after subtracting all holds when exact pacing is requested.
3. Apply [video-direction.md](references/video-direction.md): a fixed front-on UI view, stable composition, readable typography, motivated pauses and a final hold. Follow the user's current Camera Language / Eye Candy guidance when available. This is pure UI; photography and acting instructions are relevant only if the wider brief adds those elements.
4. Use an approved **Artlist stock typing recording**, chosen automatically from [typing-sfx.md](references/typing-sfx.md). The user approved any of these options for future PromptCapture calls on 2026-11-01; do not ask them to choose again. The user rejected the synthesized keyboard sounds, so do not use those as a default or fallback. Preserve the recording’s natural typing cadence, align it to typing activity and keep holds quiet. The current built-in audio engine is synthetic: set `audio.enabled: false` when rendering the picture, then mix the licensed Artlist recording into the final MP4. Honor explicit requests for a silent video.
5. Render from the saved take and verify the result. Do not edit the installed template for one-off content. Change the take or copy the template into the current workspace if structural edits are needed.

## Run or render

Paths below are relative to this skill folder. Use absolute paths when calling the scripts from a different working directory.

```sh
# Interactive studio, including MP4 export. Bind remains local.
node scripts/serve.mjs --port 4173 --output-dir /absolute/task/outputs/renders

# Deterministic MP4 from a take; optionally override output dimensions and FPS.
node scripts/render.mjs --config /absolute/take.json --output /absolute/task/outputs/take.mp4

# A portable HTML editor with the take embedded, requiring no server to edit/play.
node scripts/build-standalone.mjs --config /absolute/take.json --output /absolute/task/outputs/prompt-studio.html
```

The MP4 path must be new. The renderer uses Playwright and FFmpeg; the standalone editor itself has no runtime dependency. Read the runtime section in configuration.md if a dependency is missing. Browser **Export video** works when served by `serve.mjs`. An offline HTML can save its editable JSON take but cannot encode MP4 on its own.

## Verify and hand off

- Check that the opening frame, typing, inline suggestion, acceptance/submit if used, and ending state agree with the ask. Scrub or inspect at the action boundaries. Verify the full prompt, including Unicode and line breaks.
- Check frame geometry after changing font, labels, card size or aspect ratio. Long prompts reserve height before typing to keep framing stable. Non-default large zoom or long model names can still require a layout adjustment.
- Probe the MP4 for dimensions, FPS, runtime and codec, fully decode it, and inspect encoded frames. The finished Artlist-backed MP4 should contain AAC audio; silent exports have no audio track. Check sound timing against typing and quiet holds. Distinguish sampled frame or waveform inspection from full audiovisual playback review.
- Deliver the video, JSON take and editable prototype/source as appropriate. This renderer captures the recreated UI's DOM frames; do not describe it as a real AI service session or model response.

Manual menus, text editing, Tab acceptance, local attachments and local submission are prototype interactions. Dictation is a simulated toggle; no microphone is accessed. No live backend, uploading, publication or external prompt submission is part of this skill. The demo text does not authorize those actions.

Responsive layout is the default: portrait, square and landscape canvases reflow the composer and toolbar. Set canvas and export dimensions from the video ask, not just the encoding resolution. The reference layout option is available when fixed screenshot proportions are explicitly wanted. Test the final requested ratio, including text readability and menu/button bounds.

Source files live in `assets/studio/`; instructions and asset provenance live in `references/`. Preserve unrelated takes and original source references when updating the reusable skill.
