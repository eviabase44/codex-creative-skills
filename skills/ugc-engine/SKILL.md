---
name: ugc-engine
description: Produce Base44 UGC through the correct product route: canonical PromptCapture and App Design Library for Apps/Websites, Superagent Capture for Agent stories. General default: one story and three hooks. Acquisition profile: six stories, two hooks each, twelve edited ads. Use for UGC Engine or its production stages.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# UGC Engine

The user saved this production flow on 1 November 2026 after the Test16 refinements. This is the current workflow, superseding the former ten-hook/ten-render plan and its intermediate approval gate. Preserve historical tests as evidence, not active instructions.

## Profile and product routing first

Read [product routing and preflight](references/product-routing.md) before scripting a product shot. Regular Apps/Websites require canonical [PromptCapture](../promptcapture/SKILL.md) plus [App Design Library](../app-design-library/SKILL.md). Agent/Superagent stories require canonical [Superagent Capture](../superagent-capture/SKILL.md), its observed source modules and exact103-frame ending once. Never use the builder UI or invented Agent screens for Superagent. The generic builder-specific rules below are conditional on this route.

The default complete-ad opening remains `creator-first-v1`: UGC presenter at final frame zero, then product under the same native narration. An explicitly selected Acquisition brief may instead set `opening_mode: visual_hook_first` and `ad_opening_policy: physical-visual-first-v1`: a short, motivated same-story physical action opens the ad, followed by its presenter before any product footage. This is the current 12-ad test treatment, not a universally accepted future default. Record positive per-variant `creator_start_frame < product_start_frame` for that mode, exact source/hash/range evidence for the physical action, and decoded final proof. Native voice may begin over the physical action and continue visibly with the same speaker; complete Base44 within each hook’s first five seconds. Preserve natural speech and readable product pacing; never accelerate speech/UI to force a prior duration or substitute a product-only opener. Without the explicit mode selection, preserve creator-first.

The first product shot of every new Superagent story is the approved 144-frame `opening`, once and uninterrupted at 24 fps: story-person greeting, current task prompt, exact Base 1 control, circle tap, match-cut zoom into the real preparation frames, then the reading hold. Follow it with only the relevant canonical modules. New `setup` is `opening` → `agent-card` → `connections`; `create` and `proactive` also begin with `opening`. Read the latest [Superagent opening contract](../superagent-capture/references/opening-flow.md). The opening starts at the actual first-product frame, never at final-ad frame zero. A standalone product insert/prototype may start at its own frame zero and defer the once-per-story opening to its parent. Legacy `activation` is not the current greeting opener; use `legacy-setup` only for an explicit legacy request, preserving old evidence as historical. Verify creator-first picture and decoded evidence, continuous same-speaker narration across the cut, all 144 opening frames exactly once, the selected follow-on modules and the exact final-media hash in every final A/B EDL. Source-library membership or a separately rendered opening does not establish final coverage. Record planned and actual picture windows separately; repair missing coverage locally without adding an approval pause. Apply [requested-flow coverage](references/requested-flow-coverage.md).

For Acquisition, select the [weekly profile](references/acquisition-profile.md): six stories, two each Apps/Websites/Agent, two hooks each,12 finished1080×1920 ads. Its counts, cinematic reference treatment and measured edit timing override generic three-hook/720p/fixed6s defaults. Keep the existing schedule unchanged. Outside Acquisition the general three-hook default below remains intact.

For every Acquisition batch, apply the [current-skill, reference-diversity and actual-footage gates](references/acquisition-reference-gates.md). Re-read relevant skills for the new batch, inspect the approved café benchmark and supplied film frames, map those observations to distinct story direction, and verify them in the actual returned source and final cuts. A skill list or prompt is not evidence that the footage followed it. Average Joe is retired as a production branch. Do not create new Average Joe scripts, source jobs, alternate branches or finals. Retain historical evidence; rejected prior footage is eligible only as inspected, same-story physical B-roll with source hashes/ranges and continuity compatibility. Do not recycle its dialogue, hooks, speaking lip movements or complete ad edits into a new Convo2 run. Independently compatible canonical product captures, licensed sound and endings may be reused with fresh story/claim/frame checks.

## Saved reference treatment: Observational creator film

