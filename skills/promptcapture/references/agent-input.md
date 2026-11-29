# Claude / Codex handoff

PromptCapture can be invoked by either agent. The active agent turns the user's brief into the actual prompt in the current chat. It then passes that text to this deterministic renderer. There is no hidden API call, no credential requirement for writing text, and no claim that choosing a model label invokes that model.

## Preferred contract

```json
{
  "source": "codex",
  "brief": "A simple cooking app using ingredients already in the pantry",
  "title": "Pantry — ingredient to recipe",
  "prompt": "Build PANTRY, a cooking app that suggests recipes from ingredients I already have. Include ingredient search, dietary filters, saved recipes, and a weekly meal planner.",
  "suggestion": "",
  "model": "Claude Sonnet",
  "mode": "Build",
  "logo": "auto",
  "audio": {"enabled": true, "style": "soft", "volume": 0.5, "actions": true},
  "video": {
    "aspectRatio": "9:16",
    "durationSeconds": 8,
    "fps": 30
  }
}
```

`source` is who authored the prompt; `model` is the label displayed in the video. These are independent. Do not claim Claude authored content when Codex wrote it. `brief` stores the original ask as provenance. `prompt` is the exact text shown on screen. Default `suggestion` is empty for an agent handoff, so the reference sample's gray text cannot leak into a new take.

The optional top-level `audio` object controls typing sound. Use `enabled: false` for silent videos, `style: "soft"`, `"laptop"` or `"mechanical"`, `volume` from 0–1, and `actions` for Tab/submit accents. These settings pass through the agent adapter and are saved in the canonical take.

`video` accepts `aspectRatio` (`9:16`, `16:9`, `1:1`, `4:5`, `4:3`, `reference`) or explicit `width` and `height`, plus `fps` and optional `durationSeconds`. Explicit dimensions override a preset. For fixed runtime, the helper reserves opening/ending holds and optional suggestion/submit delays, and puts the remaining time into the typing action. If the holds exceed the duration, it reports an error. For hand-authored `steps`, set each duration directly and omit `video.durationSeconds`.

The normal renderer supports arbitrary aspect ratios with output dimensions from 240 to 3840 pixels and even H.264 dimensions. It normalizes odd values to the nearest even pixel. Responsive layouts use narrower text columns and two toolbar rows for portrait canvases; square and wide frames are reflowed to fit. Use a reference layout explicitly only when preserving the original wide proportions is part of the ask.

## One command from agent input to deliverables

```sh
node scripts/capture.mjs \
  --input /absolute/agent-handoff.json \
  --output /absolute/task/outputs/pantry.mp4 \
  --html /absolute/task/outputs/pantry.html
```

This writes the MP4, an editable `.take.json`, a render metadata `.json`, and optional self-contained HTML. Paths must be new. Keep the input handoff alongside the outputs when provenance matters. For preview-only work use `prepare-take.mjs`, then `build-standalone.mjs`. In the interactive editor, open **Claude / Codex input**, paste the handoff and click **Apply agent input**.

## Other accepted inputs

- Plain text or a `prompt` string is preserved as text.
- `ask` or `brief` alone is passed through as a prompt. For actual prompt rewriting, the invoking agent should author `prompt` first.
- An `app` object can compose deterministic text from `name`, `goal`, `description`, `audience`, `features`, `style`, and `constraints`. This is a template conversion, not an AI model call.
- Claude Messages response text (`content` blocks with `type: "text"`), Codex/OpenAI `output_text`, and Responses `output[].content[].text` are accepted. Text may be a JSON handoff wrapped in a JSON code fence. Prefer the explicit contract so chat commentary is not accidentally typed into the video.
- In-browser integration: `window.PromptCapture.fromAgent(handoff)` creates and loads a take; await `PromptCapture.settle()` before taking a frame. The normal `configure()` API accepts a canonical take directly.

All display model names and lists remain editable. `Claude Opus`, `Claude Sonnet`, and `Claude Haiku` are family labels without a claimed current version. The automatic icon uses Claude's mark for labels beginning with Claude, and the OpenAI knot otherwise. A custom logo always remains available.
