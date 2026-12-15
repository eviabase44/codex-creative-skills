# Capture a Superagent baseline

Use this procedure when adding a new flow, device or material product-design revision. Start with the current user-selected source. Existing verified modules can be reused without recapture when they fit the brief.

## Copycat extensions

For supplied video content swaps, follow the Copycat source-frame route: retain every decoded frame and native timestamps, track the actual replacement areas, edit only those areas and compare aligned motion. Native editable product reconstruction is a separate explicitly labeled mode. Keep source references and original artwork when extending the library.

## Source and scope

Record the source URL/file ID, title, capture date, source type (live product, supplied recording, design file, marketing demonstration), device and viewport. A marketing video demonstrates its depicted UI; it is not proof of the current live product. Record any known version/date mismatch. Keep full original source access and save only the relevant excerpts locally.

Map the actual journey before coding: entry state, user action, response/loading state, next state and outcome. Ask which parts matter if the user's scope cannot be inferred. Candidate beats to inspect include prompt entry, submit, response/plan, task detail and result; these are discovery prompts, not a claim that the product uses that sequence. Capture mobile separately if needed; do not scale desktop down to claim native mobile fidelity.

Use connected Figma tools for accessible design sources, and supported browser/computer tools for live UI capture. Read-only navigation and safe local interactions may proceed within the request. Stop before consequential live operations not authorized by the task. Prefer existing safe example tasks or a supplied recording; capturing a screen does not require activating its underlying integration. Never store authentication tokens, raw private reasoning or unrelated account history in the template.

## Evidence to retain

For each state, retain the actual screenshot/frame, pixel dimensions, crop rectangle if any, source timecode, visible UI labels and measured geometry/type/color tokens. Record whether a font or asset is exact, a permitted export, or a substitute. Capture before/action/after and short transitions where available. Preserve original assets; create redacted review copies if private account data appears.

For each transition, record its trigger, starting/ending state, duration/fps or timing uncertainty, loading behavior, scroll/focus behavior and pointer/tap path. A still image cannot establish animation timing. Do not invent hidden app behavior to connect unrelated screenshots.

## Library record

`library.json` contains arrays of sources, modules and flows. Add records only when actual evidence exists:

- A source record: ID, type, title, URL/Drive ID, capture date, observed device/viewport, preserved assets and checksums where available.
- A module record: ID, source IDs, state/transition represented, supported device, exact reference paths/timecodes, measured tokens, editable slots, implementation path and status (`captured`, `implemented-unverified`, or `verified`).
- A flow record: ID, ordered module IDs and allowed branches, trigger/action for each edge, state carried across edges, and tested outcome.
- Verification: reviewer/date, exact comparison assets, tests performed, unresolved differences and whether the module is suitable for ordinary reuse. Keep user approval separate from technical/visual verification; do not infer approval from silence.

Do not add empty template modules with invented UI. An empty registry is valid while awaiting the first source and must keep its unavailable status. A verified subset may be reused while other modules remain unavailable.

## Build and review

Reconstruct each state from one inspected composition. Keep source-derived chrome separate from editable story data and production/review controls. Make the prototype's own interactions the basis of the video states so they do not drift into unrelated implementations. Record authored timing adaptations separately from observed source timings. Use a deterministic capture/timeline mechanism if rendering multiple versions is needed; select it after inspecting the source rather than treating the builder's renderer as compatible.

Review the full transition, not just its resting screenshot. Compare source/result geometry, text treatment, focus, layering, scroll and motion. Test at least the requested journey and its relevant back/cancel path with substituted content. Fix unexplained drift before setting `verified`.

## Storage

Save the compact skill, editable implementation, content brief, provenance, comparison and verification in an appropriately named private Codex project folder. Keep live source captures restricted unless explicitly intended and cleared for finished delivery. Store only current needed assets locally. Save a concise continuation summary, clearly labeled as a summary, in Chat archives. Record Drive file IDs, URLs, bytes and checksums in the project manifest.
