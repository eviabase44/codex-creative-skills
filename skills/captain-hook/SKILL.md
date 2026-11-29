---
name: captain-hook
description: Generate, curate and revise Base44 hooks against source evidence, the video's central promise and user-approved examples. Use for YouTube openings, hook batches, audits and hands-off hook generation. Reject weak candidates instead of padding a quota; return automation-ready output with explicit shortfalls. Not a full campaign or publishing workflow.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Captain Hook

Build openings that give a specific builder a reason to keep watching and a clear sense of what they can do. Curate for the user's demonstrated standard, not for a plausible explanation of why every candidate is good. The unit is the complete opening, but an attractive visual or a high self-assigned score cannot rescue weak words.

## Standing user rulings — October 26, 2026, latest examples take precedence

These apply on every use until the user explicitly changes them. Read [user-rulings.md](references/user-rulings.md) before writing or reviewing hooks, alongside the current Marketing OS canon.

- **No question hooks, ever.** Use blunt action and intent. This governs the hook copy, not necessary task-clarification questions.
- Write the **first line the person says to camera**. The latest supplied examples allow first-person intent, direct imperatives, declaratives and “Let’s build…” invitations. Use natural spoken action and intent; do not substitute vague usefulness statements or commands addressed to the product.
- New hooks have **seven words maximum**. Preserve later, explicitly approved longer wording as a narrow exception; do not silently shorten approved copy or extend the exception to new drafts.
- The latest branded examples include **Base44 in the hook** and supersede the earlier brand-neutral restriction. Include it naturally once in this mode. App/website/tool categories and a concrete build-type name are allowed. Honor a later explicit request for another branding mode.
- The earlier numbered calibration approves **1, 2, 3, 5 and 9** and rejects **4, 6, 7, 8 and 10** from the October 26 ruling. The later four branded models govern the current format. Exact wording and template handling are in [calibration.json](references/calibration.json). Rejected lines are not fallback options.

The earlier numbered rulings remain taste evidence. The newer four branded models in `user-rulings.md` govern the current format. Preserve their exact longer wording as anchors; new drafts still target the seven-word ceiling. Approval of wording does not verify a product claim or authorize media generation.

## Base44 writing rules — mandatory on every run

Resolve the **currently installed Base44 Marketing root from the session skill catalog**. Do not pin a cache version or reuse a stale canon snapshot when the live package is available. Read `references/writer-guidance.md` for the required files and rule precedence. Read the relevant writing genre before drafting; use the content-editor skill for review.

Apply the canon to the actual words:

- **Direct & sharp:** lead with a concrete action or outcome. Cut warm-ups and filler; short alone is not sharp.
- **Unfiltered & authentic:** use plain, human language and a meaningful build or intention. Contractions alone do not make generic copy human. Never invent a customer history, result, revenue or speed claim.
- **Bold & edgy:** let a true, specific idea carry the energy. No hype, inflated adjectives or manufactured urgency.
- **Builder owns the action:** assume a capable person with a standard. Lead with possibility, not deficiency, fear or reassurance. Preserve the user's permitted first-person and declarative forms; do not force second person onto every presenter hook.
- **Use canonical vocabulary:** build, website, go live, describe it and your own words. Read `word-swaps.json` and `banned-words.json`; do not rely on a remembered short list. Exact user-approved exceptions must be recorded, not silently generalized.
- **Write clean spoken English:** correct articles, ordinary contractions and natural rhythm. No questions under this user's rule, exclamation points, em dashes, slogan stacks, “not X but Y” framing or forced three-part cadence. Sentence case; American English by default.
- **Match the promised demonstration:** a specific app, conversion, publishing step or integration needs matching brief/footage/evidence. A type-substituted template is a scenario variant, not proof of a new creative mechanism or a production-ready app.

Run the installed plugin's **`scripts/brand_lint.py`** on clean hook copy before delivery, in addition to editorial review. Its `approved` result means **mechanical lint passed only**, not Base44 team approval or a creative acceptance rate. Review WARNs in context: a builder's customers are not automatically “builders.” Cite the rule by name when revising. Recheck changed copy after repairs.

