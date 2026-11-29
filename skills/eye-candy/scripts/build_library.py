#!/usr/bin/env python3
"""Regenerate references/library/*.md from assets/eyecandy_dataset.json.

Usage: python3 scripts/build_library.py
The dataset was scraped from https://eyecannndy.com (Jacobi's Eyecandy visual
technique library). Each technique page = one markdown file listing every GIF
(source title + direct GIF URL) grouped by the page's sub-sections.
"""
import json, os, collections, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DS = json.load(open(os.path.join(ROOT, 'assets', 'eyecandy_dataset.json')))
LIB = os.path.join(ROOT, 'references', 'library')
os.makedirs(LIB, exist_ok=True)

clips = {int(k): v for k, v in DS['clips'].items()}
techs = DS['techniques']
by_slug = {t['slug']: t for t in techs}

# clip -> technique names (for co-occurrence)
c2t = collections.defaultdict(list)
for t in techs:
    for i in dict.fromkeys(t['clip_ids']):
        c2t[i].append(t['slug'])
emo_of = collections.defaultdict(list)
for e in DS['emotions']:
    for i in e['clip_ids']:
        emo_of[i].append(e['name'])

def pairs(slug):
    c = collections.Counter()
    for i in by_slug[slug]['clip_ids']:
        for s in c2t[i]:
            if s != slug:
                c[s] += 1
    return c.most_common(8)

def clip_line(i):
    c = clips[i]
    emo = f" · feeling: {', '.join(emo_of[i])}" if emo_of.get(i) else ''
    also = [by_slug[s]['name'] for s in c2t[i] if s != cur_slug]
    also = f" · also: {', '.join(also[:4])}" if also else ''
    return f"- {c['title']} — [gif]({c['gif']}) (#{i}){also}{emo}"

index_rows = []
for t in techs:
    cur_slug = t['slug']
    n = len(t['clip_ids'])
    lines = [f"# {t['name']}", '',
             f"Source: https://eyecannndy.com/technique/{t['slug']} · {n} GIFs · slug `{t['slug']}`", '']
    if t.get('desc'):
        lines += ['## Eyecandy description', '', t['desc'].strip(), '']
    else:
        lines += ['## Eyecandy description', '', '_(the site gives no text for this one; see the skill reference for a working definition)_', '']
    p = pairs(t['slug'])
    if p:
        lines += ['## Appears alongside', '',
                  ', '.join(f"{by_slug[s]['name']} ({c})" for s, c in p), '']
    secs = t.get('sections') or [{'name': t['name'], 'desc': '', 'ids': t['clip_ids']}]
    lines += ['## GIFs', '']
    for s in secs:
        if len(secs) > 1:
            lines += [f"### {s['name']} ({len(s['ids'])})", '']
            if s.get('desc') and s['name'] != t['name']:
                lines += [s['desc'].strip(), '']
        for i in s['ids']:
            if i in clips:
                lines.append(clip_line(i))
        lines.append('')
    open(os.path.join(LIB, f"{t['slug']}.md"), 'w').write('\n'.join(lines))
    subs = [s['name'] for s in secs if s['name'] != t['name']]
    index_rows.append((t['name'], t['slug'], n, subs))

# emotions file
cur_slug = None
lines = ['# Feelings (emotion → example shots)', '',
         'Source: https://eyecannndy.com/technique/emotions. Eyecandy tags some clips with the feeling they carry. Use this to find reference shots for an emotional beat.', '']
for e in DS['emotions']:
    lines += [f"## {e['name']} ({len(e['clip_ids'])})", '']
    for i in e['clip_ids']:
        if i in clips:
            c = clips[i]
            also = [by_slug[s]['name'] for s in c2t[i]]
            lines.append(f"- {c['title']} — [gif]({c['gif']}) (#{i})" + (f" · technique: {', '.join(also[:4])}" if also else ''))
    lines.append('')
open(os.path.join(LIB, 'feelings.md'), 'w').write('\n'.join(lines))

idx = ['# Eyecandy library index', '',
       f"{len(techs)} techniques, {sum(r[2] for r in index_rows)} GIF placements, {len(clips)} unique GIFs, scraped from https://eyecannndy.com on 2026-09-09.",
       'One file per technique. Open a file to see every reference GIF (source title + URL) and which other techniques the same clips are tagged with.', '',
       '| Technique | File | GIFs | Sub-sections on the site |', '|---|---|---|---|']
for name, slug, n, subs in index_rows:
    idx.append(f"| {name} | `{slug}.md` | {n} | {', '.join(subs) if subs else ''} |")
idx += ['| Feelings | `feelings.md` | ' + str(sum(len(e['clip_ids']) for e in DS['emotions'])) + ' | ' + ', '.join(e['name'] for e in DS['emotions']) + ' |']
open(os.path.join(LIB, 'INDEX.md'), 'w').write('\n'.join(idx) + '\n')
print('wrote', len(index_rows) + 2, 'files to', LIB)
