> UGC Engine exception (29 October 2026): read `ugc-engine/references/ugc-production-standard.md`. U01–U19 supersede conflicting historical defaults here, especially facial marks, dark screens, face-free openings, off-lens gaze and no-music outputs. The 30 October update uses Image Bible and Location Bible descriptively, with only actual story-app visuals attached to generation; no Bible/portrait/generated-presenter inputs.

# The skill chain

Where each dependency lives, what this skill takes from it, and who wins when they disagree.

## Precedence

1. the project owner’s explicit decisions in the conversation, then her standing decisions (`base44-rules-for-video.md` here; base44-motion-v1 `references/decisions.md`).
2. Base44 brand voice guide for anything spoken or written in a Base44 piece.
3. base44-motion-v1 for brand films (type, color, end card, lockup timing, what never appears in the VO).
4. The house format and `seedance-lessons.md` for how the prompt is written.
5. camera-language and eye-candy for vocabulary, continuity and dynamics.
6. ai-acting-director and ai-video-talking-shots for performance.
7. image-bible for the photographic default when nothing else sets the look.
8. For motion graphics: the reference's or the source film's own measured motion (copycat, image-copycat, the motion study) beats any generic dynamism rule; the study's Audit 02 corrections beat the inherited claims they correct.

## The skills

| Skill | Where | Take from it | Output it must produce |
|---|---|---|---|
| camera-language | `camera-language/` (Skill tool: `camera-language`) | Continuity Bible, shot sizes, one lens family, light side, axis, identity vs state, Seedance section of `references/engines.md`, kill list | Continuity Bible block; shot list `# Size Angle Move Lens Dur Beat Cut` |
| eye-candy | `eye-candy/` (Skill tool: `eye-candy`) | visual thesis, restraint budget, Cut Map with Eyecandy names, joins with tier, GIF refs via `scripts/lookup.py "<technique>"`, `references/engines.md` Seedance multi-shot note | Thesis sentence + budget; Cut Map table; JOIN blocks; 2 to 3 GIF refs per signature and join type |
| ai-acting-director | `ai-acting-director/SKILL.md` (not loadable by the Skill tool; read the file) | trigger → interpretation → attempt → visible consequence; one eyeline target; beat table; review criteria for a take | Beat table `Beat | Stimulus | Observable response | Line | State at cut`; "what to check in the render" |
| ai-video-talking-shots | Skill tool: `anthropic-skills:ai-video-talking-shots`; its `references/engines.md` has the Seedance-class section | state card independent of dialogue, re-punctuation, delivery one notch under, gaze off lens, three involuntary behaviors, listener direction, kill list; for Seedance convert behavior to timed beats | DELIVERY register per speaker; timed beats inside the shot text; kill-list items folded into DO NOT |
| image-bible | `image-bible/SKILL.md` + `references/style-guide.md` (read the files); 197 refs in `assets/references/` | directions A to F, light, palette, framing, texture, people; video adaptation table; casting balance | THE LOOK paragraph vocabulary; direction named in the build sheet |
| Base44 brand voice | the current authorized brand guide (canonical), `banned-words.md`, `RULES.md` | vocabulary swaps, punctuation, humor patterns, register per channel, retired taglines | spoken lines and any composite copy pass the guide |
| base44-motion-v1 | `base44-motion-v1/` (Skill tool: `base44-motion-v1`); `references/decisions.md`, `references/guidelines/00-overview.md`, `09-imagery-and-footage.md`, `12-dont-list.md` | house Continuity Bible (people are ordinary builders in daylight rooms, one soft key, no brand orange on cast, only a presenter speaks to camera), genre templates, end card and lockup rules, the don't list | brand-film plates obey chapter 09; everything brand-rendered is a composite |
| base44-video-scripts | Skill tool: `base44-marketing:base44-video-scripts` | VO genre rules (brand, product, presenter, how-to), hook options | VO drafts for narrated films; then `base44-marketing:base44-content-editor` pass |
| Character bible | `[user-supplied source]` + 7 jpgs | casting, wardrobe, room, light per hero; "has it handled" attitude | THE PEOPLE text; `reference_1` image for Seedance Reference runs |
| Series bible | User-supplied, if applicable | Locked character, wardrobe and visual continuity | Apply only to its series |
| 2d-animation | Skill tool: `2d-animation` | only when the piece is drawn or cel animated | animation bible instead of the live-action LOOK |
| copycat (Codex) | `copycat/SKILL.md` + `references/frame-replacement.md`, `motion-reconstruction.md`, `after-effects.md`; `scripts/analyze_reference.py` | every motion-graphics element and every "copy this animation" request: export all frames, edit source frames, reassemble on the original timeline, keep texture and grunge | shot map, frame map, rebuilt frames, MP4/GIF, optional AE project; see `motion-graphics-branch.md` |
| copycat2 (Codex) | `copycat2/` | when the project owner says Copycat2 or asks for fidelity verification: proof samples + `scripts/review_gate.py` | `job.json` review contract, proofs, gated delivery |
| image-copycat (Codex) | `image-copycat/` (`references/video-index.json`, `source-register.md`, `motion.md`, `scripts/reference_post.py`) | Base44 posts and companions adapted from the nine films; the motion branch for moving segments | source frame + edited asset + before/after + `result.json` |
| Base44 motion study (Codex) | `[user-supplied source]` (`audit/effective-guidance.md`, `audit/data/shot-recipes.json`, `brief-contract.json`, `effective-rule-overrides.json`, per-film measurements) | measured onsets, holds, curves, recipes and corrections for anything in the Base44 paper world | the composite plan's cadence, curves and locked elements |

When a dependency is missing on the machine, say so in the build sheet and apply its rules from this file; do not skip the layer silently.

## Provider checks

Verify current access, supported durations, aspect ratio, resolution, input types, synchronized audio and cost in the selected tool. Do not assume that a preset name or past run identifies an available model. Use only approved reference material and stop if a provider rejects it. Obtain approval for any paid generation before submitting.

## Transcription and measurement

- `python3 -m venv wv && . wv/bin/activate && pip install mlx-whisper` in the scratchpad (about a minute). Transcribe every take; word timestamps tell you which line dropped and where the cuts landed.
- Cut detection: `ffmpeg -v info -i take.mp4 -vf "select=gt(scene,0.12),showinfo" -f null -` (`-v error` hides showinfo).
- ffprobe duration and size before planning halves; the tools do not all output what their names say.
- macOS has no `timeout` command.
