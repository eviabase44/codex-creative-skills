#!/usr/bin/env python3
"""Frame Atlas: offline search, exact lookup, facets and verified image extraction. Python 3.9+."""
import argparse
import collections
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(os.environ.get('FRAME_ATLAS_DATA') or ROOT/'data').expanduser()
STOP = set('a an and are as at be by can for from i in into is it me of on or our reference references shot shots show some that the their this to use video want with would create give find looking feel feels cinematic look looks'.split())
ALIASES = {'grey':'gray','greys':'gray','greyscale':'achromatic','grayscale':'achromatic',
           'centered':'central','centred':'central','center':'central','centre':'central',
           'symmetrical':'symmetry','symmetric':'symmetry','silhouettes':'silhouette',
           'reflections':'reflection','reflected':'reflection','reflective':'reflection',
           'shadows':'shadow','faces':'face','windows':'window','portraits':'portrait',
           'backlighting':'backlight','backlit':'backlight','backlighted':'backlight',
           'sidelit':'sidelight','sidelighting':'sidelight','desaturated':'muted','desaturation':'muted',
           'loneliness':'isolation','lonely':'isolation','isolated':'isolation',
           'intimacy':'intimate','warmth':'warm','cold':'cool','nighttime':'night',
           'neons':'neon','silhouetted':'silhouette','rainy':'rain','rainfall':'rain',
           'buildings':'building','streets':'street','cityscape':'city','cities':'city',
           'leading':'leading','layers':'layer','layered':'layer','foregrounds':'foreground'}
PHRASES = {'close-up':'close up','closeup':'close up','wide-angle':'wide angle',
           'black and white':'achromatic','black-and-white':'achromatic','black white':'achromatic',
           'b&w':'achromatic','low-key':'low key','high-key':'high key','side-lit':'sidelight',
           'side light':'sidelight','back light':'backlight','rim-lit':'rim light',
           'negative-space':'negative space','off-centre':'off center','off-center':'off center'}
FILTERS = {'film':['filmTitle'], 'lighting':['lighting','lightingType','lightingDescription'],
           'color':['color','colorTreatment','colorDescription'],
           'composition':['composition','compositionDescription'], 'frame_size':['frameSize'],
           'environment':['interiorExterior'], 'look':['look'], 'catalog':['catalog'],
           'cinematographer':['cinematographer']}
WEIGHTS = {'title':5,'filmTitle':1,'sourceCollection':1,'visualTags':4,'tags':1,
           'lighting':4,'lightingType':4,'colorTreatment':4,'composition':4,
           'lightingDescription':3,'colorDescription':3,'compositionDescription':3,
           'frameSize':3,'interiorExterior':2,'depthOfField':3,'look':3,'mood':1,
           'director':2,'cinematographer':3,'color':1}

def flatten(value):
    return ' '.join(map(str,value)) if isinstance(value,list) else str(value or '')

def normalize(value):
    value = unicodedata.normalize('NFKD', flatten(value).casefold())
    value = ''.join(c for c in value if not unicodedata.combining(c))
    for before, after in PHRASES.items():
        value = value.replace(before, after)
    return ' '.join(ALIASES.get(t,t) for t in re.findall(r'[a-z0-9]+',value))

def terms(value):
    return set(normalize(value).split()) - STOP

def load():
    if not (DATA / 'index.jsonl').is_file():
        raise ValueError('Supply FRAME_ATLAS_DATA or build an index first. See references/retrieval.md.')
    raw = (DATA/'index.jsonl').read_bytes()
    stats = json.loads((DATA/'stats.json').read_text())
    if hashlib.sha256(raw).hexdigest() != stats['index_sha256']:
        raise ValueError('Index checksum mismatch; retrieve a complete matching skill package.')
    records = [json.loads(line) for line in raw.splitlines() if line.strip()]
    manifest = json.loads((DATA/'drive-manifest.json').read_text())
    if stats['catalog_version'] != manifest['catalog_version']:
        raise ValueError('Catalog/Drive manifest versions differ.')
    return records, manifest, stats

def asset_info(record, manifest):
    asset = dict(record['asset'])
    bundle = manifest['bundles'][asset['bundle']]
    asset.update({k:bundle[k] for k in ('drive_id','drive_url','file_name') if k in bundle})
    asset['bundle_sha256'] = bundle['sha256']
    roots = []
    if os.environ.get('FRAME_ATLAS_CATALOG_ROOT'):
        roots.append(Path(os.environ['FRAME_ATLAS_CATALOG_ROOT']))
    config = ROOT/'local-config.json'
    if config.exists():
        roots.extend(Path(p) for p in json.loads(config.read_text()).get('catalog_roots',[]))
    for root in roots:
        candidate = root / asset['member']
        if candidate.is_file() and hashlib.sha256(candidate.read_bytes()).hexdigest() == asset['sha256']:
            asset['local_path'] = str(candidate.resolve())
            break
    return asset

def result(record, manifest, full=False):
    keys = ('id','title','filmTitle','year','catalog','source','rightsStatus','license','lighting',
            'lightingType','colorTreatment','composition','lightingDescription','colorDescription',
            'compositionDescription','frameSize','interiorExterior','width','height','palette')
    out = dict(record) if full else {k:record[k] for k in keys if k in record}
    out['asset'] = asset_info(record,manifest)
    return out

