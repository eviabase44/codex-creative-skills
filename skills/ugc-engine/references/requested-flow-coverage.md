# Scoped ad openings and requested Superagent flow coverage

The explicitly selected Acquisition visual-hook test uses physical-visual-first-v1: a readable, motivated same-story physical action or composition from final frame zero, then the visible UGC presenter, then the canonical product. This is not a product-only opening. Record positive per-variant creator_start_frame and product_start_frame with creator_start_frame < product_start_frame. Keep native same-speaker narration continuous across the creator-to-product cut. General and historical creator-first-v1 records retain their creator-at-zero contract; do not relabel old accepted media or retroactively impose the new prefix. Allow readable pacing and natural speech rather than forcing the old duration.

The first product shot of every new Superagent story is the approved 144-frame `opening`, once and uninterrupted at 24 fps: story-person greeting, current task prompt, exact Base 1 control, circle tap, match-cut zoom into the real preparation frames, then the reading hold. Follow it with only the relevant canonical modules. New `setup` is `opening` → `agent-card` → `connections`; `create` and `proactive` also begin with `opening`. Read the latest [Superagent opening contract](../../superagent-capture/references/opening-flow.md). The opening starts at the actual first-product frame, never at final-ad frame zero. A standalone product insert/prototype may start at its own frame zero and defer the once-per-story opening to its parent. Legacy `activation` is not the current greeting opener; use `legacy-setup` only for an explicit legacy request, preserving old evidence as historical.

Verify the selected physical/presenter picture policy and decoded evidence, continuous same-speaker narration across the cut, all 144 opening frames exactly once, the selected follow-on modules and the exact final-media hash in every final A/B EDL. Source-library membership or a separately rendered opening does not establish final coverage. Record planned and actual picture windows separately; repair missing coverage locally without adding an approval pause.

## Two checks, one current contract

Before assembly, record scope, selected current library flow, per-variant physical/presenter/product windows, story-person greeting/prompt and required follow-on modules. Before delivery, check the actual final file and picture/voice EDLs, each required module, hashes and decoded evidence. This is a production check, not a new user-approval pause. New Hub publication still waits for approval of the exact deliverables. Keep the schedule unchanged.

The helper `scripts/verify_module_coverage.py --record <coverage.json> --out <report.json>` probes actual media identity, frame count and 24fps; checks expected variants, picture order/ranges and the declared native narration join; and binds recorded reviews to the final hash. It does not watch or listen to the film, prove speaker identity from pixels/audio, or establish visual fidelity by itself. Reviewers must inspect actual encoded evidence and honestly record pass/unverified. Fixture tests are not campaign QA.

## Current record

Use deliverable_scope: "complete_ugc", the current requested_flow (setup, create, or proactive), opening_policy_version: 1, and expected_variant_ids from the manifest. Explicit visual-hook-test records declare opening_mode: "visual_hook_first", profile: "acquisition-weekly", exact story_id and ad_opening_policy: "physical-visual-first-v1", with exactly two final variants. General/historical records declare ad_opening_policy: "creator-first-v1". Each variant has a positive integer `product_start_frame`; a record-level value is only a shared fallback. A/B product starts may differ. There is no fixed final duration.

Each variant contains:

- `final_media`: actual path, SHA256 and frame count.
- `picture_edl`: ordered visible rows with output start/end-exclusive frames. For physical-first, exact contiguous [0,creator_start_frame) rows use role:"physical_opening", followed by exact contiguous [creator_start_frame,product_start_frame) rows using role:"creator"; neither has a product-module label. For creator-first, the original contiguous [0,product_start_frame) creator interval is unchanged. Product rows use their canonical module IDs. The approved opening must be the first product row, once and uninterrupted.
- The opening row has `module:"opening"`, `timebase:"authored-opening-v1"`, `module_start_frame:0`, `module_end_exclusive:144`, and output `[product_start_frame,product_start_frame+144)`. Never label these as source-video frames. Its source map is authored screenshot frames0–103, real source469–493 at104–128, then source493 held at129–143.
- Original follow-on modules retain `source_start_frame` / `source_end_exclusive`, with native1:1 frame cadence. Intentional recuts or speed changes need a separately reviewed adaptation, not an unexplained mismatch.
- `voice_edl`: `speaker_id`, `source_asset`, source/output start and end-exclusive frames for the actual native voice clips. At least one clip crosses the first-product cut, or the adjoining clips meet there with the same speaker and asset. Native source/output durations match. No voice gap or speaker swap is allowed at this picture cut. A clean source edit between adjoining clips is acceptable only under the recorded join review; do not invent listening approval.
- `narration_continuity_review`: `status:"pass"`, identified `reviewer`, and `final_media_sha256`; it records actual evidence-based assessment of the continuing native narration, not source-setting intent.
- `readability_review`: entries for creator, physical_opening when applicable, and each required module, with status, reviewer and `decoded_frames`. Each image record has actual path/SHA256, `output_frame` and the final media SHA256. Creator evidence lies before product. Opening evidence covers greeting (module0–15), fully typed/read prompt (64–87) and preparation (104–143). Follow-on evidence lies in its actual visible window. Preserve source identity separately from the authored opening clock.

