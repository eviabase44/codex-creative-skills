# Story-bound video production

Before generating the desktop build shot for any story, read and execute `~/.codex/skills/app-design-library/SKILL.md`. Retrieve a verified matching clickthrough or create the story-specific desktop prototype using that skill. Inspect one selected source, adapt content/palette/imagery to the story, and exercise its real task flow. Do not substitute a generic app illustration or another story's app.

Bind `story-app/manifest.json` to the video's `storyId` and `appName`. The prototype, captured reveal states and video preview must represent the same design. Preserve source-to-result comparison and provenance. Run `scripts/capture-story.cjs` for the included app implementation, or adapt that capture script to the new story's actual task controls and path. Do not reuse Pilates checks for an unrelated app. Run `scripts/render.cjs` only after binding and verifying the story assets.

Desktop build shot: reference Base44 preloader, then app surface, layout, imagery from the actual story prototype. Mobile build shot: left chat/build panel fills 1080×1920, then cuts to the SAME app’s full-screen portrait capture for the ending. Bind its mobileComplete asset per story. No side-by-side preview or desktop shrink. Mobile code is reflowed at readable portrait size, never a reduced landscape composition.

Remove repeated Base44 response headings, mid-panel symbols and decorative logo watermarks. Retain functional model-control marks and the requested preloader. Keep one film background, correct Base44 fonts, supplied Tahoe pointer assets, circle taps for mobile, and no standalone angled typing. An in-browser button saves a skill handoff brief; it does not execute an agent or call a generation service by itself.
