# Delivery layout

Use only the folders needed for the requested handoff. Keep their names and references consistent.

```text
project/
  final/          playable master, requested alternates, optional poster
  sources/        original renders or footage
  replacements/   accepted lip-sync, cleanup, or revised versions
  edit/           conformed selected pieces or native edit assets
  audio/          exact master plus named windows/stems when used
  references/     source references actually used
  docs/           production bible, prompts, shot list, review notes
  manifest.json   relative media paths and final selections
```

The linear checker's manifest sits at the project root, so all media paths resolve consistently. For a native NLE timeline, keep its relinking instructions and an interchange export when useful. Do not claim a CSV alone is an importable native timeline.

## Version and range record

Give each clip a stable ID. Record the raw source, selected in/out and source rate, conformed edit piece, and replacement provenance where applicable. Preserve both generated duration and used duration. Record output hashes for large delivered projects when reproducibility warrants them; hashes establish file identity, not quality or rights.

## Rebuild notes

Name the authoritative audio master and offset, output rate/size, piece order, required software, and any transitions or effects not baked into the pieces. Generate a concat list from the actual chosen edit paths. Validate the reconstructed export instead of claiming frame-identical output solely because the order looks right.

## Review notes

Record date and output version, technical checks, passages visually inspected, whether sound was available, and any unreviewed portions. Keep requested creative defects distinct from technical issues. Omit unsupported claims such as “perfect lip-sync” when only durations were checked.