### Physical opener source evidence

Each physical_opening EDL row declares source_asset, source_start_frame and source_end_exclusive in its bound 24fps source or explicitly conformed derivative. Source/output lengths must match; all physical rows cover exactly [0,creator_start_frame), without gaps or overlap. The subsequent creator window must be nonempty and end at the first product frame.

readability_review.physical_opening contains status, reviewer, final-bound decoded_frames, exact story_id, same_story:true and a concrete physical_action explaining what is visible and why it belongs to this story. It also contains source_evidence: one entry per exact physical source interval, each with source_asset, source_start_frame, source_end_exclusive, story_id, status:"pass", reviewer, physical_action and source_media:{path,sha256,frame_count}. The checker verifies the local source hash, 24fps/frame count and exact reviewed interval. A same-story assertion without that source binding fails. The review still requires actual human/model inspection; hashes cannot establish physical causality or relevance.

The explicitly selected Acquisition physical-first policy requires the canonical ending as well as the selected flow: exactly one source[1385,1488) ending row, 103 unchanged frames, ending at the actual final-frame count with no overlapping picture. The source-ending asset must remain silent and the ad's own audio continuous under the separate finishing/audio review. This helper checks picture ranges and recorded evidence, not soundtrack perception. Old creator-first records retain their earlier validator scope so accepted historical records are not retroactively failed.

Convo2 only and Happy Wan45 only are the current permanent Acquisition writing/model rules. Physical-visual-first is an explicit mode for this twelve-ad test, not the default for every future Acquisition run. Future/default and historical creator-first records remain valid. Writing/model selection, distinct A/B physical concepts and historical-footage B-roll-only eligibility are recorded and verified by the enclosing run/preflight; this module checker does not infer them from filenames.

Minimal opening row example (the rest of the complete ad/required reviews is intentionally omitted):

```json
{"module":"opening","role":"product","visible":true,"timebase":"authored-opening-v1","module_start_frame":0,"module_end_exclusive":144,"output_start_frame":48,"output_end_exclusive":192}
```

## Scope and history

`standalone_insert` uses explicitly requested modules and does not inherit a creator hook, whole-story opening or ending. A product-only export is not a complete ad. Its parent final edit supplies once-per-story opening/ending ownership as required. Prototype capture also belongs to that product-asset scope, not to a claim of a finished presenter ad.

`legacy-setup` preserves the original activation→card→connections source sequence only when deliberately requested; require `legacy_setup_request:{"explicit":true,"reference":"actual request reference"}`. It is never a default or automatic fallback for new work. Complete ads still require a presenter before that explicitly requested legacy product sequence, after any physical prefix selected by the current policy. Old activation-first manifests remain historical evidence and are not silently relabeled or reapproved by the current checker.

The prior optional `required_opening` source-range constraint remains available for an explicitly requested legacy range. New `opening` uses its authored module clock instead. Source inventory and the historical v05 activation-at-frame-zero layout never satisfy the current complete-ad rule.

The ending is unchanged: 103 silent source-ending frames exactly once and last, with the ad’s own approved audio bed through the card and natural continuing CTA captions. Do not force final-ad silence or fade the bed at the first ending frame.


## Explicit selected task modules

A complete Acquisition ad may use `requested_flow:"selected-modules"` when its actual story needs only a subset of observed canonical modules, such as `requested_modules:["opening","script-result"]`. Do not label that sequence `create`, because named `create` includes `files`. Set `selected_flow_brief:{path,sha256,selection_reason}`; the referenced JSON must contain the same `storyId` (or `story_id`) and exact `sequence`. This records a concrete production selection, not fabricated human approval. The validator rejects missing/mismatched brief evidence, duplicates, unknown modules or a sequence without the opening. It appends the separately owned ending and verifies its complete103frames once and last. All existing first-product144frame, physical/creator evidence and native narration checks remain in force. Canonical named and historical flows keep their existing behavior.