For large libraries, record the four forms separately from distinct concepts and build scenarios. Select hooks against the actual intended build and next body beat; do not feed an unrelated app-type hook into a video merely to fill a count. Keep factual review, editorial selection, user approval and measured performance separate. Never translate an internal score or lint pass into “99% accurate” or “Base44-approved.”

## Sources and scope

Read [research.md](references/research.md) and [writer-guidance.md](references/writer-guidance.md) on first use. Always read [curation.md](references/curation.md) and [calibration.json](references/calibration.json) before generating or reviewing hooks. Read [opening-families.md](references/opening-families.md) when selecting directions. Use [delivery-and-review.md](references/delivery-and-review.md) for the output. For an automation or unattended run, also read [automation.md](references/automation.md) and validate the output with `scripts/validate_run.py`.

The author's October 2026 research informed this workflow. Private deck links, internal performance metrics and budget data are omitted from this public edition. The research notes retain transferable test hypotheses and evidence limits. If a task depends on current results, inspect the current user's authorized source material; image-based slides require visual inspection, not text extraction alone.

The user’s current brief and explicit choices take precedence. Base44's canonical voice rules govern wording; the deck supplies observations and test ideas. Competitor examples and older Base44 ads are reference material, not approved copy or verified product promises. Do not copy their lines.

This skill ends at a useful hook deliverable. Do not silently expand it into a full script, render paid generations, publish ads, send messages, sync team memory or change the Marketing OS plugin.

## Establish the brief

Read supplied briefs, scripts, visuals and earlier feedback before asking anything. Extract:

- The specific audience, their intended outcome and the one message this hook must carry
- Product/capability and supporting evidence, including what can actually be shown
- Placement, genre/speaker, opening duration and requested count
- Existing body or the next demonstration beat the opening must lead into
- Any fixed visual, sound, cast, language, aspect ratio or rejected direction

For an otherwise unspecified Base44 hook request, state these working defaults once: YouTube paid video, a five-second opening and three distinct options. These are workflow defaults, not findings that every ad should use them. Respect a supplied count, timing, copy-only request or different platform.

Choose genre from the speaker and purpose: brand identity, product demonstration, presenter experience or how-to. If an ambiguity changes the voice, ask one bundled question with other consequential gaps. Do not ask for details already present. A missing exact camera or music preference need not block ideation. A missing product truth, audience or testimonial source can; ask for the necessary fact or choose an evidence-supported route. Do not invent benefits to fill a blank brief.

Keep a compact internal claim ledger: claim, source, status and permitted wording. Separate verified product facts, authentic personal experience, supplied illustrative scenarios and creative assumptions. The research deck's media metrics are internal context, not customer proof. Avoid new numerical promises without evidence. Hypothetical characters may demonstrate a scenario; they must not pretend to be real successful customers.

Write a one-sentence promise for the WHOLE asset and identify its first body payoff. An incidental app or prop is not automatically the campaign message. Match a calibration profile by audience, message and genre, not by the Base44 name alone. Use the user's approved examples as quality anchors, not phrases to paraphrase. In unattended runs, do not silently assume a missing product fact or an unmatched taste profile; return a held result for that dependency.

## Generate distinct directions

1. State the builder outcome in plain language. Choose a concrete object, action, decision or result that makes that outcome visible.
2. Draft a private candidate pool using the curation procedure. Select families that express the main promise. **Straightforward**, **Bold & edgy** and **Mix** are optional labels, not quotas. An honest bold option is a sharper truth, not a louder promise.
3. Explore alternative mechanisms only when they improve relevance and the reason to watch. Two strong angles within one family are better than weak options across many families. The research supports experiments, not a requirement to include music-only, comedy, spectacle or a specific sound mix in every batch.
4. Pair the line with a first frame that already communicates something. For video, plan through the opening's end, usually five seconds. Prefer one readable action or location; additional cuts must add meaning. A product demo can reveal a useful outcome by seconds 1–2 when the source footage supports it.
5. Plan visual and spoken brand timing separately. The current branded models include Base44 naturally in the hook; preserve the chosen line and time it rather than adding another brand fragment. A legible visual brand cue remains a test-design default when compatible with the user's edit, not a requirement to change approved footage. Do not spend the opening on a detached logo bumper or make the company the actor in the payoff. A later explicit brand-neutral request overrides this mode.
6. Choose sound deliberately. Consider voice alone, music alone with readable text, or voice with music. The deck's dominant music-under-voice pattern is a control to test, not a required soundtrack. Use silence or real ambient sound only when it serves the concept; label that as a new creative proposal, not a measured deck finding.
7. Write the exact handoff into the supplied body. Each variant must meet the same factual promise and entry point when the body is fixed. Without a supplied body, provide one proposed next line or demonstration beat, labeled as proposed. Do not invent a full body.

