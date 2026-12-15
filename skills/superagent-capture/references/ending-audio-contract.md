# Source ending and final mix verification

The canonical Superagent ending is a **silent source asset**. The final ad always layers its own approved story audio bed through that end card; a natural presenter CTA and its word captions may continue across the picture cut. Preserve all 103 output frames, once and last. Do not add the removed source narration, music, SFX or captions, and do not silence the final mix at the start of the ending. A short music fade may occur at the final output tail after speech.

Verify the two layers separately:

1. **Source asset:** probe zero audio streams, 103 frames at 24 fps, the portrait edit map or original landscape frames 1385–1487, no source audio tail. Legacy `ending` and `source` import modes must never reintroduce the source ending soundtrack.
2. **Final ad:** verify the approved own-story audio source and edit graph, continuity through the end card, native CTA completeness and timing, actual CTA captions and clear logo composition. Source audio absence does not require final-ad silence. Do not treat nonzero final audio alone as proof of correct music or no wrong voice; inspect provenance and listen to the actual mix.

Reusable technical regression, in an isolated studio copy:

```sh
/usr/bin/python3 /absolute/skill/scripts/verify-ending-audio.py --project /absolute/isolated-studio --output /absolute/qa-output
```

The test covers omitted/silent/legacy-ending/source audio settings, duplicate-ending removal, source-audio body followed by a silent source ending, and a separate own-audio mix fixture. Its synthetic tone is test-only and must never enter a campaign. This test does not certify actual ad listening, captions or creative approval. Run final-film QA separately.

## Clean portrait ending

Use the current studio master `assets/studio/assets/superagent-ending-mobile-silent.mp4` for vertical ads. Refresh older project copies from this skill. The default `mobile_reflow` uses the approved full-screen 1080 × 1920 adaptation at 24 fps, with 103 frames and no audio stream. Keep the ad’s own audio and spoken captions going over the ending. Keep captions clear of the art.

- Exclude the blue “BRIEF # / PROJECT / CAMPAIGN” table. On zero-based frames 24–48 the clean background from frame 23 replaces only [696,1164,894,1276) in pixel coordinates. Preserve “Done”, the orange agent below it and all other collage elements.
- Keep the scattered-agent flicker at frame 49. Hard cut on frame 50 to the original seven-agent row at source-module frame 54. Keep the original glyph shuffle into Base44. Lock scale at 872/410 and map source center (480,270) to (540,960) throughout the transition. Fill the portrait edges with the source background. Never zoom the logo, redraw it, or add an extra end card.
- Use source-module frames 0–49, then 54–102, then hold 102 for four extra frames. The adjacent JSON and `superagent-ending-mobile-frames.json` describe each frame. Preserve the landscape master for desktop, square and an explicitly requested historical `legacy_fit` only.
- Studio checks the encoded portrait ending automatically. For an externally assembled ad run `python3 assets/studio/scripts/mobile_ending.py /path/to/final.mp4` from the skill root. Block delivery on a master mismatch, table remnants, lost neighbouring art or altered shuffle. Check the final audio separately.