For the user's Vuhlandes framing reference, “Room to wander style”, or a request to reuse that established world, read [Observational creator film](references/observational-creator-film.md). It preserves held compositions, directional light, tactile action and patient pacing, with explicit 9:16 adaptation. When selected, use its timing and framing instead of conflicting generic quick-cut/selfie or three-opening defaults below. Keep the requested story, cast, duration and any script-approval boundary; never inherit the prior performer automatically.

## Production unit

Default: **one story, three openings, one 30-second source generation, three finished ads**. Put the complete main story in approximately 0–24s and two self-contained alternate openings in approximately 24–27s and 27–30s. Measure the actual returned speech and cuts; planned boundaries are not proof of execution. Final ads end naturally and may be shorter than 30s. Never pad or speed up speech to reach a fixed export length.

- Main: primary opening → shared prompt/product/story body → payoff/CTA over logo.
- Alternates: their own opening → **directly to PromptCapture/shared body** → same ending. Never reinsert the original complaint, invitation or first hook.
- No separate ten-MP3 production stage in this native UGC route. Dialogue is generated through the UGC preset with directed cadence. ElevenLabs v4 remains the requested backend; report whether its actual version is exposed.
- Complete all three local cuts without another creative approval stop when the user requested the full production unit. User feedback still controls acceptance of delivered results. A request for hands-off work means make ordinary creative/edit decisions autonomously within the stated provider budget and retry limit.
- Saving the flow is not blanket approval of unseen outputs, new spending, public publication or unrelated app changes. Carry existing explicit authorization forward without asking again.

Read [production standard](references/ugc-production-standard.md) and [finishing standard](references/finishing-standard.md) at intake. Read [tool handoffs](references/tool-handoffs.md) for provider/capture work and [run contract](references/run-contract.md) for execution records and timing. [Skill chain](references/skill-chain.md) identifies required specialist guidance. Use the current session catalog for plugin paths.

## 1. Brief and actual app journey

Choose one everyday want/problem, one useful app action, and a visible payoff. Make the setting explain the activity. For autonomous briefs, choose the concept, cast, app name, props and music without asking the user to art-direct each stage.

For regular Apps/Websites, apply App Design Library using an inspected full-resolution source composition and retain source/crop/result evidence. Consult Story Prototype Library before recreating a matching design. Its raster prototypes and rendered walkthroughs are design references, not evidence of functioning Base44 apps. Reuse a real working app or build the smallest authorized Base44 demo needed for this story. Verify **before state → action → result** through the actual app before promising that behavior in the script. Use fictional demo data. Keep build/model/capture provenance and the exact app URL.

For Superagent, follow the canonical module/brief/frame-map proof route in [product routing](references/product-routing.md). It is a marketing-UI recreation, not a live agent execution. A separate app result still needs a real same-story App Design Library prototype.

## 2. Connected story and profile-specific openings

**Convo2 is the sole spoken-script style for every new UGC Engine production.** Read the current [Convo2](../convo2/SKILL.md) and its required references before drafting: concrete observations, connected thoughts and natural varied sentence lengths, with no forced friend banter, slogan stacks or fabricated personal history. Read the current Marketing Writer/Brand Voice/canon and spoken-video genre guidance for product accuracy and editorial review, following retired-skill redirects. Captain Hook supplies the profile’s exact hook count and reviews truth, contrast and execution; it must not overwrite Convo2 voice. Where the explicit brief requires natural connected speech, a narrow longer-than-seven-word hook exception may be recorded; actual early Base44 timing still must pass.

Synthetic presenters must never claim “I built”, “my app”, “I made this app”, “I told it” or invented personal use history. Use “you can build…” and truthful invitations. Present-tense reactions to the scene are fine. Verify any provider-enhanced dialogue and the actual returned words.

Plan spoken Base44 by 5s, near that beat, in the main opening; put Base44 in both alternate openings too. Keep the main full-screen prompt/product cut at **6.000s**. Alternates enter the prompt immediately after their own measured opening, so their prompt timestamp is earlier. Device reveal now comes **after the prompt/build cutaway**, then a short native device tap leads to the real full-screen app response. This is the saved later-reveal structure, replacing the old 2–3s phone requirement.

Reserve one simple human interruption/recovery that grows out of the activity. Let the final CTA answer the situation naturally; begin it on camera and let the same sentence continue over the logo. The PANTRY bowl gag and dinner wording are examples, not mandatory props/dialogue for new stories.

## 3. One direction plan and three asset roles

