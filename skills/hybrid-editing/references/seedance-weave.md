# Seedance 2.5 and Weave: routing and evidence

Research checked on 2026-11-03. These notes distinguish documented model behavior from one observed integration contract. Recheck controls when giving platform-specific instructions; do not treat this snapshot as a permanent product limitation.

## Primary sources

- [BytePlus Seedance 2.5 prompt guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide): reference roles, subject mapping, multi-view support, editing constraints, and troubleshooting.
- [fal prompting guide, attributed to BytePlus](https://fal.ai/learn/devs/how-to-use-seedance-2-5): define a source video, limited edit scope, appearance references, and inherited motion. Its guidance cautions against needlessly re-describing motion already established by a video.
- [fal reference-to-video schema](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video/api): current task selection, media roles, and parameter rules.
- [fal US-hosted reference schema](https://fal.ai/models/bytedance/seedance-2.5/us/reference-to-video/api): check this when using that route.
- [Weave model provider list](https://content.weave.figma.com/models-available-for-third-party-api-usage): lists Seedance 2.5 and Seedance 2.5 Reference as supplied through fal. This list does not document the node UI or its internal routing.

## Task selection

| Task | Meaning | Preservation implication |
|---|---|---|
| Reference | Uses media to guide a new video | Source correspondence is requested, not an edit lock |
| Editing | Modifies a supplied video | Appropriate for limited replacements in an existing shot |
| Extension | Adds footage before or after the source | Does not mean replacing existing shot content |

At the checked fal endpoints, the `task` field accepts `auto`, `reference`, `editing`, and `extension`; its default is `reference`. Explicit `editing` automatically uses `auto` for duration and aspect ratio. These are fal-specific settings: do not instruct a Weave user to enter fields their node does not expose, or copy BytePlus or Runway parameter names into Weave.

For a confirmed Reference task, match output duration and aspect ratio to the source where supported if temporal correspondence is the objective. Avoid inheriting an unrelated default duration. For a confirmed Editing task, follow its Auto/source-following requirements. If the integration hides task selection, disclose that uncertainty rather than asserting that adding “Edit” to the prompt overrides the backend.

Seedance references and editing can preserve movement closely, but neither a timestamp nor an editing mode establishes frame-perfect output. Evaluate the actual result.

## Weave connector snapshot

The connected `weave_find_model` lookup for **Seedance 2.5 Reference** returned:

- Model route: `bytedance/seedance-2.5/reference-to-video`.
- Inputs: a prompt and a mixed image/video/audio references collection.
- Duration choices including `auto` and 4–30 seconds; the returned default was `10`.
- Aspect-ratio choices including `auto`.
- Resolution choices of 480p, 720p, and 1080p, plus draft/audio/encoding options.
- No `task` parameter in that returned contract.

A lookup for **Seedance 2.5 Edit** returned no matching model. This does not establish that Weave cannot edit or that all UI variants lack task selection. The internal task sent by a particular flow was not inspected. Never turn this snapshot into a diagnosis of the user's failed render.

When connected tools are available, discover their current schemas and use `weave_find_model` for model controls. Given a specific `app.weavy.ai/flow/<id>` or `/tool/<id>` URL, inspect exposed inputs through `weave_get_tool_inputs`. A published tool's exposed inputs may omit internal configuration; state that limit. Do not start a render simply to learn the settings.

## Reference preparation

Use the full source clip as video input. Extracting only its opening frame discards the temporal reference. Connect replacement images as references and map each by its actual label; text labels do not upload files.

Character sheets can supply multiple views of one identity. They should not also determine the opening pose, scene composition, or action sequence unless explicitly intended. Avoid treating one view as inherently superior: use a reduced reference set as an experiment when conflicting expressions, poses, or costumes are a plausible cause.

The checked guidance recommends editing source clips under 20 seconds with 1–5 image references for stability; these are recommendations rather than hard capability limits. A 5–8 second continuous excerpt is a practical diagnostic choice, not a required model setting. Do not recut or change the user's intended duration as part of final delivery without authorization.

For an unresolved failure, compare the earliest point where the generated clip diverges from the source. Check whether it loses identity, changes a pose, shifts an interaction, changes pace, or invents camera work. Do not assume a visual defect came from a specific parameter without evidence.
