# Sources, scope and retrieval

## What the package contains

The snapshot was retrieved on **1 December 2026**. `catalog.json` records metadata links extracted from nine public indexes, their source-page SHA-256 hashes, and the UTC retrieval time. Counts describe unique URLs within each index, not deduplicated identities or a certified site-wide total. Alias spellings and overlapping categories can remain. This is not a film-to-every-credit relational database; follow a person/category link or open a film gallery for those connections.

| Kind | Link records | Verified source index |
|---|---:|---|
| Film | 4,211 | [Films A–Z](https://film-grab.com/movies-a-z/) |
| Cinematographer | 1,673 | [Cinematographers A–Z](https://film-grab.com/browse-by-artist/dops-a-z/) |
| Director | 1,730 | [Directors A–Z](https://film-grab.com/browse-by-artist/directors-a-z/) |
| Production designer | 1,869 | [Production designers A–Z](https://film-grab.com/browse-by-artist/production-designers-a-z/) |
| Costume designer | 1,587 | [Costume designers A–Z](https://film-grab.com/browse-by-artist/costume-designers-a-z/) |
| Aspect ratio | 19 | [Aspect ratio](https://film-grab.com/browse-by-category/aspect-ratio/) |
| Country | 95 | [Country](https://film-grab.com/browse-by-category/country-a-z/) |
| Genre | 38 | [Genre](https://film-grab.com/browse-by-category/genre/) |
| Year | 115 | [Year](https://film-grab.com/browse-by-category/movies-by-year/) |

Total: **11,337 link records**. The indexes can lag individual galleries, and extraction only covers the qualifying links returned by these nine pages. The package does not claim all source images have been viewed or all facts about filmmaking extracted.

Visual evidence is separately recorded in [frame-studies.md](frame-studies.md) and `inspected-frames.json`: **16 inspected frames from eight films**, with direct URLs, original-file hashes and sizes. The source stills are not packaged. The inspection date and limits travel with each study. Original analytical guidance lives in `frame-analysis.md`; it is an authored framework, not FilmGrab's own teaching text.

## Fast local discovery

Run from the skill directory, or use the absolute script path:

```bash
python3 scripts/catalog.py find 'Agnes Godard' --kind cinematographer
python3 scripts/catalog.py find 'Arrival' --kind film
python3 scripts/catalog.py find 'noir' --kind genre
python3 scripts/catalog.py find '1.37' --kind aspect-ratio
```

Search is offline, case/accent insensitive, and matches words in names. It reports total matches and shown results; `--limit` adjusts the latter. It is metadata lookup, not semantic image search. Do not load all 11,337 records into context for a small task.

### Follow the evidence

1. Search a film, credited artist or relevant category. Open a real returned URL; never fabricate slugs.
2. Follow category/gallery links to a short candidate set. Search live with `site:film-grab.com` and the title or DP if local search misses. A discovery hypothesis can come from film knowledge, but confirm the specific gallery before citing it.
3. Open the film gallery. Record DP credit(s), release year as listed, and the full-image links. URL date paths are publication dates, **not film release years**. Keep original spellings in raw provenance; disclose any normalization.
4. View the actual chosen image. Text extraction often exposes only the featured image; this is not proof the gallery lacks frames. If needed, use a browser or inspect public gallery image links. On this snapshot, gallery anchors often use `bwg_lightbox` and `photo-gallery` URLs; these are observed implementation details, not a stable API. URL-encode spaces without changing the path, and do not guess filenames.
5. Save compact observations and links for the selected frames. In a future task, reuse the lookup/analysis and retrieve only relevant images. Keep temporary caches small. Do not distribute the whole image collection or infer permission for training.

If galleries or images are inaccessible, say which step failed. Use previously inspected notes with their date and scope, or label a general proposal as not freshly grounded. Do not describe unseen frames, claim live inspection, or replace an explicitly requested film with another without disclosure. A complete treatment can still be proposed with clear evidence limits; an exact reference match needs the actual reference.

## Bounded index refresh

```bash
python3 scripts/catalog.py refresh --output /absolute/task/work/catalog-new.json
```

This makes ten sequential requests: robots.txt and nine indexes, with a one-second pause between index reads. It downloads no galleries or images, requires no third-party Python packages, stops on failure, and only replaces the output after all indexes parse successfully. It checks current robots rules and limits each response size. Review count changes before replacing the installed snapshot; an empty parse is a layout/access failure, not an empty archive. Use the active environment's normal network/filesystem permissions. Do not bypass access controls or turn this into an unbounded crawler.

## Attribution and rights

FilmGrab's [About page](https://film-grab.com/about/) describes a manually curated reference library operated by Dawn, and says its images are shown for education and reference; it is not a commercial stock-image service. Cite FilmGrab as the reference source and the film's credited creators as applicable. Availability is not a production license or permission to train a model. The skill contains original method/analysis plus factual metadata links, not a mirror of the imagery or an official FilmGrab endorsement.

No custom LoRA or model weights are included. Reading the archive or installing this skill does not train a model. Persistent additions should be relevant links, dated observations, and verified project lessons rather than an expanding collection of unexamined stills.