Read Seedance 2.5 Maxxing, Camera Language, Eye Candy and AI Acting Director; use Performance & Lip-Sync Director/Continuity Supervisor for their relevant checks. Share one shot map and continuity plan rather than repeating contradictory direction. Apply Image Bible and its location sub-skill **as descriptions only**: inspect suitable retained source images internally, record them, and translate observations into text.

Always multi-shot common UGC: immediate task-led hook, casual direct camera address, plausible propped/handheld phone placement, motivated close-ups and quick jump cuts. Keep the creator natural, not a presenter executing a gesture for every phrase. Window/practical light, cozy tidy modern lived-in surroundings, action-related imperfections, simple modern clothing, hand-sized iPhone17/MacBook, physically plausible screens.

Keep these asset roles separate:

1. **Seedance:** generates the person, location, performance, native speech and device action. Attach only a static screenshot from this story's real app. No avatar/portrait, location photo, Bible image, previous performer frame or separate still-image generation.
2. **Product prompt capture — Apps/Websites:** render a fresh first-time prompt beginning “Build a…” for this app, aligned to the build-explanation VO. Read `~/.codex/skills/promptcapture/SKILL.md` and use the canonical modular studio approved on 2026-12-10, replacing the retired composer. Save the brief and editable source, use approved Artlist typing sound. Bind build/reveal shots to the same App Design Library app already generated for the story. This is the user-chosen recreated UI demonstration, not a real service submission or historical build replay. It supersedes the former genuine-editor-only prompting requirement. Keep that provenance in the handoff; never invent progress or claim a live build occurred on screen.
   **Superagent route instead:** use the canonical Superagent Capture studio in an isolated project. Inspect every retained source label/image and use only story-relevant observed modules; no builder prompt UI or invented dashboard. Save the exact brief, complete frame map and source/result comparisons. Append its original103-frame ending once per complete ad, owned either by studio or parent edit, never both.
3. **Actual app recording — Apps/Websites or separate app result:** genuine interactive full-screen video from the same working app, demonstrating exactly the action narrated. Static references are insufficient. Native touch → corresponding recorded response; no tracked phone overlays or hand masks. Remove Codex/automation cursor overlays; mobile footage has no pointer.

## 4. Preflight and one source reel

Before any new source submission or targeted retry, apply the mandatory [narrative and editorial gate](references/narrative-gate.md). Bind each exact variant script to its concrete problem → demonstrated action → visible payoff, dated hook research, actual prototype claims, purposeful shot map, current skills and full-frame canonical ending evidence. A separate root reviewer must approve the frozen script/packet hashes with no unresolved findings; technical validation cannot grant editorial approval. Rerun `scripts/validate_narrative.py` immediately before the provider call. Missing/stale evidence or approval holds generation, while independent preparation continues. This is an internal review under existing authorization, not another user-permission stop. Preserve accepted variants.

Discover BaseStudio MCP tools and the live model catalog. Use the current approved provider route and live capabilities. General default: **UGC factory / Selfie / Seedance2.5**,30s,720p,9:16,audio on,English,Auto emotion,seed1729 when exposed. Acquisition requests1080×1920 delivery. Acquisition uses **Happy Wan, 45 seconds only** until the user explicitly changes this standing instruction. Verify the live route and capability before submission; unavailability is not permission to substitute Seedance or another model/duration. This Acquisition lock does not change the general non-Acquisition model default or create new spending authority. Generate no music; layer it during finishing. Use a headless call only if the actual UGC factory route supports it. If MCP says `in_studio`, use its returned Studio interface and describe execution accurately. Do not silently switch to Generate video for speed.

Keep scene/action/cadence direction separate from the exact spoken-dialogue field. Prepare concrete inputs, screenshot provenance and current quote before submission. Record the authorized cap, maximum submissions and retry conditions. Confirm no inherited character/location inputs. The raw source remains immutable; record submission immediately to prevent duplicates.

While rendering, prepare the routed canonical product capture (PromptCapture or Superagent Capture), selected Artlist sound, captions/edit configuration and the route-specific ending. Prefer independent read/preparation work in parallel. Do not create extra chats unless requested. For an explicitly requested multi-chat batch, use separate workspaces and tabs and never mutate another run's source files or provider job.

## 5. Finish every requested variant

