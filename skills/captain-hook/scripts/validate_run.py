#!/usr/bin/env python3
"""Validate Captain Hook's automation contract, not its creative judgment."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import re
import sys

GATES = {"accuracy", "relevance", "hook_strength", "voice", "execution", "distinctness"}
KINDS = {"creative_source", "product_fact", "user_brief", "authentic_account", "offer"}
SCOPES = {
    "source_message": KINDS,
    "product_fact": {"product_fact", "user_brief"},
    "personal_result": {"authentic_account", "user_brief"},
    "offer": {"offer", "user_brief"},
}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def copy_words(value):
    # Contractions and ordinary hyphenated compounds count as one word.
    return re.findall(r"\w+(?:['’-]\w+)*", value.casefold().replace('’', "'"))


def approved_length_exception(value, profile):
    words = copy_words(value)
    for example in (profile or {}).get('approved_examples', []):
        if example.get('length_exception') is not True:
            continue
        variants = example.get('approved_realizations', [example.get('copy', '')])
        if example.get('kind') == 'template':
            marker = '[' + example.get('placeholder', '') + ']'
            for template in example.get('approved_templates', [example.get('copy', '')]):
                if marker not in template:
                    continue
                before, after = template.split(marker, 1)
                prefix, suffix = copy_words(before), copy_words(after)
                if (len(words) > len(prefix) + len(suffix)
                        and words[:len(prefix)] == prefix
                        and (not suffix or words[-len(suffix):] == suffix)):
                    return True
        elif any(words == copy_words(variant) for variant in variants):
            return True
    return False


def effective_rules(calibration, profile):
    return {**calibration.get('standing_user_rules', {}), **(profile or {}).get('rules', {})}


def branding_errors(value, calibration, profile):
    rules = effective_rules(calibration, profile)
    brand = rules.get('required_platform_name')
    if brand and len(re.findall(r'(?<!\w)' + re.escape(brand) + r'(?!\w)', value, re.I)) != 1:
        return ['primary hook must include ' + brand + ' exactly once in the selected branded mode']
    return []


def load_brand_linter(root):
    """Use the current installed canon's implementation, never a vocabulary fork."""
    path = Path(root) / 'scripts/brand_lint.py'
    spec = importlib.util.spec_from_file_location('captain_hook_current_brand_lint', path)
    if spec is None or spec.loader is None:
        raise ValueError('cannot load current brand linter')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    banned, swaps = module.load_data()
    return lambda copy: module.lint_text(copy, banned, swaps, include_fences=True)


def ruling_errors(value, calibration, profile):
    """Mechanical limits only; action, meaning and claim review remain editorial."""
    if not value.strip():
        return []
    errors = []
    rules = effective_rules(calibration, profile)
    if rules.get('no_question_hooks'):
        auxiliaries = r'(?:can|could|would|should|will|do|does|did|is|are|am|was|were|have|has|had)'
        subjects = r'(?:i|you|we|they|he|she|it|this|that|these|those|ai|one|my|your|our|an?|the)'
        interrogative = rf'^(?:{auxiliaries}\s+{subjects}\b|what\s+if\b|(?:what|why|how|when|where|who|which)\s+{auxiliaries}\b|ever\s+(?:wondered|wanted|thought|had|tried)\b)'
        if any(mark in value for mark in ('?', '？', '؟')) or re.match(interrogative, value.strip(' \"“”\''), re.I):
            errors.append('question hooks are prohibited by the standing user ruling')
    if re.search(r'\[[^\]]+\]|\b(?:app/website/tool|a/an|website/app)\b', value, re.I):
        errors.append('resolve hook template placeholders/alternatives before delivery')
    if '`' in value:
        errors.append('hook copy must be plain spoken/displayed text, not a code literal')
    limit = rules.get('new_hook_max_words')
    if type(limit) is int and len(copy_words(value)) > limit and not approved_length_exception(value, profile):
        errors.append(f'new hooks must have at most {limit} words unless the exact longer wording/template is explicitly approved')
    for name in rules.get('promoted_platform_names_excluded_from_hook', []):
        if re.search(r'(?<!\w)' + re.escape(name) + r'(?!\w)', value, re.I):
            errors.append('promoted platform name must stay out of hook copy: ' + name)
    words = copy_words(value)
    # A brand suffix does not rescue a line the user already rejected.
    unbranded = words[:-2] if len(words) >= 2 and words[-2] in {'with', 'on', 'using'} and words[-1] == 'base44' else words
    for current in calibration.get('profiles', []):
        if any(unbranded == copy_words(example['copy']) or words == copy_words(example['copy']) for example in current.get('rejected_examples', [])):
            errors.append('copy matches an explicitly user-rejected hook')
    return errors


