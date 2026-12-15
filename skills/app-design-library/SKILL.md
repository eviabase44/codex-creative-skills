---
name: app-design-library
description: Build editable, story-led app prototypes from the user's saved Cosmos App Design Library. Use when the user says "App design library", "App deisgn library" (case-insensitive), asks to use the saved app-design references, or continues this library's prototypes. Reconstruct one inspected source composition per screen, adapt palette and imagery to the story, create distinct task-appropriate clickthroughs, add Lenis and GSAP motion, and show exact references beside results.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# App Design Library

Turn the user's story into a working app prototype with traceable references. Current explicit instructions override these defaults. "App deisgn library" is an intentional invocation alias.

## 1. Read the story and define the task

Extract the intended user, situation/trigger, job to accomplish, key decisions, and successful outcome. Translate these into home priorities and a short sequence of actual screens, actions and retained state. Preserve the requested platform, scope and fidelity; a homescreen-only brief is not permission to build an entire product.

For each new app, write a compact story-to-flow brief outside the app UI. Let the story determine navigation and interactions before choosing reusable components. Do not force new apps into the baseball, flight or cookbook examples. Ask only for missing information that materially prevents the build; otherwise proceed with clear assumptions.

A request to save this workflow does not itself supply a new app story.

## 2. Retrieve and inspect matching references

Read [library-access.md](references/library-access.md) for how to supply an authorized library or a single source. Retrieve only needed indexes and selected references. Reuse this library rather than restarting collection.

Search by product job, then screen pattern and visual treatment. Start with detailed design anchors; context-only and text-derived tags are retrieval hints, not proof of design suitability. Inspect the actual selected image at useful resolution before coding. A thumbnail or collection title is insufficient for precise reconstruction.

Choose one source composition per source-derived screen. For a multi-screen board, choose and save the exact screen crop. Record the source ID/link, full image, exact input/crop, dimensions and crop rectangle. Show the selected reference as part of the build; this is not an approval gate.

Do not blend several compositions by default. A suitable structure from another context can be adapted, but its content must change to the new story.

## 3. Reconstruct in code and change context

Use editable HTML/CSS/JavaScript or an appropriate code framework, with real interactive controls. Reconstruct the reference's layout, hierarchy, typography treatment, spacing, component geometry, masks, image placement/scale and layer order.

Deliberately replace the palette and image subjects—people, objects, photos and illustrations—to fit the new app. Preserve composition while making content relevant. Keep readable contrast and clear interactive states. Never retain an unrelated model or object just to match source pixels.

Use image generation only for needed assets or explicit image requests. For new photographic assets, read and apply `~/.codex/skills/image-bible/SKILL.md`; preserve requested subjects and source slot geometry. For a raster Copycat request, read the available Image Copycat skill and use its supported edit route. Source-to-code reconstruction is explicitly authorized and does not require a raster-edit backend.

Label the result "source-to-code reconstruction." Do not claim original fonts, native-source editing, strict raster Copycat execution or pixel-identical fidelity without evidence. Document substitutions and unresolved fidelity differences outside the app.

## 4. Build clickthroughs that fit this app

Choose screens, controls, navigation and transitions from the story's task. Cosmetic changes to one shared bottom-sheet/list flow do not make distinct apps. Shared accessibility, state and motion utilities are fine.

Examples, not templates:
- A collectible app may use a binder, card inspection and front/back flipping.
- A flight app may use sortable comparisons, inline fare expansion and a shortlist.
- A cookbook may use ingredient checklists, recipe pages and guided cooking steps.

Design a different product around its own actions and decisions. Implement meaningful outcomes for visible primary controls, including back/close/cancel behavior and state retention. Clearly indicate mock data where needed; do not imply real booking, purchase or account changes.

Keep the source-derived homescreen structure. Label custom follow-on views as custom extensions in review material. When the brief requires a reference-derived follow-on screen, inspect and record a separate source composition for that screen.

