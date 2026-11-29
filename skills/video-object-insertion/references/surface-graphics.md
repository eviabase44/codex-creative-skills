# Flat and curved surface graphics

## Flat surface

Use a planar tracker in a verified available tool (for example Blender plane tracking or Mocha in After Effects). Confirm that the chosen installed edition supports the needed operation. A flat graphic fixed to the screen is not a surface insertion.

Track a textured region on the same physical plane, excluding moving people, cast shadows that move independently, reflections, and different-depth features. Stabilize/undistort only when needed and retain the inverse transform. Define the destination surface once on the reference frame; use a tracked surface/homography for subsequent frames. Track forward and backward from a clear reference. Corner order and coordinate origin must stay consistent across exports. Never linearly interpolate four corners through a lost track and call it recovered motion.

For painted marks, preserve surface texture and broad illumination through the artwork; a multiply blend alone does not work for arbitrary colors or white logos. For a sticker, add only the thickness/edge treatment the shot can resolve. Raised lettering needs geometry/contact shading where visible. A screen graphic may be emissive and should follow the display's black level, viewing angle, reflections, exposure and blur. Keep the logo artwork unchanged before the physically motivated warp and shading.

Build foreground occlusion masks independently of the surface track. Feather according to actual focus/motion softness. Check edge chatter and partial transparency, especially fingers, hair, glass and motion blur. Redistort the result consistently, match focus and movement blur, and restore plate grain at the correct stage. Preserve the plate's color management and original audio.

## Rigid curved surface

A four-corner warp describes a plane. It cannot reliably wrap a logo around a turning bottle or sphere.

Fit a cylinder, sphere, or supplied mesh to the object's silhouette and perspective. Resolve whether the object moves, the camera moves, or both. A stationary scene camera solve does not track a rotating bottle. Use rigid object tracking or an explicit pose animation validated against silhouette/features. Fit in multiple separated frames; one plausible frame can hide the wrong depth, radius, or orientation.

Map the exact artwork in the object's UV space or with a decal projection attached to the object's local coordinates. Check logo scale, aspect and seam position. It must rotate out of sight at the correct tangent and return at the same physical location. Projection alone needs a visibility/backface treatment to avoid showing on both sides or through the object. A raised decal may need a small geometric offset to avoid z-fighting; paint usually modifies the surface material instead.

Retain existing object highlights/reflections where a printed label would not change them; estimate how roughness or coating changes them if it would. Prevent double shading when layering a newly lit proxy over already-lit footage. For full replacement, match silhouette, shading, reflections, hand contact and occlusion across the interval.

## Deforming surfaces

Fabric, skin and flexing packaging require a deformation/mesh track or a tracked deformable proxy. A rigid cylinder fit is insufficient. Verify access to an appropriate tool before choosing it. Mocha Pro PowerMesh is one documented option; do not assume it is included with Mocha AE. Use its warp and occlusion controls only after confirming the available edition and workflow. For a short easy shot, carefully keyed mesh animation can be a disclosed approximation. Inspect folds, disappearing regions and re-entry rather than stretching across occluded gaps.

## Checkpoints

Review the source/insert side by side, plus a diagnostic surface grid, at the start, middle, end, sharpest perspective angle, fastest movement and every significant occlusion. A grid can remain aligned while surface shading fails; check both geometry and appearance. Play the full inserted interval when possible. Keep sampled-frame and motion-review claims separate.

Primary references, checked 2026-10-07; verify installed-version details when executing:

- [Blender motion tracking manual](https://docs.blender.org/manual/en/latest/movie_clip/tracking/index.html)
- [Adobe camera tracking](https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/3d-camera-tracker-effect/tracking-3d-camera-movement.html)
- [Boris FX PowerMesh warp workflow](https://cdn.borisfx.com/borisfx/Documentation/silhouette-2022.5/Silhouette-2022.5/Tutorials-PowerMesh%20Warping.html)
