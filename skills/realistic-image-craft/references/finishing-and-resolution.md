# Finishing and resolution

The video's finishing examples concern historical scans and instant film. The resolution safeguards here are additional guidance; the video does not validate a complete high-resolution delivery pipeline.

## Preserve the approved image

Keep a source master and versioned outputs. Use reversible layers, masks and Smart Filters when an authorized editor supports them. Ordinary image edits here use the built-in image tool; Photoshop recipes apply when the user selects Photoshop or an equivalent editor. Do not substitute Python transformations for an image edit. The bundled helper only reads files.

Correct anatomy, geometry, lettering, shadows and composites before finishing. For a new scene, pass the real-reference protocol's originality gate first: finishing cannot make a copied composition original. Grain cannot repair a floating object. Avoid successive generative edits that gradually change approved identity or product geometry. Keep real photographic inputs attached on generative refinements; an ordinary technical resize requires no new generation.

## Optional branches

**Clean contemporary photography:** Preserve natural material detail, tonal variation and focus. Adjust visible defects; do not mandate grain, light leaks, double edges, damage or global blur.

**Historical scan:** The tutorial suggests a slightly offset duplicate at roughly 20% opacity for scanner echo and a soft light streak with Linear Dodge blending at reduced opacity. Treat these as experiments for a matching brief, not global presets. Avoid conspicuous doubled edges and obscured subjects; retain a clean master.

The Dust & Scratches dialog at about 12:02 shows **Radius 2 pixels; Threshold 40 levels**, not percentages. This filter smooths pixel differences; it does not add scratches. [Adobe's documentation](https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/apply-the-dust-and-scratches-filter.html) supports small radii, previewing texture retention and localized masks. Skip it when it removes needed detail. Actual film damage requires an appropriate texture asset or specified image edit.

**Instant film:** The tutorial duplicates a layer, applies **0.8-pixel Gaussian Blur**, hides it with a black mask and paints white to reveal local blur. White reveals the blurred duplicate, not the original beneath. The demonstrated image is roughly **800 × 1024**; this is not a universal 4K preset. Tune at working resolution and preserve meaningful detail and depth transitions.

A film overlay can use Screen blending at restrained opacity. Mask the photographic area when paper borders should stay clean. Avoid repetitive damage and excessive leaks. Use texture assets whose permitted use covers the task.

## Pixel-size plan

Record input dimensions, target dimensions and crop. Preserve aspect ratio unless reframing is requested. For print, calculate pixels from physical size and the printer's required pixel density; a DPI-tag change alone is insufficient.

- **Native generation:** Use supported size controls and measure the output. Prompt adjectives do not set dimensions.
- **Generative upscale:** May synthesize useful detail or corrupt faces/text/patterns. Use conservative controls and inspect against the approved image.
- **Ordinary resampling:** Enlarges the grid without recovering genuine missing detail. Label it resampled.

Prefer one controlled enlargement. Avoid repeated scaling and heavy grain before an upscaler that may reinterpret it. Evaluate final-size grain/sharpening after enlargement at both display scale and 100%. Changing a file to PNG does not improve source detail or dynamic range.

## Acceptance checks

1. Verify displayed width/height, aspect ratio and EXIF orientation. The helper handles orientation that swaps width and height.
2. Compare the approved pre-enlargement image/final at matched display size for identity, composition, colors, product details and text. Separately compare the final against every real inspiration photo for unintended close copying; do not confuse these two review goals.
3. Inspect at 100% for halos, waxy/gritty skin, repeated texture, invented details, inconsistent grain and excess sharpening.
4. Confirm format, transparency and profile requirements. Profile presence alone does not verify color accuracy.
5. Record source → edit → enlargement → finish and actual tools/settings. Metadata alone cannot establish native-versus-upscaled origin.

Delivery record:

```text
Target: [pixel dimensions and crop]
Source: [measured dimensions and ID]
Method: [native generation / named generative upscale / ordinary resampling]
Final: [measured dimensions, format, bytes, SHA-256]
Visual review: [specific passes and remaining defects]
References and exact prompt: [record]
Drive file: [verified link and access]
```

Passing dimensions without fidelity is insufficient. A plausible small image is not a verified high-resolution deliverable.
