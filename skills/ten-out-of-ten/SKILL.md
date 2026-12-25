---
name: ten-out-of-ten
description: Review every completed MCP-generated asset and variant against the brief before use or delivery. Score images, video, audio, writing, designs and interactive outputs, retain or discard takes from selection, and direct bounded repairs or authorized retries. Use for 10/10 quality checks and final acceptance.
---

# 10/10 Asset Review

Apply after each completed generation, including async completions, individual variants, edited derivatives and replacements. The agent conducts the review. The calculator keeps decisions consistent. This skill does not intercept provider calls outside the agent's workflow.

## Before generation

Record the brief, intended use and audience in a sentence. Identify explicit constraints, approved references and what must remain unchanged. Define the test of success before seeing the result. Keep these fixed across attempts. Establish the provider and the total authorized scope, including trial count or spend. An instruction to review assets grants no new spending, sharing or deletion authority.

## Inspect the artifact

1. Resolve the actual result and verify it corresponds to the job. Keep the review card, ledger and supporting evidence in a private project folder outside the installed skill and any public repository. Record only the source and parent identifiers, variant, version, prompt or change, model and file location needed to identify the result. Use project-relative paths. Never log credentials, signed URLs or unneeded personal data.
2. Inspect each result directly, at the intended size and in context. Use [the relevant tests](references/tests.md). For batches review every file. For a usable excerpt in a flawed take, record the source in/out and review that excerpt separately. A good thumbnail cannot approve a whole clip.
3. List required checks with pass, fail or unknown. Cover the actual brief, deliverability, nonnegotiable content, relevant continuity and permitted use. An explicit violation vetoes acceptance at any score. A blocked tool, missing file, unplayed sound or uncertain job status means inspect or hold. Verify an uncertain job before retrying. Never count a transport error as a creative rejection.
4. For a potential 10, view the complete output as the recipient would use it. When authorized and available, request an independent review from a fresh agent or viewer. Share only the approved brief, necessary references and artifact. Ask what they saw, heard or achieved before disclosing your score. Only actual human feedback qualifies as audience testing. If independent review is unavailable, label the rating provisional. Resolve disagreements against the brief with evidence. Record the reviewer’s role, what they inspected and what they found in `independent_evidence`. A fully inspected hard failure can go straight to a repair or authorized retry. A subjective decision requires independent evidence.

## Five criteria

Choose one observable test for each. Award 0 to 2 in half points and write the supporting observation with a location, time, comparison or measured result.

| Criterion | Question |
|---|---|
| Intent | Does the asset do the job the user specified for this audience? |
| Clarity | Can the audience understand, perceive or operate the key idea without coaching? |
| Fidelity | Does it preserve required facts, identity, references, relationships and continuity? |
| Craft | Are form, performance, timing and technical execution free of distracting errors? |
| Fit | Does it work in the actual destination, at final scale, beside adjacent material? |

A **0** means broken or contrary to the goal. **0.5** means major reconstruction is needed. **1** means usable with a distracting issue. **1.5** means a minor, identifiable improvement remains. **2** requires positive evidence and no meaningful improvement to that criterion within the brief. Use null for untested criteria. Never average variants, invent evidence, round up or change standards to get a pass.

**10/10** requires five 2s, all checks passed, full inspection, independent confirmation and no unresolved defect. A sum of 10 with incomplete review stays provisional. A 9 can be the strongest available fallback and still fall short. Subjective taste is not a failed requirement. A user may explicitly select a lower-rated take. Record that override separately without inflating the score.

## Act on the decision

The calculator uses Python 3.10+ with `fcntl` file locking on macOS or Linux. In your private project review folder, set `SKILL_DIR` to the installed `ten-out-of-ten` folder and run the following command on your completed card.

```sh
python3 -I -B "$SKILL_DIR/scripts/review.py" review.json --log ledger.jsonl
```

Read the JSON `decision` and `exclude_from_edit` fields before acting. A successful command or a score of 10 alone can still mean inspect or hold. If the calculator reports an error, hold the asset and check the inputs and ledger.