def search(records, args):
    query = terms(args.query)
    eligible = []
    for record in records:
        if args.from_year and (not record.get('year') or int(record['year']) < args.from_year):
            continue
        if args.to_year and (not record.get('year') or int(record['year']) > args.to_year):
            continue
        if any(not terms(value).issubset(terms(' '.join(flatten(record.get(f)) for f in fields)))
               for name,fields in FILTERS.items() for value in getattr(args,name,[]) or []):
            continue
        eligible.append(record)
    documents = [{f:terms(r.get(f)) for f in WEIGHTS} for r in eligible]
    frequency = collections.Counter(t for d in documents for t in set().union(*d.values()))
    ranked = []
    for record, doc in zip(eligible,documents):
        all_terms = set().union(*doc.values())
        matched = query & all_terms
        if query and (not matched or (args.match_all and matched != query)):
            continue
        contributions = {}
        for token in matched:
            idf = 1 + math.log((len(eligible)+1)/(frequency[token]+1))
            contributions[token] = idf * max(WEIGHTS[f] for f in doc if token in doc[f])
        coverage = len(matched)/len(query) if query else 1
        score = sum(contributions.values()) * (0.35 + 0.65*coverage)
        ranked.append((score,record,sorted(matched),coverage))
    ranked.sort(key=lambda x:(-x[0],x[1]['id']))
    selected, counts = [], collections.Counter()
    for entry in ranked:
        key = entry[1].get('filmTitle') or entry[1].get('sourceCollection') or entry[1]['id']
        if args.max_per_film and counts[key] >= args.max_per_film:
            continue
        counts[key] += 1
        selected.append(entry)
        if len(selected) >= args.limit:
            break
    return selected, len(eligible), len(ranked), sorted(query)

def extract(record, manifest, bundle_path, output):
    asset = record['asset']; bundle = manifest['bundles'][asset['bundle']]
    if hashlib.sha256(bundle_path.read_bytes()).hexdigest() != bundle['sha256']:
        raise ValueError('Wrong or corrupted bundle; SHA-256 does not match.')
    member = asset['member']
    if Path(member).is_absolute() or '..' in Path(member).parts:
        raise ValueError('Unsafe member path')
    with zipfile.ZipFile(bundle_path) as archive:
        info = archive.getinfo(member)
        if info.file_size != asset['bytes']:
            raise ValueError('Unexpected member size')
        data = archive.read(member)
    if hashlib.sha256(data).hexdigest() != asset['sha256']:
        raise ValueError('Image checksum mismatch')
    output.mkdir(parents=True,exist_ok=True)
    target = output / Path(member).name
    if target.exists() and target.read_bytes() != data:
        raise ValueError('Refusing to replace a different existing file: '+str(target))
    target.write_bytes(data)
    return {'id':record['id'],'path':str(target.resolve()),'sha256':asset['sha256'],
            'bytes':len(data),'source':record['source'],'license':record.get('license')}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    p = commands.add_parser('search'); p.add_argument('query',nargs='?',default='')
    p.add_argument('--limit',type=int,default=8); p.add_argument('--max-per-film',type=int,default=2)
    p.add_argument('--from-year',type=int); p.add_argument('--to-year',type=int)
    p.add_argument('--match-all',action='store_true')
    for name in FILTERS:
        p.add_argument('--'+name.replace('_','-'),action='append')
    p = commands.add_parser('show'); p.add_argument('ids',nargs='+')
    p = commands.add_parser('facets'); p.add_argument('field',choices=sorted(FILTERS)); p.add_argument('--limit',type=int,default=40)
    commands.add_parser('stats')
    p = commands.add_parser('extract'); p.add_argument('id'); p.add_argument('--bundle',type=Path,required=True); p.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    try:
        records, manifest, stats = load()
        by_id = {r['id']:r for r in records}
        if args.command == 'stats':
            output = stats
        elif args.command == 'show':
            output = [result(by_id[key],manifest,True) for key in args.ids]
        elif args.command == 'extract':
            output = extract(by_id[args.id],manifest,args.bundle,args.output)
        elif args.command == 'facets':
            fields = FILTERS[args.field]
            counts = collections.Counter()
            for record in records:
                values = set()
                for field in fields:
                    if field.endswith('Description'): continue
                    raw = record.get(field,[])
                    values.update(normalize(v) for v in (raw if isinstance(raw,list) else [raw]) if v)
                counts.update(values)
            output = dict(counts.most_common(args.limit))
        else:
            if args.limit < 1 or args.max_per_film < 0:
                raise ValueError('Limit must be positive; max-per-film must be nonnegative.')
            selected, eligible, matched, query = search(records,args)
            output = {'catalog_version':stats['catalog_version'],'query_terms':query,
                      'eligible_count':eligible,'matched_count':matched,
                      'search_method':'weighted lexical + explicit synonyms; partial matches allowed unless --match-all',
                      'results':[dict(result(r,manifest),score=round(score,3),matched_terms=terms_,query_coverage=round(coverage,3)) for score,r,terms_,coverage in selected]}
        print(json.dumps(output,ensure_ascii=False,indent=2))
        return 0
    except (ValueError,KeyError,OSError,zipfile.BadZipFile) as exc:
        print(json.dumps({'error':str(exc)}),file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
