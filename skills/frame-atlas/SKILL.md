---
name: frame-atlas
description: Search the user's Frame Atlas cinematography reference catalog and retrieve exact stills from local storage or private Google Drive. Use when asked for Frame Atlas, the saved film-shot library, or its lighting, color and composition references for a video brief, storyboard or keyframe.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# Frame Atlas

Use a catalog supplied by the current user. The public edition includes the search, indexing and verified extraction tools. It excludes the original private catalog, all Drive identifiers, user settings and stills.

Start with [the setup guide](references/retrieval.md). Build an index from an authorized catalog or point FRAME_ATLAS_DATA at an existing data directory. Substitute an ID in your catalog for the illustrative IDs below.

## Search and inspect

1. Translate the current brief into concrete visual needs: light source/quality, palette, framing/depth, setting, emotional or narrative purpose. Preserve the requested cast, style, duration and format. Search for the role each reference should play; film fame alone is not evidence of fit.
2. Resolve this skill directory, then run the portable Python 3 helper. It has no third-party dependencies:

   ```sh
   python3 <skill-dir>/scripts/atlas.py search "neon reflection night" --catalog film-study --from-year 2000 --limit 8
   python3 <skill-dir>/scripts/atlas.py search "portrait" --lighting "soft window" --frame-size "close up"
   python3 <skill-dir>/scripts/atlas.py show film-last-night-in-soho-004
   ```

   Prefer a few focused searches to a long prose brief. Search is weighted lexical matching with explicit synonyms, not embeddings. Inspect `matched_terms` and `query_coverage`; partial matches are possible. Filters are strict and combined with AND. No results means a gap or an overconstrained search; do not silently discard requested constraints. `--match-all` requires every meaningful query term. `--max-per-film 2` supplies variety; use `0` to disable. Read [search and retrieval](references/retrieval.md) for all filters, schema, refresh and non-code apps.
3. Retrieve only the shortlisted images. Each result includes stable ID, source, descriptions, exact ZIP member, image hash, optional user-configured bundle link and, when available, a verified local path. Prefer that local path. Otherwise locate the supplied bundle locally or through an authorized storage connector, then extract the requested ID:

   ```sh
   python3 <skill-dir>/scripts/atlas.py extract film-last-night-in-soho-004 --bundle /path/to/downloaded-bundle.zip --output /path/to/small-working-cache
   ```

   The extractor verifies both ZIP and image hashes. Never substitute a search-engine thumbnail or another frame and retain the original ID. Read [retrieval](references/retrieval.md) for private-link access and tools without ZIP support.
4. **Open the actual selected images before recommending them.** A keyword match or earlier annotation does not establish fit for today's brief. Select a small coherent set, normally 3–6 when that serves the task. Explain each image's role and any mismatch; do not force that count on a single-reference request. Show the actual references with full-image access, stable IDs, film/collection and source credits. A Drive ZIP link alone is not an image preview.

## Use references for video creation

Read [video handoff](references/video-handoff.md) when writing a video brief, shot list, prompt or keyframe plan. Distinguish:

- **Observed:** light/shadows, palette, framing and visible depth in the retrieved still.
- **Documented:** source credits or technical facts explicitly supported by a source.
- **Proposed:** camera/lens choices, motion, timing, performance and edit decisions for the new work.

A still does not establish actual lens/aperture, camera motion, a LUT, light fixture model or performance timing. Labels and sampled palettes are interpretive/computed metadata, not production specifications. Mark missing descriptions as missing. Keep the source's rights information with every export; copyrighted film stills are reference material, not cleared stock footage or a training license.

For video direction, read and apply the available `camera-language` and `eye-candy` skills, and `ai-acting-director` for character performance. For generated photography/keyframes, also read `image-bible` and `realistic-image-craft`. Resolve them through the host’s installed skill catalog. The portable handoff includes a concise fallback, but do not claim these full skills ran when they were unavailable. Current user instructions override saved defaults.

Do not launch a paid render or generate a video merely because someone requested a reference lookup. Continue through actual production when the current request authorizes it and supported tools are available. Other apps need this package plus file-reading/execution and authenticated Drive access (or attached selected images); a skill file does not install a universal app connection.