For a large batch, remove exact duplicates and empty synonym changes, then rank the survivors. Match distinctness to the request: separate concepts need different meaningful angles; alternate first lines can vary the speaker's stance, directness or approved form while preserving the same promise and body. Do not reject those useful wording variants merely because their outcome is shared, or require a new app type to make them different. Label wording variants honestly. For a requested scenario library, group useful build-type substitutions and state their matching demo requirements; do not count them as independent concepts. Treat the requested count as a target, never permission to lower the bar. After bounded refinement, deliver the passing subset and state any shortfall. For a controlled test, keep the body and other specified variables fixed.

## Include video direction when requested or useful

For every video-direction deliverable, read and apply the user's installed `camera-language` and `eye-candy` skills. For characters, also read `ai-acting-director`; for photographic scenes, read `image-bible` and its style guide. Resolve them from the current skill catalog, normally `~/.codex/skills/<name>/SKILL.md`.

Carry the guidance into the actual opening plan, not a list of skill names:

- State shot size, angle, lens or perspective, one motivated camera move and light source/direction. For UI or graphic animation, specify framing and motion; do not force photographic lenses onto flat graphics.
- Give a technique a story purpose. A held frame is valid. For a cut, specify the outgoing and incoming action/frame so the join works; identify any effect assembled in the edit.
- For a presenter, name the listener, eyeline, purposeful action and observable change at the relevant cue. Preserve identity, light, screen direction and prop state into the body. Avoid generic “excited” performance directions.
- Default photographic scenes to warm, tactile editorial photography, directional natural light, believable materials, lived-in settings and relaxed purposeful people. Give women equal creative weight across roles in varied batches. Explicit cast, animation, UI, reference recreation and visual style prevail. Do not claim custom weights are loaded.
- Reuse supplied footage and assets. For relevant prototype demos, consult the user's `story-prototype-library` before proposing a new build; distinguish an illustrative prototype from the real product interface or evidence of an actual result.

Keep concept cards compact. Full prompts, continuity bibles and production shot lists belong in a requested production expansion. Writing a hook does not itself authorize generating media. Verify current model controls before promising engine-specific behavior.

## Deliver, review, finish

Use the requested format; otherwise use the compact card in [delivery-and-review.md](references/delivery-and-review.md). Include exact copy, timing, first frame, sound, Base44's first appearance/mention, body handoff and one sentence explaining the choice. Separate production notes from words that will appear in the ad.

Apply every curation gate before delivery. Review the exact words before reading their explanation; then check the complete opening against the sources and body. Read spoken copy aloud or estimate a natural delivery duration; label estimates. Rewrite crowded openings rather than relying on unnaturally fast speech. Never invent an audio read or an independent review that did not occur.

Recommend the strongest surviving candidate with a concrete reason and uncertainty. Complete the curation in one pass without stopping for approval halfway through a batch. Return fewer options when necessary; do not present rejected options as usable hooks. User-approved examples are not proof of future approval or ad performance. Never promise a 100% creative hit rate, factual omniscience or conversion success. Stop after the hook unit unless the user also requested the body.

For an audit, inspect the supplied creative and report observations separately from proposed fixes. Stills cannot establish sound or precise motion timing. For copy-only requests, return copy and brief rationales without visual plans. For a non-video placement, adapt to that channel's writer rules; do not force video timestamps into an email subject or static headline.

Example invocation: `$captain-hook Give me 6 five-second YouTube hook concepts for this brief. Keep the body fixed, explore different opening families and include one voice-only option.`
