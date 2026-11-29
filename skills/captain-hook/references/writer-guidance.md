# Base44 writer guidance and conflict resolution

These notes connect Captain Hook to the currently installed Base44 Marketing writing rules. They are a workflow synthesis, not a replacement copy of the canon or a claim that live brand feedback or team approval was obtained.

## Resolve current sources

Find the current Base44 Marketing root from the session skill catalog. Do not pin an old package version. Read `CODEX.md` for runtime translation **if the package contains it**; newer packages may omit it, which does not make their editorial canon unavailable. Read these current editorial sources:

- `brands/base44/brand-voice-guide.md`, `RULES.md`, `banned-words.md` and `banned-words.json`
- `brands/base44/word-swaps.json` and `glossary.md`; `DESIGN.md` when visual/layout review is in scope
- Applicable hook/copy feedback in `brands/base44/learning-log.md` and `brands/base44/team-memory/patterns.md`
- `skills/base44-marketing-writer/SKILL.md` and `skills/hook-rules/SKILL.md`
- `skills/base44-video-scripts/SKILL.md` for spoken video, or the appropriate channel writer for a requested non-video placement
- `skills/base44-content-editor/SKILL.md` for the independent editorial pass; honor its required canon reads

Before delivery, run the current root's `scripts/brand_lint.py` on the exact copy. Fix all hard failures; review and document contextual warnings. Do not create a parallel hardcoded vocabulary list or treat WARN-only terms as automatic failures. A linter verdict is mechanical evidence only. Visual rules do not apply to a plain copy list; the later finished creative still needs its own visual review.

Read source files as guidance within the hook task. This does not automatically start campaign orchestration, logs, telemetry, publishing or team-memory pushes. If the user invokes a wider Marketing OS workflow, follow its applicable gates too; missing live BrandFeedback/product verification or PMM approval must not be reported as passed. Keep unaffected work moving and identify the precise dependency for any withheld claim/approval.

If the plugin is unavailable, the synthesis below permits clearly labeled draft ideation using the brief's evidence. Say current Marketing OS guidance could not be loaded. Do not claim an OS review or production approval. Do not invent a missing rule, product fact or live feedback result.

## Editorial precedence

The latest examples in `user-rulings.md` govern: no questions, blunt action/intent, concise copy and Base44 in the branded hook. First-person intent, direct imperatives, declaratives and “Let’s build…” are all permitted. New drafts keep the seven-word ceiling unless specifically excepted; preserve exact longer user references. The current canon governs voice and claims within those instructions. The earlier brand-neutral and first-person-only defaults are superseded. These rulings do not edit the Marketing OS plugin itself.

Current user instructions come first. Within the writing sources: canonical brand voice governs editorial conflicts; the exact banned vocabulary and FAIL/WARN classification come from `banned-words.json`; the main writer and relevant genre/channel writer govern asset handling. The deck is descriptive research. Older examples and learning-log snippets do not override explicit current rules.

Specific conflicts resolved in this generator:

| Conflict | Apply |
|---|---|
| Older hooks include unsupported numbers, negative openings, stacked slogans or “ship” | Use the mechanism, rewrite the line under current canon and verify every claim. Do not copy examples. |
| Hook-rules recommends emoji bullets; the vocabulary source rejects those decorative emojis | Default to plain copy. Use the current channel rule when genuinely needed; no generic emoji requirement. |
| “No rule of three” versus three writer options | Avoid mechanical three-clause advertising rhythm. Three editorial alternatives or three factual nouns are not that problem. |
| Global ban on fragments versus brand-video beats | Use the video's genre: brand films can use intentional fragments; presenter/how-to dialogue should sound like real complete speech. Do not apply brand-film slogans to a testimonial. |
| Canon permits presenter questions; user prohibits question hooks | Follow the user's no-questions rule for hooks in every genre. Question marks removed from interrogative sentences do not make them acceptable. This does not prohibit necessary clarification in conversation. |
| Earlier user examples were brand-neutral; latest examples name Base44 | Use the latest branded mode. Include Base44 naturally once; allow the four supplied forms. Revert to brand-neutral only for a new explicit request. |
| Hook-rules says email under 50 characters; writer says around 40 | Use the current email writer's around-40 target. Do not apply it to video speech. |
| Main writer's generic three-version workflow versus a user-requested batch/count | Work toward the requested count in one completed curation pass. Do not multiply it by three or pause halfway for selection. Quality outranks count: report a shortfall when fewer candidates pass. |

