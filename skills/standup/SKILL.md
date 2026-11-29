---
name: standup
description: Write and direct original stand-up comedy spots, stage monologues, and stand-up-style ads. Analyze reference videos for joke construction, cadence, performance, camera coverage, stage design, audience response, and sound; turn the findings into timed scripts and production-ready prompts. Also use for stand-up rewrites and production reviews.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Standup

Create an original joke that works aloud, then build a believable performance and event around it. The reusable unit is **expectation → turn → audience recognition → performer response**, not a comedian's identity or a copied routine.

This skill contains a researched 2026 YouTube reference set, a writing and performance method, production choices, and a generation handoff. It is an instruction library, not trained model weights or a promise that a joke will land.

## Choose the work

- **Write or rewrite:** Read [writing-and-performance.md](references/writing-and-performance.md). Deliver the usable script first; add only the direction the request needs.
- **Make a spot / storyboard / generation brief:** Also read [production.md](references/production.md) and [spot-template.md](references/spot-template.md). Include exact dialogue, a timing budget, performance, continuity, camera, edit, and sound.
- **Analyze a reference:** Read [research-2026.md](references/research-2026.md) for the evidence method and source examples. Inspect the supplied material and produce timestamped findings before proposing adaptations.
- **Find current top videos:** Refresh dates and metrics. The [source ledger](references/source-ledger.json) is a snapshot taken on October 15, 2026, not a live ranking.
- **Review a rendered spot:** Inspect its actual picture and, when available, audio. Separate writing, performance, continuity, editing, and rendering defects. Correct the smallest cause that explains the failure.

## Respect the brief

Extract the subject, audience, language, runtime, platform/aspect ratio, performer/persona, tone and boundaries, venue scale, brand/product facts, CTA, and target generator. Reuse existing context. Ask only for missing information that would substantially change the work; otherwise state a short assumption and draft.

For an otherwise open first draft, use a 30-second spot, one original fictional performer, one everyday frustration, a small believable club, and the user's language. Use 9:16 for a social spot, 16:9 for a full stage video. These are starting assumptions, not overrides. Do not silently make the subject Base44 or any other brand. If a brand is supplied, preserve its facts and use its available brand guidance where relevant.

Keep explicit scripts, casting, medium, visual references, and runtime authoritative. A deliberately broad act, animated stage, dark joke, or theatrical look should remain that way. Do not impose a confessional tone or slow naturalism on every performer.

## Build the joke before the coverage

1. State the **truth** the audience recognizes, the performer's **specific opinion**, and the **mismatch** that makes it funny. A topic alone is not a premise.
2. Choose one main mechanism: reversal, literalization, escalating consequences, false reassurance, status flip, character act-out, analogy, or callback. Use the mechanism library in the writing reference.
3. Make the setup plant the audience's likely assumption. Put the smallest phrase that changes that assumption near the end. Remove explanation after the reveal unless it produces a new joke.
4. Extend through tags that add a new consequence, image, or status change. Rephrasing the punchline is not a tag. A callback must make an earlier detail mean something new.
5. Give the performer something to accomplish with the audience: win agreement, defend an embarrassing choice, recruit a witness, or expose a contradiction. Avoid generic presenter energy.
6. Read the words aloud, or create an available scratch read when authorized. Budget speech, meaningful silence, act-outs, laughs, transitions, and any CTA. If it cannot fit, cut material before accelerating everything.

For an open ideation request, a few distinct premises can help. For a request to make a spot, choose the strongest premise and carry it through to a complete draft; do not stop at options or a plan.

## Direct observable behavior

Use **trigger → interpretation → attempt → visible consequence**. Translate intent into a few camera-readable choices: an eyeline target, a hand action, a change of posture, a stress word, a breath, or a delayed response. Tie them to dialogue rather than promising frame-perfect model performance.

