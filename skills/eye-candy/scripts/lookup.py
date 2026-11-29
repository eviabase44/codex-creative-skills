#!/usr/bin/env python3
"""Search the Eyecandy dataset from the command line.

  python3 scripts/lookup.py "match cut"            # technique by name/slug: description, sub-sections, pairings, sample GIFs
  python3 scripts/lookup.py --title "Severance"    # every GIF from a given film/video and the techniques it demonstrates
  python3 scripts/lookup.py --feeling fear         # reference shots tagged with a feeling
  python3 scripts/lookup.py --pairs "whip pan"     # what techniques co-occur with this one
  python3 scripts/lookup.py --list                 # all technique names
  add -n 20 to change how many GIFs are printed (default 8)
"""
import json, os, sys, collections, argparse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DS = json.load(open(os.path.join(ROOT, 'assets', 'eyecandy_dataset.json')))
clips = {int(k): v for k, v in DS['clips'].items()}
techs = DS['techniques']
by_slug = {t['slug']: t for t in techs}
c2t = collections.defaultdict(list)
for t in techs:
    for i in dict.fromkeys(t['clip_ids']):
        c2t[i].append(t['slug'])

def find(q):
    q = q.lower().strip()
    for t in techs:
        if q in (t['name'].lower(), t['slug']):
            return t
    hits = [t for t in techs if q in t['name'].lower() or q in t['slug']]
    if len(hits) == 1:
        return hits[0]
    # sub-section names
    for t in techs:
        for s in t.get('sections', []):
            if q == s['name'].lower():
                return t
    if hits:
        print('ambiguous, matches:', ', '.join(h['name'] for h in hits)); sys.exit(1)
    print('no technique matches', q); sys.exit(1)

def show_clip(i, skip=None):
    c = clips[i]
    also = [by_slug[s]['name'] for s in c2t[i] if s != skip]
    print(f"  - {c['title']} — {c['gif']}" + (f"  [also: {', '.join(also[:4])}]" if also else ''))

ap = argparse.ArgumentParser()
ap.add_argument('query', nargs='?')
ap.add_argument('--title'); ap.add_argument('--feeling'); ap.add_argument('--pairs')
ap.add_argument('--list', action='store_true'); ap.add_argument('-n', type=int, default=8)
a = ap.parse_args()

if a.list:
    for t in techs:
        subs = [s['name'] for s in t.get('sections', []) if s['name'] != t['name']]
        print(f"{t['name']:20} {t['slug']:22} {len(t['clip_ids']):4}" + (f"  [{', '.join(subs)}]" if subs else ''))
elif a.title:
    q = a.title.lower()
    ids = [i for i, c in clips.items() if q in c['title'].lower()]
    print(f"{len(ids)} GIFs match title '{a.title}':")
    for i in ids[:a.n]:
        show_clip(i)
elif a.feeling:
    for e in DS['emotions']:
        if a.feeling.lower() in e['name'].lower():
            print(f"{e['name']} ({len(e['clip_ids'])}):")
            for i in e['clip_ids'][:a.n]:
                show_clip(i)
elif a.pairs:
    t = find(a.pairs)
    c = collections.Counter(s for i in t['clip_ids'] for s in c2t[i] if s != t['slug'])
    print(f"Techniques sharing clips with {t['name']}:")
    for s, n in c.most_common(15):
        print(f"  {by_slug[s]['name']:20} {n}")
elif a.query:
    t = find(a.query)
    print(f"# {t['name']}  (slug {t['slug']}, {len(t['clip_ids'])} GIFs)  https://eyecannndy.com/technique/{t['slug']}")
    print(t['desc'] or '(no description on site)')
    secs = t.get('sections') or []
    subs = [s for s in secs if s['name'] != t['name']]
    if subs:
        print('\nSub-sections:')
        for s in subs:
            print(f"  · {s['name']} ({len(s['ids'])}): {(s['desc'] or '').strip()[:200]}")
    c = collections.Counter(s for i in t['clip_ids'] for s in c2t[i] if s != t['slug'])
    print('\nPairs with:', ', '.join(f"{by_slug[s]['name']} ({n})" for s, n in c.most_common(8)))
    print(f"\nSample GIFs (first {a.n}):")
    for i in t['clip_ids'][:a.n]:
        show_clip(i, skip=t['slug'])
    print(f"\nFull list: references/library/{t['slug']}.md")
else:
    ap.print_help()
