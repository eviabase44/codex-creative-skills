# Acquisition reference and footage gates

These gates apply to every new Acquisition batch and explicitly requested remake. They are internal production checks, not additional user-approval stops. Read them with [the weekly profile](acquisition-profile.md), [product routing](product-routing.md) and [the run contract](run-contract.md). Explicit current user instructions govern; earlier drafts and accepted examples are evidence, not permanent creative defaults.

## 1. Read the current skills for this batch

At batch intake, resolve and re-read the current relevant skill instructions and required references from the session catalog or installed source. A remembered summary, an earlier run's skill list or a matching file hash does not count as a fresh read. Follow retired-skill redirects to the current implementation. Within the batch, reuse that read until the instructions change; re-read affected dependencies after a skill update or new user ruling.

The relevant set includes UGC Engine/profile/routing/finishing, Convo2 as the sole spoken style, the current Marketing Writer and Brand Voice plus spoken-video accuracy guidance, Captain Hook, the requested model's prompt guidance (including Seedance 2.5 Maxxing's applicable writing techniques), Camera Language, Eye Candy, AI Acting Director, Image Bible and its location guidance, the route's App Design Library/Story Prototype Library/PromptCapture or Superagent Capture, and the finishing/performance/continuity skills used for the actual stages. Average Joe is retired as a production branch; read historical artifacts only to assess permitted physical B-roll reuse. Model-specific instructions do not override the live model's actual controls or the user's chosen model/duration.

Save `skill_reads` with skill name, resolved source/version or SHA-256, `read_at`, relevant reference files and applicable stage. Save a separate application record for each use: concrete rule or technique, story/shot or product section, where it appears in the actual submitted prompt/code/edit, and output evidence. Keep `read`, `applied` and `verified` distinct. A filename, generated rationale or successful provider submission cannot establish application or verification. Use `not_applicable` or `unverified` with a reason when appropriate. Case pages show these named skills and links beside the affected section, with the inspected reference image and actual result.

## 2. Inspect the café benchmark and supplied films

For every batch, inspect an approved reference scene for the brief and the supplied YouTube reference frames before locking direction. Resolve the approved version from acceptance evidence; a filename such as keeper/final, an old case status or a model prompt is not approval proof. Record its file/URL, exact media hash, approval reference and inspected frame/time ranges. Preserve separately any source reel used to understand the coverage. If an exact version cannot be resolved, mark that uncertainty and use the available café footage only as an inspected style reference; do not invent approval or silently substitute a new benchmark. Continue independent preparation while resolving the specific gap.

Retained local reference media may be reused without unnecessary downloads, but open and inspect the relevant frames for the new batch. For every selected YouTube reference, record the original URL, cached source/hash when available, timestamp/frame, actual observation and story-specific adaptation. Mark uninspected links unused; do not claim to have watched all supplied films from their titles or a prior agent's description. Stills support composition/color observations, sequential frames support limited change observations, and motion/audio claims need the corresponding actual clip review. Record review mode and limits.

Learn the café's useful treatment: shaped light, tactile materials, purposeful human activity, changing shot scale and motivated coverage. Translate it to each story's work and location. Do not copy its performer, café props, exact palette or timing into unrelated stories. Use the active opening mode, not an old benchmark’s edit order: creator-first remains default; an explicitly selected Acquisition visual_hook_first treatment may begin with a motivated physical action before the presenter, never a product-only opener. The benchmark is a quality reference, not a demand that every ad has its exact runtime or identical cut order.

## 3. Build a distinct six-story direction matrix

Before submission, give each story one coherent shot/cut plan. Map multiple inspected reference observations to the actual prompt, covering:

- Presenter framing, visible face/eyes/mouth, height/angle, lens-like perspective, depth layers and foreground relationship
- One motivated camera behavior per shot, including handheld drift/travel where requested; state what the camera follows and why, with clean action handles
- Key-light position/softness, shadow and highlight treatment, palette/materials and grade; preserve believable skin rather than naming a filter
- Useful task-specific B-roll actions, their entry/exit states and the spoken or product beat they support
- Acting listener, eyeline, want, physical activity and a small observable reaction/recovery; natural thought groups rather than slow ad recitation
- Planned product handoff and source-derived proof, with editor-owned joins distinguished from effects the generator can produce

Compare all six plans side by side. Require meaningfully different combinations of workspaces, blocking, camera height/perspective, depth, useful task inserts and performance behavior. Renaming the person or prop in one repeated room/pose/shot list fails this check. A common campaign grade or a useful recurring technique is allowed, but record why the stories remain distinct. Each source must offer contrasting useful shot scales and real task coverage, not a long stationary talking head with decorative inserts. Do not add arbitrary movement, whip transitions or effects just to satisfy diversity. A stable moment can support an otherwise motivated handheld sequence when the current brief allows it.

Internally inspected Image Bible/location sources remain description-only generation guidance under the UGC Engine rules. Attach only an actual same-story product screenshot when needed and allowed. Reject stale pre-fidelity screenshots, generated fake UI and raster walkthroughs as evidence of working app behavior. Fresh Apps/Websites `Build a...` captures must match the current story/person, routed canonical skill, actual narration and verified prototype; old bare-label clips are not silently reused as the new build explanation.

### Routed input and processed-dialogue check