Mark script beats with only the useful labels: `[SETUP]`, `[TURN]`, `[PUNCH]`, `[TAG]`, `[ACT-OUT]`, `[HOLD]`, `[CALLBACK]`. Do not add a pause before every punchline. Let syntax, stress, or an ordinary continuous delivery carry some reveals. Let laughter start after the audience has enough information; allow recognition laughs earlier when the mechanism actually warrants them.

Track the mic hand, mic-to-mouth relationship, free hand, stool, stand, bottle, body orientation, audience target, and starting/ending performance state. An angle change must not reset the joke or change the performer's anatomy.

## Apply the user's direction system

For any video prompt, shot list, storyboard, or direction revision, read and apply these installed skills when available:

- `~/.codex/skills/camera-language/SKILL.md`: explicit shot size, angle, lens, movement, light, and continuity.
- `~/.codex/skills/eye-candy/SKILL.md`: a story reason for every technique and designed joins. For credible stand-up, a held performance frame and straight cuts may use the entire visual grammar; flashy effects are optional.
- `~/.codex/skills/ai-acting-director/SKILL.md`: observable character performance, listener geography, and reactions after their causes.
- `~/.codex/skills/image-bible/SKILL.md`: the approved photographic default. Adapt warm tactile materials and plausible directional light to a real stage; do not replace a night theatre with daylight or erase an explicit reference palette. Give women equal creative weight in all performer roles and treatments.

If these local dependencies are unavailable, disclose that briefly and use the integrated principles here. Do not claim to have loaded them. Do not claim that Image Bible weights are active; its prompt direction does not establish model compatibility.

## Evidence and originality

The 2026 source collection is a reach-led shortlist with two smaller craft comparisons. It is English/Hindi weighted and is not an exhaustive worldwide leaderboard. Separate full specials, extended sets, clips, compilations, and reuploads. A 2026 upload does not prove a 2026 recording. Views indicate distribution, not causal proof that a technique is funny.

For a new analysis, label claims as **observed picture**, **caption-supported**, **auditioned audio**, **published metadata/credit**, **inference**, or **proposed direction**. Stills cannot establish delivery, a transcript cannot establish intonation, and caption gaps are not measured silences. Do not infer exact lenses, lighting ratios, microphone models, EQ, loudness, laugh duration, or speech rate from appearance alone. Do not turn absent evidence into a source-specific claim.

Learn portable mechanisms. Invent new situations, point of view, phrasing, character business, and payoff. Do not swap nouns into a source comedian's distinctive premise/punch/tag sequence. Keep reference notes brief and paraphrased; link to originals rather than packaging their full transcripts or footage. Use a fictional voice/persona by default, not a named comic's vocal clone or catchphrases. If the user requests a specific stylistic reference, translate it into concrete craft attributes while keeping the writing original.

## Deliver a usable result

Scale the output to the request. A complete spot normally contains:

1. The original script, with dialogue separated from stage directions.
2. A compact beat table showing elapsed time, joke function, delivery, visible action, and audience space. Timings are rehearsal/edit targets.
3. A continuity bible and shot/cut map: size, angle, movement, intended lens, duration, and why the cut serves the joke.
4. Venue/look, wardrobe/props, sound brief, and caption treatment.
5. Engine-agnostic shot prompts, or verified current settings for the named engine; identify anything finished in the edit.
6. A short QA result: runtime math, comprehension, originality, performance causality, continuity, and whether the punchline survives without artificial laughter.

A script-only request does not need the whole production package. A user asking for actual generation should be routed into the available media workflow; writing prompts alone is not a rendered video. Verify current tool capabilities before promising synchronized dialogue, multi-shot generation, reference identity controls, exact duration, or audio stems.

Before delivery, remove hidden dependencies on references the audience has not seen. Ensure captions and cutaways do not reveal the answer early. For branded work, give the joke its payoff before an unrelated CTA; if the product is part of the joke, its role and factual claim must be understandable and supported.