## 5. Add purposeful motion

Use GSAP for UI choreography in each prototype and Lenis on appropriate smooth-scroll surfaces. Do not force smooth scrolling onto fixed, short or touch-native surfaces where it impairs use.

Design entrances, navigation, state changes, expanded content, panels/dialogs and press/confirmation feedback where relevant. Choose motion that explains this app's task; do not reuse one transition indiscriminately. Preserve the reference's resting geometry.

Use consistent durations/easing, restrained stagger and interruptible transitions. Keep controls responsive and avoid decorative continuous loops. Respect `prefers-reduced-motion`, natural touch scrolling, keyboard navigation and focus restoration. Clean up listeners, Lenis instances and animation timelines when views unmount.

Pin dependencies, record versions/licenses and bundle libraries for portable/offline deliverables. The prior test used GSAP 3.13.0 and Lenis 1.3.17; this is a historical baseline, not a claim about current versions. Verify official documentation and compatibility when implementing or choosing versions.

## 6. Verify the actual result

Compare each rendered source-derived screen beside its exact selected reference at a comparable viewport/crop. Check layout, typography treatment, spacing, geometry, masks and image placement separately from deliberate palette/subject changes. Fix visible unexplained divergence; do not call an unverified or divergent result an identical copy.

Exercise the story's primary journey, back navigation, cancellation and retained state. Check keyboard/focus behavior, target mobile or desktop sizes, animated and reduced-motion modes, and the portable build if promised. Report actual checks and material limitations; browser emulation does not establish native-device verification.

When building several apps, compare task sequences and interaction patterns. Confirm they differ in behavior, not merely colors, text or content.

## 7. Deliver references, working code and continuity

For every generated screen, show its exact source beside the result with full-image access. Include source ID/link, reference role, carried-over layout/type/component decisions, palette and imagery substitutions, and whether follow-on screens are referenced or custom. Keep implementation notes out of product UI.

Preserve a compact build record containing:
- The user's story/brief, assumptions, scope and story-to-flow mapping.
- Selected source IDs/URLs, exact input files/crops, dimensions and hashes.
- Context changes, exact generation prompts/inputs when used, and editable source.
- Dependency versions/licenses, verification results and remaining limitations.

Deliver a runnable clickthrough and editable code. Save completed files in the appropriate existing Drive project folder; keep library/source archives restricted and retrieve only needed assets. Follow the user's current sharing preference for intended finished deliverables without sharing the entire private archive. Save a concise continuation summary with decisions, status and Drive links in Chat archives.

Do not treat this skill as blanket permission to publish, spend Base44 credits, extract credentials or send messages. Continue within the current user's authorized scope.

## PromptCapture handoff when the app appears in a video

When the video includes prompting, a build sequence or an app reveal, read and use `~/.codex/skills/promptcapture/SKILL.md`. Treat the required app states as part of this prototype's scope before coding, not an asset request deferred until editing.

- Build one story-specific working prototype for both the film walkthrough and PromptCapture. Use the same story ID, app name, source-derived design and retained task state throughout.
- Supply actual desktop `chrome`, `layout` and `complete` states, plus a native portrait `mobileComplete` state, when those modules are used. Do not stretch a desktop capture into mobile or substitute another story's app.
- Bind the prototype and exact capture paths in PromptCapture's `story-app/manifest.json` and brief with `builder: "app-design-library"`.
- Include initial, action and result states needed by the spoken story. The reveal must be the same tested app used in the walkthrough. Label custom follow-on screens and retain the selected source/crop beside the result.
- Verify each used PromptCapture module for readable UI, accurate story/app binding, full-frame mobile ending and actual build/preloader movement. A static screenshot or a successful export alone does not establish the required interaction.
- Record the output paths, dimensions, state represented and verification in the app build record. The PromptCapture sequence is a recreated demonstration, not evidence of real generation speed.
