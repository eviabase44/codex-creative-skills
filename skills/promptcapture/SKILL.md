---
name: promptcapture
description: Create modular prompt-writing, typing closeup, code/build and app-reveal video shots using the user's approved PromptCapture studio. Use automatically whenever a requested video, script, storyboard, UGC edit or shot needs somebody entering a prompt, even when PromptCapture is not named. Supports desktop and mobile with story-specific App Design Library previews.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# PromptCapture

This is the canonical PromptCapture, approved on 2026-12-10. It replaces the earlier composer, renderer, model menus and synthetic-sound implementation. Use `assets/studio/`; do not recover the retired tool or recreate prompting UI from scratch.

## Superagent routing

For Base44 Superagent videos, prompting shots, demos or interactive prototypes, read `../superagent-capture/SKILL.md` first. Superagent Capture owns Superagent source capture, design and flow. Recognize “Superagent Capture” and “Superagent Capture skill” as invocations of that workflow. It includes nine captured Copycat modules, a working local studio/renderer and a source-dependent collage-to-logo ending for every Superagent UGC. Consult its library for supported content slots and source limits; do not substitute this builder studio for missing Superagent states. The approved studio below continues to handle regular Base44 app-builder shots. In mixed videos, route each product beat separately.

## Select the shot and story

Invoke this skill automatically for prompting inserts, including as a stage inside another video workflow. It does not trigger merely because the user asks you to write a text prompt. Keep the wider video's scope, timing and current explicit direction.

- Use the script's person/name, story, actual prompt, app context, relevant files and code. Supplied exact copy stays verbatim. Otherwise the current agent authors the on-screen prompt; no hidden Claude/Codex model service is called.
- Infer desktop/mobile from the brief and footage. Ask only if the device choice is absent and cannot be inferred. Desktop is 1920×1080; mobile is 1080×1920. Never deliver a miniature desktop layout as mobile.
- Choose only needed modules from [brief-contract.md](references/brief-contract.md): greeting, send, build, code, macro, files, screen. Reorder or compose them to fit the story. The included Alex/Pilates brief is a fictional portable example, not a default story for unrelated work.
- Read Camera Language and Eye Candy for video direction. Keep this approved grammar: front-on UI, locked framing, motivated hard cuts and measured typing. Image Copycat/Copycatv3 were used to establish the supplied reference cuts; reuse them without repeating a channel audit. A newly requested reference recreation follows the relevant skill's workflow.

## Start from the approved studio

For capture and rendering, install Node.js, Playwright with Chrome, FFmpeg and FFprobe. Set PLAYWRIGHT_MODULE to the Playwright package directory if it is outside Node’s module resolution path. The interactive example can also open from a local web server. Studio Grove is a fictional demo. Its editable graphics replace private photography. Source video excerpts and audio are optional external inputs.

Paths below are relative to this skill folder; use absolute paths when invoking from elsewhere.

```sh
node scripts/new-project.mjs --output /absolute/task/work/promptcapture --brief /absolute/story-brief.json
# Inspect the approved example only:
node scripts/new-project.mjs --output /absolute/task/work/promptcapture --example
```

Work in the project copy. Never change the installed template for a single campaign. `new-project.mjs` refuses an occupied destination. A new story begins without the Pilates app assets; bind its actual app before rendering a build module. The interactive editor loads the saved brief and shows desktop/mobile together, with a separate mobile focus button and **Play build + preloader**.

## Bind the same story app

For a build/app-reveal shot, read `~/.codex/skills/app-design-library/SKILL.md`. Retrieve the previously generated matching clickthrough, or build that story's app through the skill first. Do not substitute a generic app or another story's design.

Use that same working prototype for desktop `chrome`, `layout`, `complete`, and mobile `mobileComplete` captures. Bind `storyId`, `appName`, `builder: "app-design-library"`, the prototype and stage paths in `story-app/manifest.json` and the brief. The included `scripts/capture-story.cjs` is specifically the Pilates example; adapt its interactions/assertions to the new app's real task. Preserve exact reference inputs, source/result comparison, and provenance from App Design Library. Verify clickthrough, retained state, keyboard and reduced motion.

Desktop build: animated Base44 preloader → actual story app takes shape in the right pane. Mobile build: full-screen conversation/build panel → hard cut to that app's native portrait screen, full frame. The renderer rejects mismatched story/app bindings and missing mobile assets. The browser's **Prepare another story’s app brief** button saves a handoff; the invoking agent executes the skill, not the button.

## Preserve the approved visual rules

- One film background: `#FAF9F7`. UI surfaces and the story app retain their own contextual palette.
- Base44 Marketing typography: Dazzed 600 headings when separately licensed (the portable build uses Geist by default) with −0.03em tracking; Geist 400/500 prompt/UI; JetBrains Mono only for requested code.
- Use supplied original Tahoe cursor SVGs for desktop; circle taps only for mobile.
- No repeated Base44 response headings, mid-panel logos or decorative watermarks. Keep the functional black model-selector mark left of Base 1, dropdown arrow at the right, and safe frame margins.
- No unrelated artwork. Standalone angled typing is excluded; angled typing is allowed only when actually embedded/composited into UGC screen footage.
- Mobile code fills portrait space with large readable type and wrapped lines. Mobile build ends with the linked app filling the frame.
- Preloader timing is part of the tool: blinking curved terminal, official frame symbol at output frame 11, clear beat, rotating spinner on app-surface frames 14–16, layout, then imagery. Do not collapse it to a static icon or drop the short symbol change during frame-rate conversion.

The fixed reference modules render at 12 fps without motion blur. Preserve their source timings unless the current brief requests a timing change. For a different duration or full prompt typing, adapt the relevant module in the project copy and verify the entire copy; do not silently truncate text or claim a new timing is source-identical.

## Render and deliver

```sh
node /absolute/project/scripts/render.cjs --brief /absolute/project/brief.json --device mobile --out /absolute/task/outputs/mobile-silent.mp4
node /absolute/project/scripts/render.cjs --brief /absolute/project/brief.json --module build --device desktop --out /absolute/task/outputs/build-silent.mp4
```

The renderer needs Node, Playwright/Chrome and FFmpeg. Set `PLAYWRIGHT_MODULE` to the installed module path when necessary. Serve the project locally with `python3 -m http.server 4178 --bind 127.0.0.1 --directory /absolute/project`. The editor previews and saves briefs; MP4 export is performed by the script.

Supply a licensed keyboard recording for typing audio. Read [typing-sfx.md](references/typing-sfx.md), keep non-typing holds quiet, and honor silence when requested. `scripts/mix-typing.mjs` mixes explicitly provided typing windows after picture render.

Check visible text, name/context, framing, actual loader motion, code readability, desktop/mobile ending, and cut points. Probe frame count, dimensions, runtime and full decode. For new references, show aligned moving source/result review; technical checks are not visual approval. The approved baseline needs no new template-selection permission for ordinary reuse. It remains a recreated UI demonstration, not a real Base44 submission, a recorded AI generation session, or proof of real build speed.

Deliver the MP4, editable brief and useful project source. Follow the current user’s delivery and storage choices. Baseline provenance and public edition details are in [baseline.md](references/baseline.md).
