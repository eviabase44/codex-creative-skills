# Present Flow reference kit

This public skill bundle preserves 14 approved composition entries, their dependencies, exact expressions, collected media, 42 still previews and the checksums of three external After Effects snapshots. The approved catalog controls selection; unrelated items inside an AEP are not approved templates.

Read `docs/KNOWN-ISSUES.md`, `docs/MOTION-SYSTEM.md`, `docs/CONTROLS.md` and the selected `docs/rigs/` guide. The extracted JSON is evidence, not a full serializer or a validated renderer.

Supply an authorized copy of the original project separately for native inspection. Compare its checksum with external_projects in the manifest before using it. Relink to the included media in a duplicate and consult docs/FONTS.md for font requirements.

Run `python3 scripts/present_flow.py verify` from the Copycat v3 skill root. `--strict` also reports the nine preserved inspection findings and intentionally fails until resolved. A package integrity pass does not certify visual fidelity.

The legacy browser studio, historical builders and standalone package tests referenced in older handoff notes are not bundled. Use the skill's bridge and regression tests. Public packaging removes logs and replaces host paths in extracted JSON with portable paths; `integration-manifest.json` records the distributed hashes. Original expressions are unchanged.

Publication of this skill was authorized by its owner. Reference artwork, fonts, trademarks and other third-party material retain their existing rights; no blanket media redistribution license is granted.
