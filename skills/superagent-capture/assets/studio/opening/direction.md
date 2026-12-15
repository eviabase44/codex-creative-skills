# Opening preview direction and provenance

Status: user approved on 2026-12-11; installed reusable opening.

Visual thesis: the blue mascot carries the viewer from a personal request to the preparation state through one graphic match zoom. Restraint budget: one signature move, one match-cut grammar, no decorative effects or added sound.

Continuity: front-on 2D UI; no perspective tilt or optical lens simulation. Preserve the reference's light neutral background, original artwork and screen order. The mascot remains horizontally centered; its vertical center moves from approximately 748 px to 850 px in the 1080 × 1920 output. The zoom moves from the fitted 140.6 px mascot to approximately 259 px. Source preparation uses a 2.7× uniform crop with the mascot centered at (540, 850). The original source changes two eyes into the preparation symbol's central opening; original source texture and softness remain visible. No pixel-identical join is claimed.

| Shot | Framing / movement | Duration | Join / reason |
|---|---|---|---|
| 1 | Front-on full phone UI, locked | 3.667s | Complete the task request before submission |
| 2 | Submit feedback, then 12-frame zoom | 0.667s | Match mascot position/scale to connect request and preparation |
| 3 | Preparation close-up, locked crop | 1.667s | Original 25-frame motion, then 15-frame reading hold |

This is an edit built in code, not an AI video-generation prompt. GSAP 3.13.0 supplies the deterministic ease and review motion; Lenis 1.3.17 handles the review page's scroll only. Dependencies and their license files are bundled. Reduced-motion preview omits the zoom and uses a direct state cut; no perspective motion, flashes or audio.

## Exact inputs

- **S1** Supply your own 1206 × 2622 welcome screen in the project copy. Check for names, notifications and account details before sharing any export.
- **S2:** https://www.youtube.com/watch?v=nzx7rbeZqMQ — canonical cached source SHA-256 `6dab0ad27e760d03b15f8e83cd9710868a59743dd6ec21f2fbc0889b32490324`, 960 × 540 / 24 fps. `assets/preparing/0051.png` through `0075.png` map to absolute source frames 469–493 inclusive. All selected frames retain their order and timing. Source preparation phase, crop and final hold are documented separately.
- **C1:** Canonical PromptCapture's `baseMark()` vector path and **Base 1** label/chevron treatment. This is a bounded component transfer, not a second layout reference or a blend of two app compositions.
- **Story A:** Camille, event producer; “Turn my event notes into a load-in plan with owners and times.”
- **Story B:** Miles, store manager; “Check order 1048 and draft a reply with pickup details.”

Source palette is retained because both screens depict the same Superagent product. Context changes are limited to the person and task; no unrelated people or imagery are introduced. Replaced text uses bundled Geist; exact source font identity is unverified. The film's source resolution remains 960 × 540; enlargement cannot add original detail.

## Exact implementation brief

“Start every story's Superagent product flow with the supplied welcome screen. Change its greeting and request for that story. Use PromptCapture's black functional model mark, Base 1 label and chevron. Show a mobile submit tap, clear surrounding UI, then match-cut zoom on the blue mascot into the original Preparing your superagent animation. Preserve subsequent story context and the silent ending. Prepare a reviewable preview; do not update the installed skill until the user approves.”

## Technique references

Check the match between the supplied opening and the first preparation frame.

## Reopen

Serve this folder locally with Python's HTTP server and open `index.html`. Use the story selector or edit the name/prompt, scrub, replay, or save the exact brief. Run `node scripts/render.cjs` to render both provided six-second previews; Chrome, Playwright and FFmpeg are required. The reference opening and source animation frames are bundled for offline use. This package makes no live Superagent request.

The empty top/bottom source-crop edges are feathered over 36 output pixels to avoid a visible landscape-frame boundary. Mascot and preparation text retain the original source pixels.
