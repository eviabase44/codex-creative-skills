#!/usr/bin/env python3
"""Search FilmGrab index metadata; refresh only its nine public index pages."""
import argparse
import datetime
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import time
import unicodedata
import urllib.parse
import urllib.request
import urllib.robotparser

BASE = "https://film-grab.com"
PAGES = {
    "film": "/movies-a-z/",
    "cinematographer": "/browse-by-artist/dops-a-z/",
    "director": "/browse-by-artist/directors-a-z/",
    "production-designer": "/browse-by-artist/production-designers-a-z/",
    "costume-designer": "/browse-by-artist/costume-designers-a-z/",
    "aspect-ratio": "/browse-by-category/aspect-ratio/",
    "country": "/browse-by-category/country-a-z/",
    "genre": "/browse-by-category/genre/",
    "year": "/browse-by-category/movies-by-year/",
}
AGENT = "FilmGrabReferenceIndex/1.0 (public index metadata only)"
DEFAULT = Path(__file__).resolve().parents[1] / "references" / "catalog.json"


class Links(HTMLParser):
    """Collect links inside the content div, excluding navigation/footer."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.active = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div":
            if self.depth:
                self.depth += 1
            elif "entry-content" in a.get("class", "").split():
                self.depth = 1
        if self.depth and tag == "a":
            self.active = [a.get("href", ""), []]

    def handle_data(self, data):
        if self.active:
            self.active[1].append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.active:
            url, parts = self.active
            self.links.append((url, " ".join("".join(parts).split())))
            self.active = None
        if tag == "div" and self.depth:
            self.depth -= 1


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(req, timeout=30) as response:
        if urllib.parse.urlparse(response.url).hostname not in {"film-grab.com", "www.film-grab.com"}:
            raise ValueError("Unexpected cross-domain redirect")
        raw = response.read(4_000_001)
        if len(raw) > 4_000_000:
            raise ValueError("Index exceeds 4 MB limit")
        return raw


def extract(raw, kind):
    parser = Links()
    parser.feed(raw.decode("utf-8"))
    rows = {}
    for url, name in parser.links:
        url = urllib.parse.urljoin(BASE, url)
        p = urllib.parse.urlparse(url)
        if p.hostname not in {"film-grab.com", "www.film-grab.com"} or not name:
            continue
        path = p.path
        if kind == "film" and not re.match(r"^/\d{4}/\d{2}/\d{2}/[^/]+/$", path):
            continue
        if kind != "film" and not path.startswith("/category/"):
            continue
        canonical = urllib.parse.urlunparse(("https", "film-grab.com", path, "", "", ""))
        rows[canonical] = {"kind": kind, "name": name, "url": canonical}
    return list(rows.values())


def refresh(output):
    robot = urllib.robotparser.RobotFileParser()
    robot.parse(fetch(BASE + "/robots.txt").decode("utf-8").splitlines())
    entries, sources = [], []
    for kind, path in PAGES.items():
        url = BASE + path
        if not robot.can_fetch(AGENT, url):
            raise RuntimeError("robots.txt disallows " + url)
        time.sleep(1)
        raw = fetch(url)
        rows = extract(raw, kind)
        if not rows:
            raise ValueError("No entries parsed; old catalog preserved: " + url)
        entries.extend(rows)
        sources.append({"kind": kind, "url": url, "count": len(rows), "html_sha256": hashlib.sha256(raw).hexdigest()})
        print(f"{kind}: {len(rows)}", flush=True)
    data = {
        "retrieved_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "scope": "All qualifying links returned by nine public index pages; not an exhaustive gallery crawl or visual analysis. Indexes can lag galleries; counts are link records, not deduplicated people or certified film totals.",
        "sources": sources,
        "entries": entries,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_suffix(output.suffix + ".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    temp.replace(output)


def norm(text):
    text = unicodedata.normalize("NFKD", text).casefold()
    return " ".join("".join(c if c.isalnum() else " " for c in text if not unicodedata.combining(c)).split())


def find(data, query, kind, limit):
    q = norm(query)
    words = q.split()
    candidates = []
    for row in data["entries"]:
        if kind and row["kind"] != kind:
            continue
        name = norm(row["name"])
        if all(word in name for word in words):
            candidates.append((0 if name == q else 1 if name.startswith(q) else 2, row))
    candidates.sort(key=lambda x: (x[0], norm(x[1]["name"])))
    return {"matched": len(candidates), "shown": min(limit, len(candidates)), "results": [x[1] for x in candidates[:limit]]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("find")
    s.add_argument("query")
    s.add_argument("--kind", choices=PAGES)
    s.add_argument("--limit", type=int, default=12)
    s.add_argument("--catalog", type=Path, default=DEFAULT)
    r = sub.add_parser("refresh", help="Ten sequential requests including robots.txt; no images or gallery crawl")
    r.add_argument("--output", type=Path, required=True, help="Write to a task workspace, review, then replace the installed catalog if wanted")
    args = p.parse_args()
    if args.command == "refresh":
        refresh(args.output)
    else:
        if not 1 <= args.limit <= 200:
            p.error("--limit must be between 1 and 200")
        print(json.dumps(find(json.loads(args.catalog.read_text()), args.query, args.kind, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
