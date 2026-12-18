#!/usr/bin/env python3
"""Static checks on a Seedance 2.5 house-format prompt file.

Usage:
    python3 lint_prompt.py FILE.txt [--duration SECONDS] [--barrie]

Exit code 1 when any error is found. Warnings never fail the run.
The checks encode the lessons in references/seedance-lessons.md; when a new
lesson lands, add a check here.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Words that produce stock tableaux (god rays, fireplaces, glossy skin). Errors
# when they appear as positive description, warnings inside DO NOT (a negated
# noun is still a token).
SLOP = [
    "fireplace", "candle", "candles", "candlelit", "god ray", "god rays", "sunbeam",
    "sunbeams", "golden hour", "golden light", "haze", "hazy", "lens flare", "flare",
    "bokeh", "rim light", "rim-lit", "rim lighting", "three-point", "three point",
    "cinematic", "beautiful", "stunning", "breathtaking", "epic", "8k", "4k", "ultra",
    "dreamy", "ethereal", "moody", "glossy", "neon", "rain-slicked", "rain slicked",
    "streetlight glow", "glowing", "shallow depth of field", "volumetric", "magical",
    "hyper-realistic", "hyperrealistic", "photorealistic", "masterpiece", "award-winning",
    "slow motion", "slow-motion", "sun rays", "light rays", "sparkle", "sparkling",
]

# Words that have tripped the copyright filter or render a brand mark.
TRADEMARK = [
    "macbook", "apple", "iphone", "ipad", "kodak", "vision3", "geist", "dazzed",
    "gregorian", "terrace chant", "google", "microsoft", "samsung", "tesla", "nike",
    "adidas", "coca-cola", "starbucks", "mcdonald", "ikea", "spotify", "netflix",
]

# Phrases that render the thing they deny.
NEGATED_PROP = re.compile(
    r"\b(invisible|imaginary|pretend|nonexistent|non-existent)\s+[a-z][a-z -]{2,30}", re.I
)

# Brand-rendered items that must never be in a prompt.
COMPOSITE_ONLY = [
    "lockup", "wordmark", "end card", "title card at the end", "super ", "supers",
    "notification card", "caption", "subtitle", "logo", "url", "base44.com",
    "ui copy", "on-screen text", "prompt box",
]

MARKDOWN = re.compile(r"^\s*(#{1,6}\s|[-*]\s|\|.*\||```|>\s|\*\*|__)")
TIMECODE = re.compile(r"^\s*(\d{1,2})\.\s+(\d+):(\d{2})\s*(?:to|-|–|—)\s*(\d+):(\d{2})\b")
QUOTED = re.compile(r"[\"“]([^\"”]{2,})[\"”]")
WORD = re.compile(r"[A-Za-z0-9'’-]+")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--duration", type=float, help="intended film length in seconds")
    ap.add_argument("--barrie", action="store_true", help="apply the Barrie word cap (25)")
    args = ap.parse_args()

    text = Path(args.file).read_text(encoding="utf-8")
    lines = text.splitlines()
    low = text.lower()
    errors: list[str] = []
    warns: list[str] = []
    info: list[str] = []

    # Locate the DO NOT block so slop words inside it are warnings, not errors.
    donot_start = None
    for i, ln in enumerate(lines):
        if re.match(r"^\s*DO NOT\b", ln):
            donot_start = i
    def in_donot(i: int) -> bool:
        return donot_start is not None and i >= donot_start

    # 1. Markdown leaks.
    for i, ln in enumerate(lines, 1):
        if MARKDOWN.match(ln) and not TIMECODE.match(ln):
            errors.append(f"L{i}: markdown syntax in a pasteable prompt (labels have rendered on screen): {ln.strip()[:60]}")

    # 2. Slop vocabulary. A word preceded by "no", "never", "without" or "not"
    # is a negation: allowed for the house header trio, a warning elsewhere
    # (a negated noun is still a token); as positive description it is an error.
    HEADER_TRIO = {"slow motion", "slow-motion"}
    def negated(l: str, w: str) -> bool:
        return re.search(rf"\b(no|never|without|not)\b[^.;]{{0,40}}\b{re.escape(w)}\b", l) is not None
    for i, ln in enumerate(lines):
        l = ln.lower()
        for w in SLOP:
            if re.search(rf"\b{re.escape(w)}\b", l):
                if w == "beautiful" and "not beautiful" in l:
                    continue
                if negated(l, w):
                    if w in HEADER_TRIO:
                        continue
                    where = "inside DO NOT" if in_donot(i) else "as a negation"
                    warns.append(f"L{i+1}: '{w}' {where} (a negated noun is still a token; keep world negatives to 2 or 3)")
                elif in_donot(i):
                    warns.append(f"L{i+1}: '{w}' inside DO NOT")
                else:
                    errors.append(f"L{i+1}: slop word '{w}' as positive description")

    # 3. Trademark and filter words.
    for i, ln in enumerate(lines, 1):
        l = ln.lower()
        for w in TRADEMARK:
            if re.search(rf"\b{re.escape(w)}\b", l):
                warns.append(f"L{i}: '{w}' can produce a visible brand mark; use an unbranded description")

    # 4. Negated props.
    for i, ln in enumerate(lines, 1):
        m = NEGATED_PROP.search(ln)
        if m:
            errors.append(f"L{i}: '{m.group(0).strip()}' renders the prop; describe the empty hand or bare head instead")

    # 5. Tripod.
    for i, ln in enumerate(lines, 1):
        if re.search(r"\btripod\b", ln, re.I):
            errors.append(f"L{i}: 'tripod' drew a tripod in the room; write 'locked off, no drift'")

    # 6. Composite-only items mentioned.
    for i, ln in enumerate(lines, 1):
        l = ln.lower()
        for w in COMPOSITE_ONLY:
            if re.search(rf"\b{re.escape(w.strip())}\b", l):
                if in_donot(i - 1) or re.search(r"\b(no|without|never)\b[^.]{0,40}" + re.escape(w.strip()), l):
                    warns.append(f"L{i}: '{w.strip()}' negated; a negated noun still invites the graphic, prefer a positive 'only the room and the people'")
                else:
                    errors.append(f"L{i}: '{w.strip()}' in the prompt; brand type and UI are composites, the model garbles them")

    # 7. Header requirements.
    head = " ".join(lines[:3]).lower()
    silent = any(k in head for k in ("no dialogue", "no spoken audio", "no speech", "nobody speaks"))
    if "english" not in head and not silent:
        errors.append("header: missing 'All spoken audio is in English' (a VO came back in Mandarin), or declare the plate silent ('no dialogue')")
    if "title card" not in low:
        warns.append("no 'no title card' statement; needed whenever an image input is attached (logo renders as a 1.25 s card)")
    if "music" not in low:
        warns.append("music not addressed; say 'No music' or the model scores the film")

    # 8. Timecodes.
    tcs = []
    for i, ln in enumerate(lines, 1):
        m = TIMECODE.match(ln)
        if m:
            n = int(m.group(1))
            s = int(m.group(2)) * 60 + int(m.group(3))
            e = int(m.group(4)) * 60 + int(m.group(5))
            tcs.append((i, n, s, e))
    if tcs:
        if tcs[0][2] != 0:
            warns.append(f"L{tcs[0][0]}: first shot starts at {tcs[0][2]}s, not 0:00")
        for (li, n, s, e), (lj, n2, s2, e2) in zip(tcs, tcs[1:]):
            if n2 != n + 1:
                warns.append(f"L{lj}: shot numbering jumps {n} -> {n2}")
            if s2 != e:
                warns.append(f"L{lj}: shot {n2} starts at {s2}s but shot {n} ends at {e}s (gap or overlap)")
            if e <= s:
                errors.append(f"L{li}: shot {n} has zero or negative length")
        total = tcs[-1][3]
        info.append(f"{len(tcs)} timecoded shots, last ends at {total}s")
        if args.duration and abs(total - args.duration) > 0.5:
            errors.append(f"timecodes end at {total}s but --duration is {args.duration:g}s")
        m_count = re.search(r"(\d+)\s+shots?", low)
        if m_count and int(m_count.group(1)) != len(tcs):
            warns.append(f"header says {m_count.group(1)} shots, found {len(tcs)} timecoded blocks")
        longest = max(tcs, key=lambda t: t[3] - t[2])
        info.append(f"longest shot is {longest[1]} ({longest[3]-longest[2]}s); the model squeezes device/POV shots unless they are the longest")
    else:
        warns.append("no 'N. M:SS to M:SS' timecodes found; prose durations are ignored by Seedance")

    # 9. Shot labels with digits that print as on-screen labels on some tools.
    for i, ln in enumerate(lines, 1):
        if re.search(r"\bSHOT\s+\d", ln):
            warns.append(f"L{i}: 'SHOT n' label; the Weave LinkedIn tool printed these top-left, use plain numbering")

    # 10. Spoken words and density.
    spoken = 0
    for m in QUOTED.finditer(text):
        spoken += len(WORD.findall(m.group(1)))
    total_words = len(WORD.findall(text))
    info.append(f"{total_words} prompt words, ~{spoken} spoken words in quotes")
    dur = args.duration or (tcs[-1][3] if tcs else None)
    if dur and spoken:
        wps = spoken / dur
        info.append(f"speech density {wps:.2f} words/s")
        if wps > 2.8:
            warns.append(f"speech density {wps:.2f} words/s is above 2.8; the read will rush and the last beat may fall off")
    if args.barrie and spoken > 25:
        errors.append(f"Barrie cap: {spoken} spoken words, format allows under 25")
    if len(text) > 4500:
        errors.append(f"{len(text)} characters; Evia's hard cap is 4,500 characters for any Seedance 2.5 description (Oct 7 2026). Cut it.")
    elif len(text) > 4000:
        info.append(f"{len(text)} characters; under the 4,500 cap, but some Weave tools truncate around 4,000, check the tool's limit")

    # 11. Named people and how often each is restated in shots.
    people = re.findall(r"^([A-Z][A-Z ]{2,30}):\s", text, re.M)
    people = [p.strip() for p in people if p.strip() not in {"DO NOT", "DELIVERY", "SOUND", "LOOK", "STORY", "THE STORY", "WHAT IS IN FRAME", "THE VOICES", "THE PEOPLE", "NO WRITING"}]
    if people and tcs:
        shot_text = "\n".join(lines[tcs[0][0] - 1:])
        for p in dict.fromkeys(people):
            words = [w for w in p.split() if w not in {"THE", "A"}]
            if not words:
                continue
            first = words[0].capitalize()
            n = len(re.findall(rf"\b{re.escape(first)}\b", shot_text, re.I))
            info.append(f"{first} is named in shot text {n} times")

    # 12. DO NOT length.
    if donot_start is not None:
        donot = " ".join(lines[donot_start:]).lower()
        negs = len(re.findall(r"\bno\s+[a-z]", donot)) + len(re.findall(r"\bdo not\b", donot))
        if negs > 18:
            warns.append(f"DO NOT carries {negs} negations; long noun lists render their nouns, keep it to behaviors and continuity locks")
    else:
        warns.append("no DO NOT block found")

    # 13. Anti-slop line present.
    if "not beautiful" not in low and "unretouched" not in low:
        warns.append("anti-slop line missing: 'Competent documentary, not beautiful. Skin unretouched.' (or the cinematic-realism equivalent)")

    # 14. Hoisted first line.
    if spoken and "from frame 1" not in low and "first sound" not in low and "from the first frame" not in low:
        warns.append("first spoken line not hoisted ('The very first sound of the film, from frame 1, is X already talking'); opening lines drop")

    for e in errors:
        print(f"ERROR   {e}")
    for w in warns:
        print(f"WARNING {w}")
    for i in info:
        print(f"info    {i}")
    print(f"\n{len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
