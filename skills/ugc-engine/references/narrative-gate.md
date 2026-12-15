# Pre-generation narrative gate

Standing user correction, 2026-12-12: a technically valid prompt or export is not a usable story. Apply this gate before every new source submission and targeted source retry. It is an internal independent editorial checkpoint, not another user-permission request. Existing authorization and exact user choices remain controlling; preserve accepted variants unchanged.

## Separate evidence from judgment

1. Write the complete exact spoken script for each finished variant. Give each line a stable ID. Describe a particular problem, the demonstrated action, the visible payoff and how the hook leads to it. Do not let a rationale supply meaning absent from the words.
2. Bind claims to the current same-story prototype or canonical illustrative capture. Save real before → action → result evidence and its limits. A request is not a reservation; a draft is not a sent message; a recreated prompt is not a recorded live build. The script may only promise what this evidence supports.
3. Map each exact line to its shot's observable subject/action and explanatory purpose. Use current Captain Hook taxonomy and the user's dated CreativeResearch evidence. Live-ad share describes prevalence, not performance, spend, reach, CTR or conversions. Label the observation, adaptation and evidence limits separately.
4. Read and hash the current applicable skills and their relevant references, recording concrete application. Convo2 remains the spoken style. Check connected sentence movement, repetition, abstract filler, unsupported first-person history, awkward phrasing and unintended sexual/double meanings in the actual context. No word list can replace this review.
5. Plan the canonical ending with its complete motion/content, once and last, native CTA and continuous own-ad audio. Current explicit full-frame mobile direction requires an inspected full-frame portrait source or documented faithful portrait adaptation; landscape contain with black bands is not full-screen mobile. Preserve composition and motion rather than crop/stretch. Root can resolve the authorized adaptation locally; missing evidence holds submission, not independent preparation.
6. A separate root reviewer reads the exact words before the writer's rationale, examines the prototype and shot map, records concrete findings and resolves every issue. Review must bind both script bytes and complete packet bytes. The script author cannot approve their own record. This is model/workflow editorial review unless an actual human review is separately documented; never label it user approval.
7. Immediately before a paid call, rerun `scripts/validate_narrative.py` against that packet and separate review. Any missing file, changed hash, missing dimension, unresolved finding or missing root approval fails closed. Approval of a different script, body, direction or prototype is invalid. Recheck after any change. Hashes establish identity, not quality or functionality.

## Files and command

One packet and one independently written review per targeted final variant:

```
python3 ~/.codex/skills/ugc-engine/scripts/validate_narrative.py \
  --packet guard/<variant>.packet.json \
  --review guard/<variant>.editorial-review.json \
  --output guard/<variant>.report.json
```

Exit 0 requires `allow_generation:true`, `structural_pass:true` and `editorial_pass:true`. Exit 1 holds generation. `validate(packet_path, review_path, expected_reviewer='/root')` exposes the same report to a local submit preflight. Do not treat a cached report as a permit: rerun the validator, then bind the provider payload to those same exact words and files. This local gate cannot intercept a raw MCP call outside the guarded submission workflow; the submission owner must honor the gate and existing spending authorization.

## Packet contract: `ugc-narrative-gate-v1`

Every `{path,sha256}` reference uses the actual file bytes. Relative paths resolve from the packet directory. Text line wrapping may differ, but the ordered `lines[].text` must equal the whole exact script after whitespace normalization; words and punctuation cannot change.