def validate(data, calibration, banned=None, banned_path=None, lint_reports=None):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    check(isinstance(data, dict), "run must be an object")
    if not isinstance(data, dict):
        return errors
    check(data.get("schema_version") == "2.0", "schema_version must be 2.0")
    status = data.get("status")
    check(status in {"ready", "partial", "held"}, "invalid status")
    count = data.get("requested_count")
    check(type(count) is int and count > 0, "requested_count must be a positive integer")
    check(data.get("format") in {"video", "copy"}, "format must be video or copy")
    check(type(data.get("profile_match")) is bool, "profile_match must be boolean")
    check(type(data.get("canon_loaded")) is bool, "canon_loaded must be boolean")
    check("profile_id" in data and "canon_root" in data, "missing dependency fields")
    method = data.get("review_method")
    check(method in {"separate_agent", "separate_pass", "not_run"}, "invalid review_method")
    check("reviewer_id" in data, "reviewer_id required (null when not applicable)")
    if method == "separate_agent":
        check(nonempty(data.get("reviewer_id")), "separate_agent needs reviewer_id")
    else:
        check(data.get("reviewer_id") is None, "reviewer_id must be null without separate agent")
    brief = data.get("brief")
    check(isinstance(brief, dict), "brief must be an object")
    brief = brief if isinstance(brief, dict) else {}
    for key in ("audience", "primary_promise", "body_entry"):
        check(nonempty(brief.get(key)), "brief." + key + " required")
    duration = brief.get("opening_seconds")
    check(number(duration) and duration > 0, "brief.opening_seconds must be positive")
    sources = data.get("sources")
    check(isinstance(sources, list), "sources must be an array")
    source_map = {}
    for source in sources if isinstance(sources, list) else []:
        if not isinstance(source, dict):
            errors.append("source must be an object")
            continue
        sid = source.get("id")
        if not nonempty(sid):
            errors.append("source id required")
            continue
        check(sid not in source_map, "duplicate source id: " + sid)
        source_map[sid] = source
        for key in ("locator", "evidence"):
            check(nonempty(source.get(key)), "source " + sid + ": missing " + key)
        check(source.get("kind") in KINDS, "source " + sid + ": invalid kind")
        check(type(source.get("inspected")) is bool, "source inspected must be boolean")
    hooks = data.get("hooks")
    check(isinstance(hooks, list), "hooks must be an array")
    hooks = hooks if isinstance(hooks, list) else []
    if type(count) is int and count > 0:
        check(len(hooks) <= count, "more hooks than requested")
        expected = "ready" if len(hooks) == count else "partial" if hooks else "held"
        check(status == expected, "status inconsistent with selected count")
    reason = data.get("shortfall_reason")
    check(reason == "" if status == "ready" else nonempty(reason), "shortfall_reason inconsistent with status")
    profiles = {p["id"]: p for p in calibration.get("profiles", [])}
    profile = profiles.get(data.get("profile_id"))
    approved = {e["id"] for e in profile.get("approved_examples", [])} if profile else set()
    brand_lint = None
    if hooks:
        check(profile is not None and len(approved) >= 2, "selected hooks need a calibrated profile")
        check(data.get("profile_match") is True, "profile must match the brief")
        check(data.get("canon_loaded") is True, "current canon must be loaded")
        check(method != "not_run", "selected hooks require a review")
        root = data.get("canon_root")
        if nonempty(root):
            for relative in (
                'brands/base44/brand-voice-guide.md', 'brands/base44/RULES.md',
                'brands/base44/banned-words.md', 'brands/base44/banned-words.json',
                'brands/base44/word-swaps.json', 'brands/base44/glossary.md',
                'skills/base44-content-editor/SKILL.md', 'scripts/brand_lint.py',
            ):
                check((Path(root) / relative).is_file(), "missing current canon file: " + relative)
            if banned_path is not None:
                check(banned_path.resolve() == (Path(root) / "brands/base44/banned-words.json").resolve(), "banned vocabulary must come from declared canon root")
            try:
                brand_lint = load_brand_linter(root)
            except (OSError, ValueError, TypeError, KeyError, AttributeError, ImportError) as error:
                errors.append('current brand linter unavailable: ' + str(error))
        else:
            errors.append("canon_root required for selected hooks")
    ids, copies = set(), set()
    for index, hook in enumerate(hooks, 1):
        tag = "hook " + str(index) + ": "
        if not isinstance(hook, dict):
            errors.append(tag + "must be object")
            continue
        hid = hook.get("id")
        check(nonempty(hid), tag + "id required")
        if nonempty(hid):
            check(hid not in ids, tag + "duplicate id")
            ids.add(hid)
        vo, screen = hook.get("vo"), hook.get("screen")
        check(isinstance(vo, str) and isinstance(screen, str), tag + "vo/screen must be strings")
        vo = vo if isinstance(vo, str) else ""
        screen = screen if isinstance(screen, str) else ""
        check(nonempty(vo) or nonempty(screen), tag + "empty copy")
        for label, value in (("vo", vo), ("screen", screen)):
            errors.extend(tag + label + ": " + error for error in ruling_errors(value, calibration, profile))
            if value.strip() and brand_lint:
                report = brand_lint(value)
                if lint_reports is not None:
                    lint_reports.append({'hook_id': hid, 'field': label, **report})
                for failure in report['failed_checks']:
                    errors.append(tag + label + ': brand ' + failure['check'] + ': ' + failure['detail'])
        errors.extend(tag + error for error in branding_errors(vo or screen, calibration, profile))
        normalized = " ".join(re.findall(r"\w+", (vo or screen).casefold()))
        check(normalized not in copies, tag + "duplicate copy")
        copies.add(normalized)
        for key in ("meaning", "risk"):
            check(nonempty(hook.get(key)), tag + key + " required")
        benchmarks = hook.get("benchmark_ids")
        check(isinstance(benchmarks, list) and bool(benchmarks) and all(isinstance(b, str) and b in approved for b in benchmarks), tag + "invalid approved benchmark reference")
        claims = hook.get("claims")
        check(isinstance(claims, list) and bool(claims), tag + "claim ledger required")
        for claim in claims if isinstance(claims, list) else []:
            if not isinstance(claim, dict):
                errors.append(tag + "claim must be object")
                continue
            check(nonempty(claim.get("claim")), tag + "claim text required")
            sid = claim.get("source_id")
            source = source_map.get(sid) if isinstance(sid, str) else None
            check(source is not None and source.get("inspected") is True, tag + "claim references missing/uninspected source")
            check(claim.get("support") == "direct", tag + "only direct support is releasable")
            allowed = SCOPES.get(claim.get("scope"), set()) if isinstance(claim.get("scope"), str) else set()
            check(source is not None and source.get("kind") in allowed, tag + "claim scope exceeds source type")
        gates = hook.get("gates")
        check(isinstance(gates, dict) and set(gates) == GATES, tag + "six curation gates required")
        for gate in GATES:
            assessment = gates.get(gate) if isinstance(gates, dict) else None
            check(isinstance(assessment, dict) and assessment.get("decision") == "pass" and nonempty(assessment.get("reason")), tag + gate + " must pass with a reason")
        opening = hook.get("opening")
        if data.get("format") == "video":
            if not isinstance(opening, dict):
                errors.append(tag + "video opening required")
                continue
            for key in ("first_frame", "sound", "handoff"):
                check(nonempty(opening.get(key)), tag + "opening." + key + " required")
            estimated = opening.get("duration_seconds_estimate")
            check(number(estimated) and estimated > 0 and number(duration) and estimated <= duration, tag + "opening exceeds duration or has invalid estimate")
            override = opening.get("brand_timing_override")
            check("brand_timing_override" in opening and (override is None or nonempty(override)), tag + "brand_timing_override must be null or instruction")
            for key in ("visual_brand_seconds", "spoken_brand_seconds"):
                value = opening.get(key)
                nullable = key == "spoken_brand_seconds" or nonempty(override)
                check(key in opening and ((value is None and nullable) or (number(value) and number(duration) and 0 <= value <= duration)), tag + "invalid " + key)
            visual = opening.get("visual_brand_seconds")
            if not nonempty(override):
                check(number(visual) and visual <= 1, tag + "early visual brand required unless explicitly overridden")
                if vo.strip() and 'Base44' not in effective_rules(calibration, profile).get('promoted_platform_names_excluded_from_hook', []):
                    check(bool(re.search(r"\bbase44\b", vo, re.I)), tag + "spoken opening brand required unless explicitly overridden")
            spoken = opening.get("spoken_brand_seconds")
            if re.search(r"\bbase44\b", vo, re.I):
                check(number(spoken), tag + "spoken brand timing required for voiced Base44")
            elif not vo.strip():
                check(spoken is None, tag + "no-VO opening cannot declare spoken branding")
        else:
            check("opening" in hook and opening is None, tag + "copy format opening must be null")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--calibration", type=Path, default=Path(__file__).resolve().parents[1] / "references/calibration.json")
    parser.add_argument("--banned-words", type=Path)
    args = parser.parse_args()
    lint_reports = []
    try:
        data = json.loads(args.run.read_text())
        calibration = json.loads(args.calibration.read_text())
        banned = json.loads(args.banned_words.read_text()) if args.banned_words else None
        errors = validate(data, calibration, banned, args.banned_words, lint_reports)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        errors = ["invalid input: " + str(error)]
    if errors:
        print(json.dumps({"valid": False, "errors": errors, "brand_lint": lint_reports}, ensure_ascii=False))
        return 1
    print(json.dumps({"valid": True, "status": data["status"], "selected": len(data["hooks"]), "requested": data["requested_count"], "brand_lint": lint_reports, "scope": "contract and mechanical brand checks only; contextual warnings require editorial review; not creative, factual or human approval certification"}))
    return 0 if data["status"] == "ready" else 2


if __name__ == "__main__":
    sys.exit(main())
