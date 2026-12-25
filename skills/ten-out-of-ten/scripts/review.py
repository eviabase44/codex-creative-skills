#!/usr/bin/env python3
"""Evaluate one review. A logged 'retry' reserves one attempt, never submits a job."""
import argparse
import fcntl
import json
import math
import os
import re
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote, urlsplit

CAP = 2
RUBRIC = {"intent", "clarity", "fidelity", "craft", "fit"}
BASELINE = {"brief", "deliverable", "continuity_or_integrity", "use_permitted"}
DECISIONS = {"approve", "inspect", "repair", "retry", "hold"}
FLAGS = ("full_review", "independent_review", "can_repair", "retry_authorized",
         "repeated_failure")
FIELDS = ("asset_id", "slot", "kind", "goal", "checks", "criteria", "defects",
          "next_change", "retries_left") + FLAGS
GRADES = (0, 0.5, 1, 1.5, 2)
COMPLETE = {"complete", "completed", "succeeded", "success", "finished", "done", "ready", "local"}
PLACEHOLDERS = {"", "-", "?", "n/a", "na", "none", "null", "unknown", "tbd",
                "todo", "ok", "yes", "no", "pass", "passed", "fail", "failed",
                "good", "great", "perfect", "looks good", "approved", "verified",
                "checked", "done", "reviewed", "looks fine", "all good", "all checks passed",
                "no issues", "independent review", "10/10", "2/2", "retry", "try again", "rerun"}


def label(s):
    return " ".join(s.split()).casefold()


def substantive(s):
    # Filter obvious placeholders. The reviewers must verify factual accuracy.
    value = label(s).strip(".! ")
    chars = "".join(c for c in value if c.isalnum())
    return value not in PLACEHOLDERS and len(chars) >= 2 and chars.strip("x") != ""


def permission_check(name):
    # Recognize explicit rights labels, including music_rights and usage-permission.
    words = re.findall(r"[^\W_]+", label(name))
    return words == ["use", "permitted"] or bool(set(words) & {
        "rights", "copyright", "permission", "permissions", "consent",
        "license", "licenses", "licence", "licences", "licensing"
    })


def source_issue(source, card_dir):
    """Check only a declared local file. Never fetch or replay the result."""
    value = source.get("file")
    if value is None:
        return None
    if not isinstance(value, str):
        return "Provide a local path or leave source.file blank."
    value = value.strip()
    if not value or value.casefold() in {"inline", "embedded"}:
        return None
    try:
        uri = urlsplit(value)
        if uri.scheme == "file":
            if uri.netloc.casefold() not in ("", "localhost"):
                return "Use a local file path for a file URI."
            value = unquote(uri.path)
        elif (uri.scheme and value.startswith("://", len(uri.scheme))) or uri.scheme in {
                "data", "inline", "urn", "library", "blob"} or re.fullmatch(r"libfile_[\w-]+", value):
            return None
        path = Path(value).expanduser()
        if not path.is_absolute():
            base = Path(card_dir).absolute() if card_dir is not None else Path.cwd()
            # Older cards such as Full/Review.json record Full/take.mp4.
            candidate = base / path
            if path.parts[:1] == (base.name,) and not candidate.exists():
                candidate = base.parent / path
            path = candidate
        if path.is_file() and path.stat().st_size > 0 and os.access(path, os.R_OK):
            return None
    except (OSError, RuntimeError, ValueError):
        pass
    return "Verify source.file is a readable, nonempty local file."



def result(decision, score, *reasons, duplicate=False):
    return dict(decision=decision, score=score, reasons=list(reasons),
                exclude_from_edit=decision != "approve", duplicate=duplicate)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def defect_keys(card):
    keys = set()
    for field in ("defects", "defect_ids"):
        items = card.get(field, [])
        require(isinstance(items, list) and all(isinstance(v, str) for v in items),
                f"{field} must be an array of strings.")
        for value in items:
            if field == "defect_ids":
                key = label(value)
                require(any(c.isalnum() for c in key), "Provide a nonempty issue ID.")
            else:
                key = "".join(c for c in value.casefold() if c.isalnum())
            keys.add((field, key))
    return keys


