# Portable Superagent studio

Start with [MEDIA.md](MEDIA.md). This package contains the current renderer, timing maps and controls. Historical verification and availability in the source workflow depend on supplying matching assets. Do not treat a successful install as a verified rendering environment.

# Superagent Capture

A reusable local studio for Base44 Superagent video inserts, built from the product shots in [Move faster with a Base44 Superagent](https://www.youtube.com/watch?v=nzx7rbeZqMQ). Pick captured modules, change supported copy, arrange the flow, compare against the source, and render an MP4.

## Open

On this Mac, double-click `Start Superagent Studio.command`, then open http://127.0.0.1:4187. The launcher prints the address. Keep its terminal running. Use a separate project copy for each campaign.

Requirements: Python with Pillow and NumPy, FFmpeg on PATH, and macOS Arial. The current Mac's `python3` has the needed packages. Other machines can use `python3 -m venv .venv` and `.venv/bin/pip install -r requirements.txt`, then set `SUPERAGENT_PYTHON` to that interpreter. For non-macOS machines, set `SUPERAGENT_FONT` and `SUPERAGENT_BOLD_FONT` to appropriate licensed font files. The substituted font affects text fidelity.

The first launch decodes 530 selected source frames into a regenerable cache (~110 MB). The compact package retains the 4.3 MB source video, frame mapping and edit tracks. No network, API key, AI generation service, live integration or real message sending is used by the studio. It binds to localhost only.

## Use

1. Choose a preset or add modules. Preview each module and use the scrubber or Play.
2. Set the story name and edit the selected module's content. Fields save to `brief.json` after all-frame fit checks. A rejected save keeps the last valid brief.
3. Compare **Source / result**. Use **Full source** to see the complete original composition. Product focus isolates the script pane and the call's agent tile where available.
4. Arrange modules with the arrow controls. Repeated modules are allowed. The Superagent UGC ending is appended exactly once and stays last.
5. Export the brief for reuse, or render the sequence. The MP4 and a JSON record with exact copy, source/output frame mapping, dimensions, checks and checksum are saved in `renders/`.

The example “Maya & Orbit” is a content test, not a universal story. Author a coherent brief for each new video. Keep names, tasks and results consistent with its script.

## Captured modules

| Module | Source interval | Duration | Reusable content |
|---|---|---:|---|
| Prepare Superagent | 17.417–20.583 | 3.167s | Three loading messages |
| Choose your agent | 20.583–21.875 | 1.292s | Agent name and status |
| Connect the workspace | 21.875–25.792 | 3.917s | Greeting, prompt and reply |
| Add context files | 27.792–29.833 | 2.042s | Upload prompt; source thumbnails retained |
| Work context montage | 29.833–32.083 | 2.250s | Source footage only; original campaign artwork |
| Join a call | 41.417–42.833 | 1.417s | Agent label; original participants retained in full source |
| Return a script | 42.833–44.583 | 1.750s | Heading, body, summary, attachment and suggested actions |
| Proactive message | 44.583–46.542 | 1.958s | Agent name, greeting and message |
| Superagent UGC ending | 57.708–62.000 | 4.292s | Locked original collage → mascots → Base44 |

All intervals use zero-based source frames with an exclusive end. The first product frame after 0:17 is frame 418; preceding frames are the presenter transition. Presenter-only sections and testimonial captions are excluded. All nine modules total 530 frames / 22.083 seconds at 24 fps.

## What is preserved

This follows Copycat's source-frame route: decoded source frames are the render base. Only supported text strips are patched, using measured per-frame positions. Source layout, mascot art, camera movement, cuts, pointer and texture remain. There is no generic redrawn Superagent interface. The ending starts at the exact collage supplied by the user and retains its picture cadence with all source ending audio removed.

The cache is 960 × 540 at 24 fps; it is not the native HD master. Edited text uses Arial as a measured substitute, not a verified original font. Adjacent source texture fills the erased glyph strips; small local texture differences are expected. The source/result view exposes these differences. Source framing already crops some text at the image edge.

Portrait (540 × 960) and square (720 × 720) fit the captured footage without stretching; they are not native mobile reconstructions. The studio is interactive; the filmed product is a marketing demonstration, not a working live agent. A native task prototype or replacement photos/documents require their own source-derived implementation. Do not reuse the original call participants or campaign imagery as a new person's work without adapting that module.

Default audio is silent. “Source audio before ending” retains source audio only in non-ending modules. The source ending asset is always visual-only: no source voice, music, SFX, caption for the removed narration, or audio tail. Legacy `audio: "ending"` briefs now render silently; even `audio: "source"` cannot restore ending audio. No synthetic typing sounds are added.

## Command-line render

```sh
python3 scripts/engine.py --brief brief.json --out renders/my-superagent-video.mp4
```

The installed `superagent-capture` skill can create fresh project copies from a supplied story brief. See `references/brief-contract.md`. System reduced-motion preference and the studio's **Reduce interface motion** control disable interface choreography. Video playback remains an explicit user action.

## Dependencies and provenance

Bundled GSAP 3.13.0, Lenis 1.3.17 and Geist licenses are in `assets/`. These are pinned versions reused from the user's canonical studio. Dazzed is an existing user-provided Base44 studio font; no new redistribution license is asserted. Keep the source/tool archive private. The three full user-supplied screenshots, exact source video, timestamps, tracked text positions and example briefs are included. No generative image/video prompts were used.

## Final-ad audio ownership

End each complete ad once with the 103-frame Superagent module at 24 fps. Use the clean portrait edit below for vertical ads. The landscape master covers frames 1385–1487. The canonical ending asset contains no source voice, music, SFX, audio tail or captions for the removed “Just imagine…” line. Always layer the ad’s own approved story audio bed continuously through the entire end card. The natural presenter CTA may continue over the ending at native speed and level; caption that actual speech without covering the composition. Do not stop the CTA or fade story music just because the ending picture starts. A short fade is allowed at the final output tail after the words. Legacy/imported settings cannot restore source ending audio. Do not append the regular Base44 outro. Verify the source asset has no audio stream, all 103 picture frames appear once and last, and the final ad carries only its own approved audio across the ending.

## Approved opening runtime

The `opening` module uses the exact approved canvas source, not Pillow typography. Supply `content.openingName` and `content.openingPrompt`. Complete UGC/prototype projects prefix it once; standalone inserts can defer to their parent. See `references/brief-contract.md`. Source-video `activation` remains optional. Opening assets contain no audio.

Install Node and Playwright with a Chrome/Chromium browser. `PLAYWRIGHT_MODULE` may point at an installed Playwright module; the renderer otherwise tries `require("playwright")` and the Codex runtime module. `SUPERAGENT_NODE` selects the executable, `SUPERAGENT_BROWSER_CHANNEL` selects an installed channel (default `chrome`). No network fetches occur during rendering. Pinned GSAP 3.13.0, Lenis 1.3.17, Geist 400/500/600 and licenses are bundled in `opening/assets/`; the host Playwright/browser runtime is not vendored. If unavailable, install the runtime or report the blocker—never fall back to the retired PromptCapture compositor.

Deterministic PNGs are cached under `cache/opening/<code-and-story-hash>/`. They are regenerable; do not archive caches. The opening library uses its own 0–143 authored clock, with actual original-video provenance in each render’s frame map. Review original screenshot and source preparation alongside the result. Portrait with opening is 1080 × 1920; old source inserts retain their original dimensions.

## Clean portrait ending

Use the current studio master `assets/superagent-ending-mobile-silent.mp4` for vertical ads. Refresh older project copies from this skill. The default `mobile_reflow` uses the approved full-screen 1080 × 1920 adaptation at 24 fps, with 103 frames and no audio stream. Keep the ad’s own audio and spoken captions going over the ending. Keep captions clear of the art.

- Exclude the blue “BRIEF # / PROJECT / CAMPAIGN” table. On zero-based frames 24–48 the clean background from frame 23 replaces only [696,1164,894,1276) in pixel coordinates. Preserve “Done”, the orange agent below it and all other collage elements.
- Keep the scattered-agent flicker at frame 49. Hard cut on frame 50 to the original seven-agent row at source-module frame 54. Keep the original glyph shuffle into Base44. Lock scale at 872/410 and map source center (480,270) to (540,960) throughout the transition. Fill the portrait edges with the source background. Never zoom the logo, redraw it, or add an extra end card.
- Use source-module frames 0–49, then 54–102, then hold 102 for four extra frames. The adjacent JSON and `superagent-ending-mobile-frames.json` describe each frame. Preserve the landscape master for desktop, square and an explicitly requested historical `legacy_fit` only.
- Studio checks the encoded portrait ending automatically. For an externally assembled ad run `python3 scripts/mobile_ending.py /path/to/final.mp4` from the studio root. Block delivery on a master mismatch, table remnants, lost neighbouring art or altered shuffle. Check the final audio separately.
