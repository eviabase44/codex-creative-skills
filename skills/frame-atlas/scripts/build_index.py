#!/usr/bin/env python3
"""Build the portable index and bounded image bundles from the active catalog."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import zipfile

FIELDS = '''id title sourceTitle filmTitle titleId year mediaType image width height aspectRatio
orientation source originalImageUrl license licenseUrl rightsStatus creator director cinematographer
productionDesigner costumeDesigner sourceCollection catalog palette color contrast frameSize
interiorExterior depthOfField composition lighting lightingType colorTreatment visualTags tags
lightingDescription colorDescription compositionDescription look mood visualReview metadataStatus
selectionReviewed annotationBatch provenance paletteProvenance contrastProvenance'''.split()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def build(catalog_root, skill_root, bundles_root, snapshot_date):
    source = catalog_root / 'open-catalog.json'
    original = json.loads(source.read_text())
    records, groups, ids = [], {}, set()
    for item in original['records']:
        if item['id'] in ids:
            raise ValueError('Duplicate ID: ' + item['id'])
        ids.add(item['id'])
        if item.get('catalog') not in ('film-study', 'open-catalog'):
            raise ValueError('Unexpected active collection: ' + item['id'])
        relative = Path(item['image'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Unsafe asset path')
        data = (catalog_root / relative).read_bytes()
        actual_hash = digest(data)
        if item.get('sha256') and item['sha256'] != actual_hash:
            raise ValueError('Source image checksum mismatch: ' + item['id'])
        record = {k:item[k] for k in FIELDS if k in item}
        # Group by title so related frames usually require just one download.
        group = item.get('titleId') or item.get('sourceCollection') or item['id']
        bundle = 'frames-%02d' % (int(digest(group.encode())[:8], 16) % 12 + 1)
        record['asset'] = {'bundle':bundle, 'member':relative.as_posix(),
                           'sha256':actual_hash, 'bytes':len(data)}
        groups.setdefault(bundle, []).append((relative, data))
        records.append(record)
    records.sort(key=lambda r:r['id'])
    bundles_root.mkdir(parents=True, exist_ok=True)
    data_root = skill_root / 'data'
    data_root.mkdir(parents=True, exist_ok=True)
    old_path = data_root / 'drive-manifest.json'
    old = json.loads(old_path.read_text()) if old_path.exists() else {}
    manifest = {'schema_version':1, 'catalog_version':original['version'],
                'access':'Restricted; authenticated Google Drive access required.', 'bundles':{}}
    if old.get('folder'):
        manifest['folder'] = old['folder']
    for key, entries in sorted(groups.items()):
        target = bundles_root / (key + '.zip')
        with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_STORED) as archive:
            for relative, data in sorted(entries, key=lambda e:str(e[0])):
                info = zipfile.ZipInfo(relative.as_posix(), date_time=(2026,12,12,0,0,0))
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        raw = target.read_bytes()
        entry = {'file_name':target.name, 'bytes':len(raw), 'sha256':digest(raw),
                 'md5':hashlib.md5(raw).hexdigest(), 'record_count':len(entries)}
        previous = old.get('bundles', {}).get(key, {})
        if previous.get('sha256') == entry['sha256']:
            entry.update({k:previous[k] for k in ('drive_id','drive_url','mime_type','verified') if k in previous})
        manifest['bundles'][key] = entry
    index = data_root / 'index.jsonl'
    index.write_text(''.join(json.dumps(r, ensure_ascii=False, separators=(',',':'))+'\n' for r in records))
    stats = {'schema_version':1, 'catalog_version':original['version'], 'snapshot_date':snapshot_date,
             'record_count':len(records), 'film_frame_count':sum(r['catalog']=='film-study' for r in records),
             'modern_film_count':len({r['filmTitle'] for r in records if r.get('filmTitle') and r['catalog']=='film-study'}),
             'title_collection_count':len({r.get('titleId') for r in records if r.get('titleId')}),
             'detailed_three_part_count':sum(all(r.get(k) for k in ('lightingDescription','colorDescription','compositionDescription')) for r in records),
             'unique_visual_tags':len({t for r in records for t in r.get('visualTags',[])}),
             'image_bytes':sum(r['asset']['bytes'] for r in records),
             'index_sha256':digest(index.read_bytes()), 'source_catalog_sha256':digest(source.read_bytes()),
             'search':'Weighted lexical search with explicit synonyms; no embeddings.',
             'excluded':'Inactive/ShotDeck study previews, private user decks and favorites.',
             'evidence':'Stills and interpretive visual annotations; no verified camera motion, lens settings or performance timing.'}
    (data_root / 'stats.json').write_text(json.dumps(stats,indent=2)+'\n')
    old_path.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(stats,indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog-root', type=Path, required=True)
    parser.add_argument('--skill-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--bundles-root', type=Path, required=True)
    parser.add_argument('--snapshot-date', default=datetime.date.today().isoformat(), help='ISO date in the user\'s timezone')
    args = parser.parse_args()
    datetime.date.fromisoformat(args.snapshot_date)
    build(args.catalog_root, args.skill_root, args.bundles_root, args.snapshot_date)