Use [the review card](references/card.json) as a starting shape. Keep its four baseline checks and add a named test for each distinct constraint. For each passed or failed check, put a specific observation under the matching name in `check_evidence`. The calculator rejects common placeholders and single-character answers for checks, criterion evidence and independent evidence. Only the reviewer can verify what the evidence says.

Set `source.status` to `completed` after verifying a provider result or `local` for a verified local assembly. Keep it `unknown` for unresolved jobs. A reported state without confirmation or a job ID without a state requires inspection. Older cards without a job ID or status remain readable.

For a local result, set `source.file` to a path relative to the review card in your private project folder. The calculator checks for a readable, nonempty regular file before approval, repair or retry. Absolute paths, `~/` paths and local `file://` URIs work. Relative paths start beside the review card. For older cards such as `Full/Review.json` with `Full/take.mp4`, it also checks the parent directory if the first folder matches the card's folder and the adjacent path is absent. A missing file requires inspection. This check cannot verify the contents or prove playback. For verified remote or inline results leave `source.file` blank and record a safe result ID or description. The calculator recognizes remote URIs, library handles and inline markers without downloading or verifying the result. Legacy cards without a file remain readable.

If any rights check fails, set `use_permitted` to `fail` and hold the take. The calculator also holds failed checks with explicit rights, permission, consent, copyright or license terms such as `music_rights` and `usage_permission`, even if the baseline check still says pass. Use `unknown` until permission is verified.

Keep the five criterion names unchanged. For every defect, pair its precise description with a stable `defect_ids` entry such as `dial.hands.color`. Use one distinct ID per defect, in the same order. Reuse it if the defect returns in a different place or at a different time. Missing, duplicate or mismatched IDs prevent both repair and retry. Flag `repeated_failure` when the failure recurs even if phrasing changes.

Use one stable `slot` per project and requested output and one unique `asset_id` per attempt or derivative. If a single call returns several choices for one slot, review the entire batch before allocating another attempt. Recheck whether a passing alternative already exists before submitting a retry. The ledger blocks a new retry once the same slot has an approval. It cannot see unrecorded alternatives or validate the project budget. Keep the same asset ID for a re-inspection. Keep the same ledger across attempts. A logged `retry` reserves one attempt immediately. Never act on a dry run or a duplicate. Set `retries_left` to the remaining authorized retries before this action, capped at two. Check the shared project budget separately across slots and avoid parallel retry submissions against the same allowance. If local execution is unavailable, apply the same review rules manually, keep records with the working project and hold paid retries until the ledger can be checked.

- **Accept** (`approve`) only verified 10s into final selects. Compare eligible options in context and preserve the current approved version.
- **Inspect or hold** when evidence is missing or authority is unclear. Recover accessible evidence yourself. Never regenerate merely to get a second opinion.
- **Repair** a specific fixable defect first if in scope. Keep good material, preserve the source, and inspect the derivative. Avoid repeated passes that do not improve the result.
- **Discard** a failed take from the working selection. Keep the original file, rejection reason and useful handles recoverable. Never delete provider assets, overwrite an approved take or hide an unmet requirement.
- **Regenerate** (`retry`) only if the decision permits a targeted retry, the original request covers it, and the provider, budget, rights and current instructions still permit it. Name the defect, change one controllable variable and state the expected improvement. Use the selected authorized generation tool. The calculator never submits jobs. Count every retry in the slot and shared project budget before submission. Use at most two retries per slot, fewer if requested or allowed, and zero paid retries without authorization. Stop on repeated failure, uncertain submission, lack of a specific improvement, or an exhausted limit. Do not switch models to evade a restriction.

Recheck the selected material inside the final assembly. Report concise results with the asset ID, observed score, decision, decisive evidence and any remaining defect. If no version passes, show the best available candidate as provisional with its exact shortfall and stop the loop. Avoid making the user inspect every failed variant unless requested.
