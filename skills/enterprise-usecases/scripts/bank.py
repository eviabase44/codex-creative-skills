#!/usr/bin/env python3
"""Read the Enterprise usecases snapshot without extracting it or contacting a service."""
import argparse
import json
from pathlib import Path
import re
from zipfile import ZipFile

ASSETS = Path(__file__).resolve().parents[1] / "assets"
PACKAGE = ASSETS / "example-bank.json"


def load_bank(path):
    if path.suffix.lower() == ".zip":
        with ZipFile(path) as archive:
            bank = json.loads(archive.read("enterprise-ugc-bank.json"))
            flags = json.loads(archive.read("qa-report.json")).get("editorial_flags", {}) if "qa-report.json" in archive.namelist() else bank.get("editorial_flags", {})
    else:
        bank = json.loads(path.read_text(encoding="utf-8"))
        flags = bank.get("editorial_flags", {})
    return bank, flags


def normal(s):
    return " ".join(re.findall(r"\w+", s.casefold().replace("’", "'")))


def verify(bank, flags):
    def require(value, field):
        if not value:
            raise SystemExit("Verification failed for " + field)

    rows = bank["records"]
    require(rows and bank["bank_id"], "nonempty bank")
    require(len({r["story_id"] for r in rows}) == len({r["script_id"] for r in rows}) == len(rows), "unique IDs")
    require(set(flags) <= {r["script_id"] for r in rows}, "editorial flags")
    for r in rows:
        sid = r["script_id"]
        require(r["tldr"] == r["story_description"] and r["build_prompt"]
                and r["prototype_brief"]["on_screen_task"], sid)
        require([h["id"] for h in r["hooks"]] == ["A", "B"], sid)
        for h in r["hooks"]:
            require(h["target_seconds"] == 5 and h["text"] in r["scripts"][h["id"]], sid)

    print(json.dumps(dict(verified=True, records=len(rows), cases=len({r["use_case_id"] for r in rows}), editorial_flags=flags)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Phrase in titles, descriptions, hooks, scripts or tasks")
    parser.add_argument("--id", action="append", default=[], help="Use case, script or story ID. Repeat for several.")
    parser.add_argument("--department", default="", help="Department name or substring")
    parser.add_argument("--writer", default="", help="Average Joe or Convo 2")
    parser.add_argument("--product", choices=["app", "website", "agent"])
    parser.add_argument("--hook-type", default="", help="Type of either alternative opening")
    parser.add_argument("--view", choices=["cases", "brief", "hooks", "script", "record"], default="brief")
    parser.add_argument("--hook", choices=["A", "B"], help="Select the opening for script view")
    parser.add_argument("--limit", default=12, type=int, help="Maximum matches shown, 0 for all")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--bank", type=Path, default=PACKAGE, help="Local JSON or bank ZIP")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("Limit must be zero or positive")
    if args.hook and args.view != "script":
        parser.error("Use --hook with --view script")
    bank, flags = load_bank(args.bank)
    if args.verify:
        return verify(bank, flags)

    ids = {i.casefold() for i in args.id}
    writer = normal(args.writer).replace(" ", "")
    query = normal(args.query)
    department = normal(args.department)
    hook_type = normal(args.hook_type)
    matches = []
    for r in bank["records"]:
        if ids and ids.isdisjoint(r[k].casefold() for k in ("story_id", "script_id", "use_case_id")):
            continue
        if writer and writer != normal(r["writer_skill"]).replace(" ", ""):
            continue
        if args.product and r["product_type"] != args.product:
            continue
        if department not in normal(r["department"]):
            continue
        if hook_type and not any(hook_type == normal(h["type"]) for h in r["hooks"]
                                 if not args.hook or h["id"] == args.hook):
            continue
        fields = [r[k] for k in ("script_id", "story_id", "use_case_name", "title", "story_description",
                                  "department", "creator_role", "setting", "build_prompt")]
        fields.extend(r["scripts"].values())
        fields.append(r["prototype_brief"]["on_screen_task"])
        if query and not any(query in normal(value) for value in fields):
            continue
        matches.append(r)
    if args.view == "cases":
        matches = list({r["use_case_id"]: r for r in matches}.values())
    shown = matches[:args.limit or None]
    if args.view == "record":
        print(json.dumps({"bank_id": bank["bank_id"], "total_matches": len(matches),
                          "editorial_flags": {r["script_id"]: flags[r["script_id"]] for r in shown
                                              if r["script_id"] in flags},
                          "records": shown}, ensure_ascii=False, indent=2))
        return
    print(f"Showing {len(shown)} of {len(matches)} matches")
    for r in shown:
        if args.view == "cases":
            print(r["use_case_id"], r["department"], r["use_case_name"], sep=" · ")
            continue
        sid = r["script_id"]
        print(f"\n{sid} · {r['title']} · {r['writer_skill']} · {r['product_type']}")
        print(r["story_description"])
        if sid in flags:
            print("Review —", flags[sid])
        for h in r["hooks"]:
            if args.view == "hooks":
                print(f"{h['id']} · {h['type']} · ~{h['estimated_seconds']}s · {h['text']}")
            if args.view == "script" and (not args.hook or args.hook == h["id"]):
                print(f"\nHook {h['id']} · {h['type']}\n{r['scripts'][h['id']]}")


if __name__ == "__main__":
    main()
