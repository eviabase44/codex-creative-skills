# UGC execution record

General default:one story,three openings,one30s source reel,three locally finished ads. Acquisition override:six stories,two each Apps/Websites/Agent,two hooks each,12locally finished1080×1920 ads. Read [profiles](profiles.json) and [product routing](product-routing.md). User-specified scope/caps override defaults. Save one `run.json` per isolated run and update it as actions occur.

## Required information

- `brief`: profile,pillar,product,concept,audience,app/agent,language,source duration,hook count,final count/output dimensions and user scope.
- `authorization`: direct user instruction/reference,provider cap,currency/credits,max submissions,retry criteria,app-build/upload/capture scope. Distinguish unspent allocation from consumed submissions.
- `writing`: Convo2 sole spoken-style source and references, current Writer/genre/canon paths, script/hash, claim review, exact hooks/shared body and any explicit word-count exception. No invented personal authorship or Average Joe branch.
- `skills_applied`: actual paths and resulting guidance,not an unsubstantiated applied boolean.
- Acquisition `skill_reads`: fresh per-batch resolved skill name/path/version or hash, read time, relevant reference files and stage; follow current retired-skill redirects. Keep read, applied and verified separate, with concrete prompt/code/edit and actual-output evidence.
- Acquisition `reference_plan`: approved café version/hash/approval reference, inspected supplied YouTube frames/timestamps and observations, six-story diversity matrix, and reference-to-shot/camera/grade/B-roll/acting mappings.
- Acquisition `source_reference_review` and `reference_gates`: R01–R05 from [reference and footage gates](acquisition-reference-gates.md), each with actual source/final hashes/ranges, status, review mode, reviewer, limits and repairs. A described intention is not output proof.
- `opening_mode`: creator-first by default; explicit Acquisition `visual_hook_first` records the physical → presenter → product treatment and exact physical-action evidence. Keep the current test distinct from accepted future defaults. Average Joe production is retired; historical media reuse is physical B-roll only, never its dialogue/hooks/speaking lip movements.
- `references`: internally inspected Bible/location descriptions separately from attached app screenshot(s),with source/hash/slot. No performer/location photo attachments.
- `product_capture`: routed skill/studio and isolated project. Apps/Websites: App Design Library full source/crop, working before/action/result and real recording plus canonical PromptCapture brief. Superagent: exact canonical brief, modules/retained-asset review, complete source/output frame map, source/result motion review and explicit non-live recreation provenance. Include separate actual app proof for any follow-on app result.
- `generation`: live route/model/settings,quote,dialogue,direction,submission time/job or tab ID,status,raw download/hash. Record exposed/unexposed voice settings.
- `edit`: actual frame ranges,profile-specific product/intro timing,shared-body proof,caption/control clearance and final joins. General builder main6s remains default; Acquisition uses measured beats. Record ending type/owner/occurrence/source-output ranges; Superagent requires 103 original picture frames exactly once at 24 fps, a silent source ending asset, and the ad’s own approved audio bed continuously through the final end card. Record source-asset audio exclusion separately from final-mix continuity and any CTA overlap.
- `sound`: track/version/artist/source/SFX,cues,gains,actual audition/mix review status.
- `captions`: actual speech/timings,Geist,glyph-centered box geometry,safe margins.
- `production_checks`: U01–U19 plus caption/logo checks,each pass/fail/unverified with actual evidence/ranges and review limits.
- `outputs`: profile-specific variants (general:H01/H02/H03; Acquisition:A/B per six stories),stable scored-ad IDs,files,hashes,duration,frame count,QA,review page and ZIP.
- `acceptance`: delivered_for_review/changes_requested/approved with exact reviewed hashes and human feedback. Saving the engine does not fabricate approval of an unseen result.
- `timing`: launch,stage intervals,provider wait,first main ready,all exports/QA ready,blocker/wait intervals.

- `publication`: exact approved allowlist and hashes,approval reference,existing published files to preserve. Local production proceeds; new UGC HUB assets/code/entities/deployment wait for review approval. Schedule state belongs to the existing task owner; do not create or enable a task here.

## States and retries

`preparing → product_route_verified → inputs_ready → submitted → source_ready → finishing → qa → delivered_for_review → approved_for_publication → published_verified`

Product verification is genuine app behavior for Apps/Websites or canonical observed module/brief/source review for Superagent. The latter is not a live agent run.

After checking the actual source, alignment and selected ranges, record `source_ready` for local editing. If the editor calls this flag `ready`, document its scope in the handoff. Keep final QA pending until the exported file passes its own checks. An authorized local correction can proceed within the agreed scope. Recheck changed exports against their new hashes. Publication still requires approval for those exact files.

Use `needs_input`/`blocked_tool` only for the actual dependency; continue independent authorized work. Do not impose a main-video approval stop before finishing the remaining requested local variants. Preserve explicit session render preapproval; it is separate from final Hub-publication review. For hands-off runs, choose ordinary creative revisions yourself. Retry a paid render only when that run's applicable approval permits it and an actual failure cannot be fixed locally. Preserve original outputs and targeted retry reason. On unknown submission outcome, check job/history before retrying.

