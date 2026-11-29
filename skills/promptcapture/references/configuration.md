# PromptCapture configuration

The source of truth for default values is `assets/studio/engine.js` (`defaults`). Use a partial JSON object; missing fields inherit the reference look. A file exported by **Save take** contains every setting. Model and mode names are display labels, not a catalogue of supported or available AI services.

## Common take

```json
{
  "title": "Cooking app prompt",
  "prompt": "Build a cooking app that turns the ingredients in my pantry into recipes.",
  "suggestion": "Include dietary filters and a weekly meal planner.",
  "model": "Astra 6",
  "models": ["Astra 6", "My custom model"],
  "mode": "Build",
  "logo": "openai",
  "audio": {"enabled": true, "style": "soft", "volume": 0.5, "actions": true},
  "timing": {
    "cps": 18,
    "variation": 0.3,
    "punctuationPause": 180,
    "startDelay": 700,
    "endHold": 1800,
    "suggestionDelay": 350,
    "acceptSuggestion": false,
    "submit": false,
    "seed": 44
  },
  "canvas": {"width": 1088, "height": 376, "scale": 1},
  "export": {"width": 2176, "height": 752, "fps": 30}
}
```

## Editable controls

- Text: `prompt`, `suggestion`, `placeholder`, `tabLabel`, `title`.
- Menus: `model` / `models`, `mode` / `modes`, `reasoning` / `reasoningOptions`.
- Logo: `auto` (model-sensitive), `openai`, `claude`, `spark`, `monogram`, `none`, or `custom`; a custom logo is a PNG/JPEG/WebP base64 data URL in `customLogo` (up to 2 MB in the editor). Raw SVG uploads are not supported. To add a vector logo, edit the trusted icon map in `studio.js`.
- Typeface: `Arial` (reference default), `Inter`, `Studio` (Geist), `Georgia`. Inter and Geist are bundled. Arial and Georgia use the OS-installed fonts; for cross-platform consistency use a bundled face.
- Visibility: booleans in `visibility`: `attachment`, `reasoning`, `mode`, `more`, `microphone`, `send`.
- Appearance: six hex colors (`background`, `surface`, `text`, `muted`, `border`, `accent`), `fontSize`, `buttonSize`, `radius`, `cardX`, `cardY`, `cardWidth`, `cardMinHeight`, `padding`, `shadow`.
- Canvas: width, height and scale. With `canvas.layout: "responsive"` (default), portrait and square ratios reflow the text and toolbar into a narrower composition. It is then centered and contained. `canvas.layout: "reference"` preserves the original wide geometry. Larger output dimensions do not stretch the UI. Base44 logo width is controlled by `branding.width` (default 164). The reference is 1088 × 376. Editing output width/height also updates the canvas so the composer reflows for the requested video. The renderer’s width/height overrides do the same. Larger output retains the same proportions. Aspect-ratio mismatches have background-colored padding.
- Timing: values are milliseconds except `cps` and `variation`. Same content and seed produce identical timing. `acceptDelay` follows suggestion appearance; `submitDelay` follows typing or acceptance. `endHold` is added after all actions.

The card reserves space for the longest planned prompt so the camera framing stays stable. Reference preview can grow to accommodate content. Video preview fits the entire composition into the chosen canvas. When custom menus have very long labels, check their toolbar layout before delivery.

## Typing sound

**For skill-created videos, use the approved [Artlist typing recordings](typing-sfx.md).** The user rejected the synthesized styles described below. Set `audio.enabled: false` for the picture render and mix the chosen licensed recording into the final video. The controls below remain legacy editor features and do not load Artlist audio.

Open **Motion → Typing sound** to enable/mute sound, select **Soft keys**, **Laptop** or **Mechanical**, set volume, and toggle **Tab & submit clicks**. **Preview sound** auditions the current settings. Sound also plays when typing directly into the composer.

The take's `audio` object accepts `enabled` (default `true`), `style` (`soft`, `laptop`, `mechanical`; default `soft`), `volume` (0–1; default `0.5`) and `actions` (default `true`). `actions: false` omits acceptance and submit clicks while retaining typing and backspace sounds. Setting `enabled: false` or volume to zero produces an MP4 with no audio track.