Inspect actual returned words and motion. Use Video Finishing & Handoff. Replace reserved product coverage with the routed canonical capture and verified same-story proof, preserving native dialogue and purposeful joins. General builder default retains main6s; Acquisition uses actual hook/dialogue beats. Superagent uses its observed module timeline, not builder timing or12fps cadence. A failed physical interaction cannot be declared fixed by a caption or hidden behind unrelated UI. Make bounded local fixes; use a paid retry only under explicit applicable authorization.

Search the connected **Artlist catalog** for story-fitting melodic/instrumental music and relevant visible-action SFX. Current music artist restriction: **Steven Beddall only**; SFX may use other creators. Verify artist identity, download selected production versions, retain provenance, mix under intelligible dialogue and preserve native speech speed. Do not select by BPM alone or add unmotivated stings. Reuse the shared body's mix across variants.

Apply the [finishing standard](references/finishing-standard.md): actual-speech **Geist** captions centered by visible glyph bounds inside a dark box, equal20px inner padding at720p,12px line gap,>=40px frame clearance, scaled to resolution. Use `scripts/caption_box.py`. Keep faces, controls and logo clear. Final CTA begins on camera; cut picture to the original Base44 animation while the unbroken sentence continues, including “Base44” over the logo. End after words and animation resolve; no separate post-speech end tag. For Superagent, use the exact 103-frame silent source ending once and last. Keep the ad’s own approved audio bed continuously through it; the natural CTA and its actual captions may continue over the end card. Exclude source ending voice/music/SFX and removed-line captions. Fade only at the final output tail, as specified in [product routing](references/product-routing.md).

## 6. Verify, deliver and measure

Check all U01–U19 gates on actual media, product causality, hook replacement, caption geometry/timing, music sources, CTA/logo overlap, codecs, full decode and exact joins. Separate technical, sampled visual, ASR and full audiovisual review; do not certify listening or lip sync from transcripts/contact sheets. Preserve review limits without calling unverified gates a pass.

Deliver the selected profile’s exact count of named MP4s (general:three; Acquisition:twelve), a playable review page, ZIP, SRTs and a compact manifest with source hashes, app/provenance, scripts, attachments, submissions/costs, edit ranges and QA findings. A missing app recording remains a missing product step even if the example Test16 lacked it. Do not inherit that gap into a new “complete” run.

For timed work, start `timing.json` at chat/run launch, record stage starts/ends and provider queue/render time, and finish after exports/package/QA. Use [timing rules](references/run-contract.md#timing-and-multi-story-batches). Report mean elapsed time per completed story, time to first finished main, batch wall time and three-output throughput separately. Never divide overlapping elapsed times and call that actual per-story latency. Failed/blocked runs remain visible in the sample.

Local production continues under existing applicable authorization. Review the complete playable set before new UGC HUB asset/code/entity upload or deployment; publish only the exact approved allowlist/hashes. Preserve previously accepted outputs during targeted repairs.

Publication is additive unless the user explicitly requests replacement or removal. Append each newly approved variant as another visible, playable option beside all previously visible approved variants in the same story/case. Preserve the previous default/home selection and every existing version’s exact assets, timeline, use-case record and ad/scoring ID. Do not use a newest-only list or hide earlier approved options only in history. Do not restore explicitly rejected or removed tests, or Average Joe complete ads. New batches still require user review and approval of the exact publication allowlist/hashes before UGC HUB upload/code/data/deployment.

## Saved flow and reusable sources

- [Historical general-flow illustration](assets/ugc-engine-flow.png); [flow state](references/flow.json). Current profile/product branches are in [profiles.json](references/profiles.json); the historical image does not override them.
- [Local source index](references/local-assets.md) identifies the real logo, font, proven caption helper and prior finishing implementation. Reuse mechanics, not PANTRY-specific timing or captions.
- `scripts/resolve_chain.py` checks skill paths only; it does not authenticate providers or establish render availability.

For partial requests, complete only the requested stage. Do not rerun prior generation/packaging scripts over accepted revisions.


## Complete existing-footage recovery

When salvaging prior videos into Remix B-roll, apply [complete existing-footage recovery](references/remix-recovery.md). Inspect original and retry takes, distinguish useful footage from current timeline compatibility, preserve provenance and existing options, and finish through verified exports and authorized publication. An inventory-only handoff is incomplete. This does not authorize new paid generation or bypass the separate review gate for a new creative batch.
