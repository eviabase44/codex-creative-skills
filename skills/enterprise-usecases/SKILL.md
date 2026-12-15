---
name: enterprise-usecases
description: Search and adapt enterprise stories, script variants, hook pairs and prototype briefs from a user-supplied story bank or the included fictional sample.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# Enterprise usecases

Use an authorized local story bank. This public edition includes one fictional example and the offline reader. Pass --bank FILE to use your own JSON or a matching ZIP. Keep private data outside this repository.

## Retrieve a story

Run these examples from this skill’s directory, or resolve `scripts/bank.py` against the directory containing this file. Python 3 uses only its standard library. The reader works offline.

```sh
python3 scripts/bank.py --view cases --limit 0
python3 scripts/bank.py --department Finance --writer "Convo 2" --view brief
python3 scripts/bank.py --product app --hook-type "Problem call-out" --view hooks
python3 scripts/bank.py "deadline"
python3 scripts/bank.py --id UC004 --view hooks
python3 scripts/bank.py --id UC004-AJ1 --view script --hook B
python3 scripts/bank.py --id UC004-AJ1 --view record
python3 scripts/bank.py --verify
```

Search accepts a phrase. Find the use case first, then pass its `UC` ID to see all four variants. Repeat `--id` for multiple selections. Results default to 12 matches. Use `--limit 0` for all. A hook-type filter selects stories containing that type. The hooks view retains both alternatives. For a full record, request only the IDs needed.

## Use the bank

- For browsing, give the script ID, title, writer, product and first-person description. For exact retrieval, use the saved words. Label any new copy as an adaptation and retain the source ID.
- The description is separate from dialogue. The User Stories Hub summary is one plain first-person sentence of up to 18 words starting with “I built”, “I made” or “I run”. It names a tool and the particular problem or outcome.
- Each script has two interchangeable openings. Use one opening per take, with Base44 spoken once in that opening. Both lead to the same body. Hook types follow the saved Creative Research taxonomy. Five seconds is the target. Verify timing on actual audio when producing a take.
- Preserve speaker labels for Average Joe and connected solo narration for Convo 2. For rewrites, follow the corresponding writing skill where available. Keep the concrete build request, the person talking through the tool, the decision or action, the visible change and the closing reaction.
- For a prototype handoff, retrieve `build_prompt`, `product_route`, `beats` and `prototype_brief` from the same record. Include the screen action, result, state to retain and source boundaries. Keep apps, websites and agents on their respective routes. The bank records concepts for later Hub production. Check the saved editorial flags before production and surface any affecting the selection.
- For a weekly shortlist, carry the bank and story IDs plus the chosen hook ID. Check supplied history before calling a story unused. The snapshot has no live cadence, approval or performance information. Importing, publishing, building and scheduling are separate actions to take only when requested.

## Data format

[The sample](assets/example-bank.json) defines the JSON schema. Use a records array with unique story and script IDs, A/B hooks, scripts and a prototype brief. Optionally supply an editorial_flags object keyed by script ID. ZIP input uses enterprise-ugc-bank.json and an optional qa-report.json at the root. The reader opens members in memory. Verify the bank before selecting a story, and keep any authoring archive separate from exports.