Sounds are synthesized locally, with one click per typed grapheme or deletion. Emoji remain one keystroke. Pauses are quiet after each click’s short decay; revealing ghost text, scrubbing and label changes make no sound. Pause stops audio, and resume continues from the current playhead. The typing seed also makes sound variation repeatable. Export aligns clicks to the frames where characters appear and adds 48 kHz mono AAC audio, without microphone access or external sound files.

Click **Play take** or **Preview sound** to unlock browser audio. Browsers may block audible autoplay until a user gesture; CLI and server exports render audio independently of that restriction.

## Scripted sequence

Nonempty `steps` replace the simple `prompt` typing sequence. `timing.startDelay` and `timing.endHold` still apply. Typing uses the selected speed and seed unless `duration` is specified. Text is segmented into graphemes, so emoji and combined accents are not split mid-character.

```json
{
  "title": "Model selection and correction",
  "model": "Astra 6",
  "suggestion": "",
  "timing": {"startDelay": 500, "endHold": 1800},
  "steps": [
    {"type": "type", "text": "Build a recipe ap", "duration": 1800},
    {"type": "pause", "duration": 450},
    {"type": "delete", "count": 2, "interval": 70},
    {"type": "type", "text": "app with pantry search.", "duration": 1600},
    {"type": "pause", "duration": 600},
    {"type": "model", "value": "My custom model"},
    {"type": "reasoning", "value": "High"},
    {"type": "mode", "value": "Plan"},
    {"type": "suggestion", "text": "Add a weekly meal planner."},
    {"type": "pause", "duration": 1000},
    {"type": "accept"},
    {"type": "pause", "duration": 800},
    {"type": "submit"}
  ]
}
```

Actions: `type` appends `text`; `pause` holds; `delete` removes `count` graphemes; `model`, `mode`, `reasoning` change a displayed value; `suggestion` reveals ghost text; `accept` merges the ghost text; `clear` empties the prompt; `submit` changes the send icon to a check. Scripted selection changes the label directly, without opening a dropdown. Manual menus are interactive in the prototype.

For a specific total runtime, account for the opening/ending holds, pauses, selection and submit delays, then give `type` an explicit `duration`. Rendering rounds the output to whole frames; the last frame includes the final state. A single render is limited to 180 seconds.

## Playback and browser API

Space plays/pauses when focus is outside an input. Tab accepts a suggestion from the composer. Enter submits the local demo, Shift+Enter inserts a newline. Escape closes menus or exits clean preview. Attachments are local filename chips, not uploaded data, and are not serialized into video takes. Dictation is a visibly described simulated toggle; it never accesses the microphone.

`window.PromptCapture` (with `PromptStudio` compatibility alias) exposes `configure(config)`, `fromAgent(input)`, `settle()` (wait for fonts/images), `seek(milliseconds)`, `play()`, `pause()`, `still()`, `getConfig()`, `getDuration()`, `getTimeline()`, `getSoundEvents()`, `inspect()` (including audio playback status) and the `ready` promise. `configure` does not persist API changes. `?capture=1` hides the editor and starts at time zero; `?clean=1` shows the editable clean composer; add `&autoplay=1` for automatic playback. On local demo submission the page dispatches `promptstudio:submit` with the text and selected labels.

## Runtime

The editor runs as plain HTML/CSS/JS, including as a standalone file. The MP4 renderer needs Node.js, Playwright with Chromium or Google Chrome, and FFmpeg with libx264. It discovers the bundled Codex Playwright package on this host; otherwise run `npm install` and `npx playwright install chromium` in the skill folder. Optional `PLAYWRIGHT_MODULE`, `CHROMIUM_PATH`, and `FFMPEG_PATH` override discovery. The renderer uses a fresh headless browser with no user profile.

The server binds only to localhost and rejects foreign origins. It accepts one render at a time. Rendering captures deterministic frames of the actual DOM, then encodes them. This is an animated UI reconstruction, not a recording of a model service executing the prompt. Output includes a JSON sidecar recording settings and export metadata. Existing output paths are never overwritten by the renderer. When the input configuration shares the output basename (for example `take.json` → `take.mp4`), metadata goes to `take.render.json` so the editable input is preserved.

The offline editor saves JSON; MP4 export needs the included localhost server or the CLI renderer. If a browser or encoder is blocked, report that limit and preserve the editable take/source.
