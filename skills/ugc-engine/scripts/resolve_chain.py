#!/usr/bin/env python3
"""Read-only resolution of UGC Engine skills; no provider operations."""
import argparse
import json
import os
from pathlib import Path


def resolve(chain, codex_home, claude_home, marketing_root=None, pillar=None, separate_app_result=False):
    rows = []
    for skill in chain["skills"]:
        if skill["id"] in chain.get("excluded_skills", []):
            raise ValueError("Excluded skill is an active dependency: " + skill["id"])
        if skill["source"] == "marketing":
            if marketing_root:
                candidates = [marketing_root / "skills" / skill["id"] / "SKILL.md"]
            else:
                candidates = sorted((codex_home / "plugins" / "cache").glob(
                    f"base44-marketing/base44-marketing/*/skills/{skill['id']}/SKILL.md"))
        else:
            candidates = [codex_home / "skills" / skill["id"] / "SKILL.md",
                          claude_home / "skills" / skill["id"] / "SKILL.md"]
        found = [p.resolve() for p in candidates if p.is_file()]
        if skill["source"] == "personal" and found:
            found = found[:1]
        status = "resolved" if len(found) == 1 else "ambiguous" if found else "missing"
        required_for = skill.get("required_for", [])
        active_route = pillar is None or not required_for or pillar in required_for or (separate_app_result and "separate_app_result" in required_for)
        rows.append({**skill, "status": status, "paths": [str(p) for p in found],
                     "active_for_route": active_route,
                     "required_for_execution": bool(skill["required"] and active_route)})
    return {"name": chain["name"], "skills": rows,
            "excluded_skills": chain.get("excluded_skills", []),
            "tool_connections": "not_checked; verify with live provider at execution"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--marketing-root", type=Path,
                        help="Active Base44 Marketing root from the session skill catalog")
    parser.add_argument("--codex-home", type=Path,
                        default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    parser.add_argument("--claude-home", type=Path, default=Path.home() / ".claude")
    parser.add_argument("--pillar", choices=["Apps", "Websites", "Agent"],
                        help="Apply product-route conditional dependencies; omitted means audit all available skills")
    parser.add_argument("--separate-app-result", action="store_true",
                        help="Agent result contains a separate app and also needs App Design Library")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "references" / "chain.json"
    chain = json.loads(source.read_text(encoding="utf-8"))
    report = resolve(chain, args.codex_home.expanduser(), args.claude_home.expanduser(),
                     args.marketing_root.expanduser() if args.marketing_root else None,
                     args.pillar, args.separate_app_result)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for row in report["skills"]:
            suffix = " | ".join(row["paths"]) or "no readable skill file"
            print(f"{row['status'].upper():9} {row['id']}: {suffix}")
        print("Excluded, including nested calls: " + ", ".join(report["excluded_skills"]))
        print("Provider connections: not checked by this file resolver.")
    return int(any(s["required_for_execution"] and s["status"] != "resolved" for s in report["skills"]))


if __name__ == "__main__":
    raise SystemExit(main())