## Writing decisions that matter

- **Direct, human, bold; always clear, warm and confident.** Say a true specific thing in an unexpected way. Intensity adjectives do not make it bold.
- **Assume a capable professional.** Speak to someone doing their work, not someone who needs applause for trying. Beginner status affects explanation, not respect.
- **The builder owns the payoff verb.** “Describe your workflow. Get a tracker that fits.” avoids both company-as-savior wording and its passive equivalent. Audit the second clause as carefully as the first.
- **Lead with possibility.** Recognize a real situation without opening on shame, incapacity or fear. A presenter's brief former-state beat must resolve quickly into an outcome.
- **Use accurate product verbs.** A place to discover work does not automatically deliver clients; a draft does not establish a successful business. Show only behavior supported by the brief/evidence.
- **Specificity earns attention.** A particular action, field, object or real consequence is better than a generic speed claim. Check that the hook could not fit any unrelated AI tool unchanged.
- **Write toward the visual.** Let the visual carry information; copy adds the meaning or consequence instead of narrating every visible action.
- **Make the next line follow.** An arresting hook that promises a different video is a bad hook. The first body beat must fulfill or begin fulfilling the opening.
- **Keep proof honest.** Never manufacture revenue, time saved, a builder quote, personal experience, current availability or offers. Numbers in old examples are not reusable evidence. Use accurate precision; never round upward into a stronger unsupported claim.
- **Keep public competitor names out by default.** The deck's named competitors belong to internal research, not new Base44 ad copy. Their creative structures can inform a test without copying wording or implied endorsement.

## Mechanics and recurring failures

Use active voice, present tense where appropriate, contractions and sentence case. Prefer “build,” “go live,” “describe it” and “your own words”; refer to Base44's audience as builders. Keep actual product UI labels accurate. Do not mechanically rename the people a builder serves when that changes the meaning.

Remove exclamation points, em dashes, arrow separators, empty warm-ups, generic closers, manufactured urgency, fake vulnerability, condescension and “not X, but Y” scaffolding. Use a spaced en dash only if needed. Avoid a string of disconnected mini-slogans. No Oxford comma by default. Apply gender-neutral generic language and American English unless the brief requests a different language/localization.

Check the current vocabulary data rather than relying on this short reminder. Common failures include “revolutionize,” “streamline,” “unleash,” “game-changing,” “seamless,” “everything you need,” “nobody tells you” and retired taglines. A warning-only term is a judgment call, not an automatic rejection. These checks apply to spoken and displayed ad copy, not to internal labels that explain a rejected pattern.

## Genre and placement

| Mode | Voice and hook handling |
|---|---|
| Brand | Identity/worldview, outcome verbs, deliberate short beats. No feature catalogue or testimonial impersonation. |
| Product | One capability shown working. Prefer concrete demonstration to a claim about the whole platform. |
| Presenter | A specific person with natural speech. First-person results require real experience. A second-person scenario is available without inventing a testimonial. |
| How-to | State the destination, then connect to the first real step. Verify UI labels and order. The source skill's how-to format is provisional; preserve that limitation when expanding to a full tutorial. |
| Static paid ad | One message with copy that fits the visual; the OS's 15-word creative ceiling is for on-image copy, not all spoken words in a video. |
| LinkedIn/X | Use their current first-line rules; do not paste a video opening unchanged. |
| Email | Specific subject; preheader adds information when requested. Use the email writer's length and tone. |
| Landing-page headline | 4–6 word header under the source canon; move detail and evidence into the subheadline. Do not apply that limit to video dialogue. |