For Acquisition, R01–R03 are checked before submission, R04 on actual returned footage before final shot selection, and R05 on the exact final exports. Preserve internal failures and unverified limits; make bounded authorized repairs without adding a routine user-approval pause. See [reference and footage gates](acquisition-reference-gates.md).

Complete production means all requested playable exports and checks, not submitted-job count. Report output shortcomings plainly. Do not label a fictional prototype a live app or invent a review that tools cannot support.

## Timing and multi-story batches

Use UTC timestamps and elapsed monotonic/wall time where available. `scripts/timing.py` writes append-only events to the run's timing file and summarizes stage durations. Start at actual thread launch/first production action; keep engine setup and approval waiting separate in the parent batch record.

Suggested events: `run_started`, `app_started`, `app_ready`, `script_ready`, `inputs_ready`, `submitted`, `source_ready`, `finishing_started`, `first_main_ready`, `qa_complete`, `run_completed`. Add `retry_submitted`/`retry_ready` and explicit blocked/wait intervals when needed. Use source_ready time as an observed completion timestamp if no provider exact finish timestamp exists.

Report:

- Per-story end-to-end latency: launch→all profile-requested story exports+QA.
- Mean/median of completed story latencies; show sample count and any incomplete/failed stories.
- Time to first finished main and provider submission→observed source-ready time.
- Batch wall time: earliest launch→latest completed delivery.
- Batch output throughput: completed exports/batch wall time. Do not mistake batch wall time divided by9 for an individual ad's actual latency, or count three variants as three independent concept productions.
- Whether retries/app builds/capture waits are included; a benchmark of three stories is a measured sample, not a guarantee.

For explicitly requested separate chats, assign each a distinct directory and provider tabs plus a per-story cap. Keep the installed skill,shared library and other runs read-only. Save `result.json`/`timing.json` for parent aggregation; no inter-chat message requirement. The parent must not count an entire shared-account balance movement as a particular job's cost.

## Requested flow coverage record

The default complete-ad opening remains `creator-first-v1`: UGC presenter at final frame zero, then product under the same native narration. An explicitly selected Acquisition brief may instead set `opening_mode: visual_hook_first` and `ad_opening_policy: physical-visual-first-v1`: a short, motivated same-story physical action opens the ad, followed by its presenter before any product footage. This is the current 12-ad test treatment, not a universally accepted future default. Record positive per-variant `creator_start_frame < product_start_frame` for that mode, exact source/hash/range evidence for the physical action, and decoded final proof. Native voice may begin over the physical action and continue visibly with the same speaker; complete Base44 within each hook’s first five seconds. Preserve natural speech and readable product pacing; never accelerate speech/UI to force a prior duration or substitute a product-only opener. Without the explicit mode selection, preserve creator-first.

The first product shot of every new Superagent story is the approved 144-frame `opening`, once and uninterrupted at 24 fps: story-person greeting, current task prompt, exact Base 1 control, circle tap, match-cut zoom into the real preparation frames, then the reading hold. Follow it with only the relevant canonical modules. New `setup` is `opening` → `agent-card` → `connections`; `create` and `proactive` also begin with `opening`. Read the latest [Superagent opening contract](../../superagent-capture/references/opening-flow.md). The opening starts at the actual first-product frame, never at final-ad frame zero. A standalone product insert/prototype may start at its own frame zero and defer the once-per-story opening to its parent. Legacy `activation` is not the current greeting opener; use `legacy-setup` only for an explicit legacy request, preserving old evidence as historical.

Verify creator-first picture and decoded evidence, continuous same-speaker narration across the cut, all 144 opening frames exactly once, the selected follow-on modules and the exact final-media hash in every final A/B EDL. Source-library membership or a separately rendered opening does not establish final coverage. Record planned and actual picture windows separately; repair missing coverage locally without adding an approval pause. Read [requested-flow coverage](requested-flow-coverage.md).

## Mandatory exact-script narrative gate — 2026-12-12

Check the meaning of every spoken product claim against the captured screen before generation. Include the visible field label, value and relevant state in `prototype_verification.identity_checks`. A screen that says “Due 5:30 PM” supports a due time. To say “Pickup at 5:30 PM,” show a pickup field or equivalent action that confirms it. If the evidence differs, revise the line or the capture and repeat the review.

Apply [narrative-gate.md](narrative-gate.md) before new generation or a targeted source retry. Save per-variant script/packet hashes, concrete problem/action/payoff, dated CreativeResearch hook evidence (live-ad share is not performance), real prototype claim/beat evidence, line-to-shot purpose, current skill hashes, contextual lexical review and the full-frame canonical ending plan. A separate root editorial review must resolve all findings and approve those exact hashes. Invoke `scripts/validate_narrative.py` immediately before submission; missing/stale inputs fail closed. Mechanical pass is not editorial quality, user approval, provider authorization or final-media proof. Preserve approved variants and continue independent preparation without asking for redundant permission.
