# Prompt patterns

Original templates derived from the tutorial's methods and the user's 2026-12-08 correction. Read real-reference-protocol.md first. Real photos must be attached; text analysis is supplemental. Preserve edit invariants only when the user has requested preservation.

## New photograph

```text
Create a [medium/intended use] photograph of [subject] doing [observable action].
Scene: [specific place, materials, plausible scale and story objects].
Original composition: [independently designed crop, camera position/distance, subject placement and depth layers; materially distinct from every reference].
Light: [source/direction], [softness], [falloff/bounce], [shadow/highlight behavior].
Optics: [field of view], focused on [plane], with [plausible depth of field].
Texture: [subject-specific visible detail], with [motivated imperfections only].
Finish: [clean digital / phone / flash / specified film or scan].
Image 1: [real photo ID/source], evidence for [light/exposure only]; do not transfer [identity/pose/composition/setting].
Image 2: [real photo ID/source from a different shoot], evidence for [material/contact/scale only]; do not transfer [its distinctive visual arrangement].
Additional inputs: [actual base or generated continuity frame, clearly distinguished from real photographs].
Independent design: [new character/wardrobe, motivated action, camera geometry, setting and prop relationships].
Preserve: [only user-specified subject/identity/product constraints and approved scene continuity].
Avoid: [few relevant defects].
Output intent: [crop/dimensions; use only supported tool controls separately].
```

Prefer a described grip/contact point to “perfect hands,” and a light source with a shadow direction to “cinematic lighting.” Do not add actors or a workshop setting because they appear in an example.

## Extract photographic principles, not a scene template

```text
Identify the visible light direction, shadow density, reflections, focus falloff,
material response and plausible contact. Separate observation from camera inference.
Also list its recognizable identity, pose, framing and object arrangement as
features NOT to reproduce. Use only [bounded photographic principles] in the
independently designed scene [original design]. The actual real photograph will
be attached in the stated role. Do not retain its whole composition or invent
capture metadata/provenance.
```

Only a specific current recreation/preservation request permits retaining that source's specified composition or identity. Mood/style similarity does not. Multiple sources do not prove originality: visually compare the output against each one before delivery.

## Correct a close copy

```text
The last generated candidate is rejected because it repeats [observed source
pose / silhouette / camera geometry / prop arrangement]. Do not use that candidate
as the scene template. Create a fresh composition from this independent design:
[new coherent camera position, subject/action and spatial arrangement].
The attached real photographs supply only [specific lighting/material evidence].
Preserve the user's [brief constraints], not the source's distinctive arrangement.
```

After generation, compare every source against the new candidate. Save that review; do not claim the prompt itself proves visual independence.

## Targeted replacement

```text
Image 1 is the base photograph. Image 2 is the replacement object's appearance reference.
Change only [object/region] into [replacement].
Preserve [identity, pose, crop, architecture, light, other objects/text].
Use [location, scale, orientation, contact points].
Match perspective, [observed light direction], contact shadows, occlusion,
reflections, focus and grain. Keep [supplied lettering/geometry] faithful to Image 2.
Do not introduce additional changes outside the requested region.
```

Inspect lettering and preserved regions in the result. If fidelity fails, disclose it and choose a supported correction within scope.

## Reduce synthetic appearance

```text
Conservatively edit this image. Preserve identity, facial proportions, expression,
pose, wardrobe, camera position, crop, background geometry and light direction.
Correct these observed defects: [specific waxiness, reflection, texture or halo].
Restore [appropriate local texture/shading] without uniform pore sharpening or
beauty retouching. Retain the medium, intentional softness and natural variation.
```

Avoid requesting every realism effect. Clean product images do not need scan damage. A high-resolution historical image need not have newly invented crisp facial details.

## Conservative enlargement handoff

```text
Enlarge the approved source to [pixel target], preserving crop, identity, geometry,
lettering, colors and focus distribution. Use the least reconstructive supported
setting that achieves a useful result. Avoid invented jewelry, altered eyes/teeth,
rewritten text, newly sharp backgrounds, false surface patterns and beauty retouching.
Keep the original and compare critical details before accepting the enlargement.
```

This states intent, not guaranteed upscaler controls. Measure and label the actual result.