def evaluate(review, used=0, retried=False, *, repeated=False, ceiling=CAP, card_dir=None):
    require(isinstance(review, dict), "Expected a JSON object.")
    missing = [f"Missing {k}" for k in FIELDS if k not in review and k != "independent_review"]
    failures = []
    for k in ("asset_id", "slot", "kind", "goal", "next_change"):
        value = review.get(k, "")
        require(isinstance(value, str), f"{k} must be a string.")
        if k in review and k != "next_change" and not value.strip():
            missing.append(f"Empty {k}")
    for k in FLAGS:
        require(k not in review or type(review[k]) is bool, f"{k} must be boolean.")
    left = review.get("retries_left", 0)
    require(type(left) is int and left >= 0, "retries_left must be a nonnegative integer.")
    if review.get("full_review") is False:
        missing.append("Full review is incomplete.")

    # Older local reviews have no job or status. An identified provider job
    # or any explicitly reported state needs positive completion evidence.
    source = review.get("source", {})
    require(isinstance(source, dict), "source must be an object.")
    if "status" in source or source.get("job_id"):
        status = source.get("status")
        if not isinstance(status, str) or label(status) not in COMPLETE:
            missing.append("Verify source completion before acting on this review.")

    issue = source_issue(source, card_dir)
    if issue:
        missing.append(issue)

    observations = review.get("check_evidence", {})
    require(isinstance(observations, dict), "check_evidence must be an object.")
    notes = {}
    for name, note in observations.items():
        require(isinstance(name, str) and label(name) and label(name) not in notes,
                "Use distinct, nonempty check_evidence names.")
        notes[label(name)] = note

    checks = review.get("checks", {})
    require(isinstance(checks, dict), "checks must be an object.")
    statuses = {}
    for name, state in checks.items():
        require(isinstance(name, str) and label(name) and label(name) not in statuses,
                "Use distinct, nonempty hard-check names.")
        statuses[label(name)] = state
        require(state in ("pass", "fail", "unknown"), f"Invalid status for {name}")
        note = notes.get(label(name))
        if state != "unknown" and (not isinstance(note, str) or not substantive(note)):
            missing.append(f"Need specific check_evidence for {name}.")
        if state == "unknown":
            missing.append(f"Unchecked: {name}")
        elif state == "fail":
            failures.append(f"Failed check: {name}")

    missing.extend(f"Missing hard check {k}." for k in sorted(BASELINE - statuses.keys()))

    # A failed hard check is actionable after full inspection. A subjective
    # rating alone remains provisional until independently reviewed.
    if "fail" not in statuses.values():
        evidence = review.get("independent_evidence")
        if (not review.get("independent_review") or not isinstance(evidence, str)
                or not substantive(evidence)):
            missing.append("Provisional score. Independent review with specific evidence required.")

    criteria = review.get("criteria", [])
    require(isinstance(criteria, list), "criteria must be an array.")
    seen = set()
    grades = []
    for i, item in enumerate(criteria, 1):
        require(isinstance(item, dict), f"Criterion {i} must be an object.")
        name = item.get("name", "")
        require(isinstance(name, str), f"Criterion {i} needs a string name.")
        seen.add(label(name))
        evidence = item.get("evidence", "")
        if not isinstance(evidence, str) or not substantive(evidence):
            missing.append(f"Need specific evidence for {name or i}.")
        grade = item.get("score")
        if grade is None:
            missing.append(f"Unrated: {name or i}")
        else:
            require(type(grade) in (int, float) and grade in GRADES,
                    f"Invalid score for {name or i}. Use 0, 0.5, 1, 1.5, 2 or null.")
            grades.append(grade)
            if grade < 2:
                failures.append(f"{name or i} scored {grade}/2.")
    if len(criteria) != 5 or seen != RUBRIC:
        missing.append("Rate Intent, Clarity, Fidelity, Craft and Fit exactly once each.")
    score = sum(grades) if len(criteria) == len(grades) == 5 else None

    defects = review.get("defects", [])
    defect_keys(review)  # Validate optional IDs even without a ledger.
    if (review.get("defect_ids") and not defects) or any(not substantive(d) for d in defects):
        missing.append("Describe each defect specifically.")
    failures.extend(f"Defect: {d}" for d in defects)
    if any(state == "fail" and permission_check(name) for name, state in statuses.items()):
        return result("hold", score, "Use is not permitted.", *failures, *missing)
    if missing:
        return result("inspect", score, *missing, *failures)
    if repeated or review["repeated_failure"]:
        reason = "Repeated defect in this slot." if repeated else "Repeated failure."
        return result("hold", score, *failures, reason)
    if not failures:
        return result("approve", score, "All checks passed. Both reviews complete, 10/10, no defects.")
    ids = review.get("defect_ids", [])
    if not defects or len(ids) != len(defects) or len({label(v) for v in ids}) != len(ids):
        return result("hold", score, *failures,
                      "Describe each defect and provide one distinct stable ID before repair or retry.")
    if review["can_repair"]:
        return result("repair", score, *failures, "Repair the existing asset and review again.")
    blockers = [reason for blocked, reason in (
        (not substantive(review["next_change"]), "Specify a targeted change."),
        (not review["retry_authorized"], "Retry not authorized."),
        (left == 0 or used >= ceiling, "Retry budget exhausted."),
        (used >= CAP, "Slot retry cap reached."),
        (retried, "A retry was already reserved for this asset in this slot."),
    ) if blocked]
    if blockers:
        return result("hold", score, *failures, *blockers)
    return result("retry", score, *failures, review["next_change"])


