# Unattended runs

Use this contract when the caller requests an automation or machine-readable output. Do not create or change a schedule unless separately requested. A skill file does not itself wire an automation to its validator.

## Run behavior

- Load current writer canon, the relevant calibration profile and the supplied evidence. Do not depend on an interactive answer arriving during a scheduled run.
- Apply `user-rulings.md` and `calibration.json.standing_user_rules` on every run. Current branded mode uses profile `base44-branded-models-2026-10-26`, includes Base44 naturally once and permits all four user-supplied forms. No question hooks, including questions without question marks. New hooks are at most seven words; exact longer supplied examples/template realizations remain narrow exceptions. Resolve placeholders and alternatives before delivery. Do not release rejected wording or append a brand name to evade a rejection.
- Run the current plugin's full `scripts/brand_lint.py`, which covers word swaps as well as banned terms. Review warnings in context. Keep its mechanical result separate from editorial decisions and human approval. The package need not contain `CODEX.md` to supply valid current canon.
- For a multi-scenario library, attach `pattern_id`, `build_target` and `required_demo` to each entry. A specific hook is eligible only for a matching brief and evidence. A library is not a single-video test set; do not equate variant count with distinct creative mechanisms.
- For this standalone hook workflow, "current canon" means the applicable local editorial files listed in `writer-guidance.md`. It does not imply live BrandFeedback, PMM approval, telemetry or a complete Marketing OS launch workflow. Do not start those workflows or claim their gates passed. If the caller explicitly integrates Captain Hook into a wider workflow, preserve that workflow's actual required approvals and dependencies.
- If the profile does not match, essential evidence cannot be inspected or current required canon is unavailable, return `held` with an empty `hooks` array and the precise missing dependency. Do not quietly switch to generic draft mode.
- Apply `curation.md`, including private overgeneration, copy-first review, evidence review, semantic deduplication and at most two repair rounds. A different reviewer can strengthen review but is not proof of correctness; accurately record whether it was a separate agent or a separate pass.
- Return only passing hooks in `hooks`. Use `ready` when the target count is met, `partial` when fewer pass and `held` when none can be released. `ready` means editorially selected for downstream draft use, not human approval, verified live performance or permission to publish.
- No forced numerical quality score. Keep brief reasons and the strongest remaining uncertainty for each selected hook. Never fill a deficit with rejected drafts.
- Validate the saved JSON. A downstream consumer must enforce this result rather than trusting a model-written status. Exit code 0: structurally valid ready result. Exit code 2: structurally valid partial/held result; handle its shortfall deliberately. Exit code 1: invalid payload; do not consume it.

## JSON contract (version 2.0)

Return one JSON object without Markdown fences when machine-readable output is requested. Required fields:

| Field | Value |
|---|---|
| `schema_version` | `"2.0"` |
| `status` | `"ready"`, `"partial"` or `"held"` |
| `requested_count` | Positive integer |
| `format` | `"video"` or `"copy"` |
| `profile_id` | Matching ID from `calibration.json`, or null when held |
| `profile_match` | Boolean; semantic judgment, not a string comparison |
| `canon_root` | Current loaded Marketing OS root, or null when unavailable |
| `canon_loaded` | Boolean; true only after reading the applicable current files |
| `review_method` | `"separate_agent"`, `"separate_pass"` or `"not_run"` |
| `reviewer_id` | Actual reviewer ID if separate_agent; otherwise null |
| `brief` | Object with nonempty `audience`, `primary_promise`, `body_entry` and numeric `opening_seconds` > 0 |
| `sources` | Array of `{id, locator, inspected, kind, evidence}`. `inspected` is true only when actually accessed. `kind` is creative_source, product_fact, user_brief, authentic_account or offer. `evidence` describes what the source directly supports and its limits. |
| `hooks` | Selected hooks only, with the fields below |
| `shortfall_reason` | Empty string when ready; concrete nonempty reason otherwise |

Each selected hook:

| Field | Value |
|---|---|
| `id` | Unique string |
| `vo`, `screen` | Exact strings; at least one nonempty |
| `meaning` | Short statement of the distinct motivation or mechanism |
| `benchmark_ids` | Nonempty array of approved example IDs from the matching profile |
| `claims` | Nonempty array of `{claim, source_id, support, scope}`. Include the core promise and implied claims. `support` must be direct; `scope` is source_message, product_fact, personal_result or offer. Creative footage alone can support source_message, not verified functionality/results. |
| `gates` | Six objects keyed accuracy, relevance, hook_strength, voice, execution, distinctness. Each has `decision: "pass"` and a specific nonempty `reason`. Do not fabricate passes to fit the schema. |
| `risk` | Strongest remaining uncertainty, not a hidden failed gate |
| `opening` | For video: first_frame, sound, handoff, duration_seconds_estimate, visual_brand_seconds, spoken_brand_seconds (null for no spoken brand) and brand_timing_override (null unless explicitly requested). For copy-only, null. |

For a held run, include the intended brief or explicit "unknown" values and an empty hook list; empty sources and null dependencies are valid. Do not put placeholder evidence in a selected hook. If timing intentionally differs from defaults, record the user's instruction in `brand_timing_override`.

Run from the skill directory (use absolute paths when elsewhere):

```bash
python3 scripts/validate_run.py /path/to/run.json
```

The validator loads `scripts/brand_lint.py` from the declared `canon_root` and runs its complete mechanical checks on the exact VO and screen copy. The plugin reads its own current banned vocabulary and word-swap files. `--banned-words` remains an optional compatibility argument; if supplied it must point inside the same canon root. Missing or unreadable required canon/linter files fail the run. `CODEX.md` is optional and is not a dependency of this check.

The validator also checks structure, references, declared gates, calibration IDs, timing bounds, exact duplicate copy and count/status consistency. It rejects common interrogative openings, question punctuation, unresolved template slots, excluded platform names, repeated/missing Base44 in the primary branded hook, exact rejected lines (including trivial brand suffixes) and hooks exceeding seven words without a matching explicit exception. A shorter screen caption does not need to repeat the spoken brand name.

The JSON result includes `brand_lint` reports. Hard failures invalidate the run. Warnings stay visible for contextual editorial review and do not automatically fail it. Record the applicable rule and reason when retaining a contextual term; never rename a builder's actual customers just to remove a warning.

For templates, a structural match cannot verify that the substituted words are a meaningful build type; review that against the actual brief. The checks cannot establish that evidence entails a claim, that different strings mean the same thing, that every question has been detected, that a reviewer was independent or that the hook is creatively strong. Action/intent, natural spoken delivery, semantic rejection matching and the six curation gates remain mandatory editorial checks. A mechanical pass does not certify accuracy, official brand approval or performance.