- `scope`: `new_variant` or `targeted_revision`; `story_id`, `variant_id`, `author_id`.
- `exact_script`: `{path,sha256}`. `lines`: ordered `{id,text,kind}` where kind is `hook`, `body` or `cta`.
- `narrative`: `concrete_problem`, `depicted_action`, `visible_payoff`, `hook_body_handoff`, plus `problem_line_ids`, `action_line_ids`, `payoff_line_ids`.
- `hook`: `taxonomy` (one of `promise`, `everyday_moment`, `personal_account`, `product_in_action`, `bold_claim`, `pain_callout`, `new_launch`, `creator_native`, `character_comedy`, `offer_first`, `visual_spectacle`); original `source_url`, `observed_at`, `snapshot_date`, hashed `evidence`, `metric_kind:"live_ad_share"`, `performance_inference:false`, `observation`, `adaptation`, `evidence_limits`. The dated user research is a snapshot, not a fresh performance feed. Use an ISO snapshot date when known. If the screenshot prints month/day without a year, retain its exact descriptive `snapshot_date`, set `snapshot_date_precision:"source_text_year_unprinted"` and explain `snapshot_date_uncertainty`; never invent a year. `observed_at` remains the actual ISO inspection time. Separately require `hook.creative_research:{style,creative_format,evidence:{path,sha256},source_url,observed_at,metric_kind:"live_ad_share",interpretation:"prevalence_only",performance_inference:false,observation}`. Observed CreativeResearch styles (for example Bold claim, Problem callout or Demo) and creative formats (for example UGC) are not the Captain Hook deck taxonomy; record both without conflating them. A percentage such as95 describes the stated live-ad share, not performance.
- `claims`: `{id,claim,line_ids,scope,evidence:{path,sha256}}`.
- `prototype_beats`: `{stage,line_ids,claim_ids,observation,proof_kind,evidence}` for `before`, `action` and `result`. `proof_kind` is `actual_working_prototype` or `canonical_illustrative_capture`.
- `prototype_verification`: hashed JSON with schema `ugc-product-claim-proof-v1`, matching `story_id`, `proof_kind`, actual `capture:{path,sha256}`, all applicable `claim_ids`, `review:{status:"pass",reviewer,reviewed_at,mode,observations,unresolved_findings:[]}`, and `states:[{stage:"before|action|result",frames:[start,end_exclusive],observation,evidence:{path,sha256}}]`. Each state must reference actual decoded evidence. Include `identity_checks:[{field,input_value,result_value,expected_result_value,pass:true}]`; result must match the expected identity/state. An empty list needs an explicit `identity_not_applicable_reason`. A cached fact ledger, matching file bytes or correct live prototype cannot establish what an older recorded capture actually displays. A Sam→Jamie mismatch holds that story, not every other story. The reviewer verifies pixels and claim scope; the validator cannot read those facts from JSON assertions.
- `generation_direction`: `{path,sha256}` for the exact compact provider DIRECTION text, shared by the story’s targeted variants. It is reviewed with the packet. The submit preflight must compare the actual DIRECTION block against these bytes; nonempty arbitrary direction is insufficient.
- `direction`: hashed JSON with matching `story_id`, `variant_id`, `script_sha256`, and `narrative_beats`. Each beat has `script_line_id`, `exact_spoken_text`, `purpose` (`problem`, `build_action`, `visible_result`, `reaction`, `cta`), `visual_subject`, `observable_action`, `why_this_shot_explains_line`, `asset_route` (`generated_physical`, `canonical_capture`, `actual_prototype`, `canonical_ending`) and product `reference_evidence_ids` matching claim IDs. Every line must be covered. Additional continuity and forbidden-implication fields are encouraged.
- `skill_reads`: `{name,path,sha256,read_at,application,references:[{path,sha256}]}`. Use currently installed files, not snapshots. Required: UGC Engine, Convo2, Captain Hook, Camera Language, Eye Candy, AI Acting Director, Performance & Lip-Sync Director, Continuity Supervisor, Video Finishing & Handoff, plus Superagent Capture **or** PromptCapture/App Design Library/Story Prototype Library. Include current Marketing Writer/Brand Voice/canon evidence as applicable; semantic review remains responsible for the actual wording.
- `ending`: `route:"regular"|"superagent"`, hashed `asset` and `composition_evidence`, `frame_count:48|103`, `fps:24`, `full_composition:true`, `full_frame_portrait:true`, `once:true`, `last:true`, `source_audio:false`, `own_ad_audio:true`, `crop_content:false`, `stretch:false`, `composition_method`, `cta_overlap_plan`. Its proof JSON must contain `status:"pass"`, exact `asset_sha256`, `output_width:1080`, `output_height:1920`, matching frame count, `full_frame_portrait:true`, `preserves_motion_and_content:true`, `reviewer`, and `evidence_paths`. This prepared-asset record does not replace actual-final decoded frame and audio QA.
- `unresolved_findings`: empty before approval. Extra writer decisions and evidence are allowed.

## Separate editorial record: `ugc-editorial-review-v1`

Required: `reviewer_id:"/root"`, `reviewed_at`, `story_id`, `variant_id`, exact `script_sha256`, exact `packet_sha256`, `decision:"approved_for_generation"` and `findings:[]` (or findings with `status:"resolved"` and concrete `resolution`). Root writes it only after actually reviewing the frozen packet.

`checks` has an independent `{status:"pass",finding:"specific observation"}` for each:

- `problem_action_payoff`
- `hook_body_handoff`
- `connected_narration`
- `repetition`
- `awkward_or_sexual_double_meaning`
- `claim_truth_and_demo_scope`
- `shot_line_alignment`
- `hook_research_scope`
- `canonical_ending`
- `current_skills`

Mechanical attention flags (`duplicate_sentence`, `possible_double_meaning`, `abstract_bridge`) require explicit contextual `attention_flag_resolutions.<id>:{status:"resolved",finding:"..."}`. A flag is not a semantic verdict; it may be intentionally acceptable after context review. The workshop example rule bans the whole word “come” in that story only; it is not a universal English ban. Exact same-story rejected passages in `narrative-rejections.json` must be revised. They are small historical regression fixtures, not a general quality classifier.

## Limits and handoff

Regression tests cover missing/stale evidence, script/shot mismatches, self-approval, unresolved findings, unsupported performance inference, known rejected passages and false full-frame ending declarations. They do **not** establish that new copy is natural, funny, clear, high-performing or good. Keep structural tests, independent editorial findings, explicit user selection, measured audience outcomes and actual-media QA separate. Never use an automatic quality percentage.

The submit owner must also validate current model/quote/cap, no duplicate jobs, dialogue field limits and the complete provider request. Preserve the original request and returned enhanced/processed prompts; actual audio/picture inspection still governs final editing. No guard pass authorizes Hub upload or publishing.