def unique_keys(items):
    obj = dict(items)
    require(len(obj) == len(items), "Duplicate JSON key.")
    return obj


def numbers(value, path=()):
    # Only criterion ratings are half points. Validate the original number
    # before converting it to float, including when reading back a ledger.
    if isinstance(value, Decimal):
        if path in (("criteria", None, "score"), ("review", "criteria", None, "score")):
            require(value in GRADES, "Only exact half-point ratings between 0 and 2 are valid.")
        value = float(value)
        require(math.isfinite(value), "Expected a finite JSON number.")
    elif isinstance(value, dict):
        return {k: numbers(v, path + (k,)) for k, v in value.items()}
    elif isinstance(value, list):
        return [numbers(v, path + (None,)) for v in value]
    return value


def parse(text):
    return numbers(json.loads(text, object_pairs_hook=unique_keys, parse_float=Decimal,
                              parse_constant=Decimal))


def record(stream, review, initial, *, card_dir=None):
    # Caller holds an exclusive lock across read, decision and append.
    stream.seek(0)
    used, ceiling = 0, CAP
    approved = retried = duplicate = repeated = False
    defects = defect_keys(review)
    for i, line in enumerate(stream, 1):
        entry = parse(line)
        require(line.endswith("\n") and isinstance(entry, dict)
                and isinstance(entry.get("review"), dict)
                and isinstance(entry.get("decision"), str)
                and entry["decision"] in DECISIONS, f"Invalid ledger row {i}.")
        old = entry["review"]
        require(all(isinstance(old.get(k), str) and old[k].strip()
                    for k in ("asset_id", "slot")), f"Missing identity in ledger row {i}.")
        if label(old["slot"]) != label(review["slot"]):
            continue
        duplicate |= old == review
        approved |= entry["decision"] == "approve"
        if entry["decision"] in ("repair", "retry"):
            require("defects" in old, f"Missing defects in ledger row {i}.")
            repeated |= bool(defects & defect_keys(old))
        # retries_left is measured before that card's action. Convert it to
        # a lifetime slot limit before counting the reservation, never raise it.
        left = old.get("retries_left")
        if old.get("retry_authorized") is True and left is not None:
            require(type(left) is int and left >= 0, f"Invalid budget in ledger row {i}.")
            ceiling = min(ceiling, used + left)
        if entry["decision"] == "retry":
            require(old.get("retry_authorized") is True and type(left) is int and left > 0,
                    f"Invalid retry authorization in ledger row {i}.")
            used += 1
            retried |= old["asset_id"].strip() == review["asset_id"].strip()
    if duplicate:
        return result("hold", initial["score"], "Duplicate submission. Ledger unchanged.",
                      duplicate=True)
    outcome = evaluate(review, used, retried, repeated=repeated, ceiling=ceiling, card_dir=card_dir)
    if approved and outcome["decision"] == "retry":
        outcome = result("hold", outcome["score"], "This slot already has an approved take.",
                         *outcome["reasons"])
    stream.seek(0, 2)
    stream.write(json.dumps(dict(review=review, **outcome), sort_keys=True) + "\n")
    stream.flush()
    return outcome


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("--log", type=Path)
    args = parser.parse_args(argv)
    try:
        review = parse(args.review.read_text(encoding="utf-8"))
        outcome = evaluate(review, card_dir=args.review.parent)
        if args.log and all(review.get(k, "").strip() for k in ("slot", "asset_id")):
            with args.log.open("a+", encoding="utf-8") as stream:
                fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
                outcome = record(stream, review, outcome, card_dir=args.review.parent)
        elif outcome["decision"] == "retry":
            outcome = result("hold", outcome["score"], "A retry requires --log with the project ledger.",
                             *outcome["reasons"])
        print(json.dumps(outcome, sort_keys=True))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as error:
        print(json.dumps(result("hold", None, str(error)), sort_keys=True))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