Before each submission, apply the [routed prompt fidelity gate](tool-handoffs.md#routed-prompt-fidelity-gate). Verify the chosen Studio route's actual field limit, not only the model's nominal allowance: the observed UGC scene boundary is 4,000 characters, so the current one-prompt route uses a conservative 3,500-character maximum. Prefer a documented callable separate speech field. If only one prompt is exposed, preserve all unchanged exact dialogue at its front and compact only the remaining direction while keeping the distinct story treatment. Never guess arbitrary `answers` keys. Record actual serialized field lengths/hash, expected full spoken lines, callable controls and any envelope/action collision; do not claim an unavailable gesture or speech setting was applied.

Before accepting returned footage for editing, compare the processed input and enhancement with every expected spoken line, including full body and CTA. Keep missing/altered/unverified results explicit; provider completion does not pass this check. Save returned evidence and check actual speech separately. Current UI availability is checked independently from the MCP model catalog. This gate changes neither route/model policy nor retry authorization, the paused schedule or the Hub review boundary.

## 4. Compare returned footage before final finishing

Create `source_reference_review` against the immutable downloaded source/hash before committing its shots to the final edit. Inspect the actual hook, speaking passages, B-roll actions and intended joins against the story's plan. For every planned beat record actual source ranges, observed framing/camera/light/grade/performance/action, retained or rejected coverage, and pass/fail/unverified with evidence. A source that returns the same static pose, weak/frozen performance, unrelated inserts or no intended reference treatment has not passed because its prompt named the skills.

Review real motion for camera behavior, physical causality, acting pace and continuity; inspect/listen to actual speech for cadence and words. Do not certify these from a contact sheet, ASR or successful decode alone. Keep technical, sampled visual, motion, speech/ASR and audiovisual review separate. Record disagreements and limitations plainly. Use a bounded local selection/edit repair when it genuinely solves the miss. A new paid generation still requires the run's applicable authorization/cap; preserve the failed source and reason, and never duplicate a job whose status is unknown.

Repeat the check on the actual exported A/B cuts: source/final ranges must show the selected treatment, purposeful B-roll, readable product action/result, correct same-story assets and clean joins. Preserve equal shared-body footage after each hook offset. Known critical misses cannot be labeled a pass or hidden by unrelated product footage. Keep unverified checks explicit in the playable review package. Finish all authorized local variants; the user-review gate remains on new Hub uploads/code/entities/deployment.

## 5. Gate records and invariants

Record `reference_gates` in `run.json` and the case evidence:

| Gate | Evidence required |
|---|---|
| R01 Current skills | Fresh per-batch read log and relevant resolved versions/references |
| R02 Inspected sources | Café approval/source evidence and actual selected YouTube frames/ranges, with review limits |
| R03 Applied direction | Six-story diversity matrix and reference → prompt/shot/product mappings |
| R03a Routed prompt fidelity | Actual field limit/lengths and callable controls; complete expected dialogue versus processed input/enhancement; recorded collisions and unresolved coverage |
| R04 Actual source | Download/hash plus planned-versus-observed footage findings before final shot selection |
| R05 Actual final | Exact export hashes/ranges and final visual/motion/audio findings; unchanged A/B body proof |

Every gate has `status`, evidence paths/ranges, reviewer, review mode and unresolved issues. `planned` or `read` does not mean `applied`; `applied` does not mean verified. These supplement, not replace, product and media checks.

Preserve the selected opening mode (creator-first by default, or explicit Acquisition physical → presenter → product with positive measured creator/product starts), native unaccelerated speech, no generated music, canonical same-story product routing, the complete 144-frame Superagent opening once as the first product shot, and the exact 103-frame silent-source Superagent ending once and last with the ad's own continuous approved audio. Reference footage and stylistic experiments cannot overwrite these requirements.

## 6. Standing writing, model and reuse policy

**Convo2 is the sole spoken-script style for every new UGC Engine production.** Read the current [Convo2](../../convo2/SKILL.md) and its required references before drafting: concrete observations, connected thoughts and natural varied sentence lengths, with no forced friend banter, slogan stacks or fabricated personal history. Read the current Marketing Writer/Brand Voice/canon and spoken-video genre guidance for product accuracy and editorial review, following retired-skill redirects. Captain Hook supplies the profile’s exact hook count and reviews truth, contrast and execution; it must not overwrite Convo2 voice. Where the explicit brief requires natural connected speech, a narrow longer-than-seven-word hook exception may be recorded; actual early Base44 timing still must pass.

Average Joe is retired as a production branch. Do not create new Average Joe scripts, source jobs, alternate branches or finals. Retain historical evidence; rejected prior footage is eligible only as inspected, same-story physical B-roll with source hashes/ranges and continuity compatibility. Do not recycle its dialogue, hooks, speaking lip movements or complete ad edits into a new Convo2 run. Independently compatible canonical product captures, licensed sound and endings may be reused with fresh story/claim/frame checks.

Acquisition uses **Happy Wan, 45 seconds only** until the user explicitly changes this standing instruction. Verify the live route and capability before submission; unavailability is not permission to substitute Seedance or another model/duration. This Acquisition lock does not change the general non-Acquisition model default or create new spending authority. Keep the two-Apps/two-Websites/two-Agent cadence, two hooks each, and the existing schedule.

## Mandatory exact-script narrative gate — 2026-12-12

Apply [narrative-gate.md](narrative-gate.md) before new generation or a targeted source retry. Save per-variant script/packet hashes, concrete problem/action/payoff, dated CreativeResearch hook evidence (live-ad share is not performance), real prototype claim/beat evidence, line-to-shot purpose, current skill hashes, contextual lexical review and the full-frame canonical ending plan. A separate root editorial review must resolve all findings and approve those exact hashes. Invoke `scripts/validate_narrative.py` immediately before submission; missing/stale inputs fail closed. Mechanical pass is not editorial quality, user approval, provider authorization or final-media proof. Preserve approved variants and continue independent preparation without asking for redundant permission.
