"""Run python3 -B test_review.py. Temporary fixtures only. No network or real media."""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

import review


def checks(**changes):
    baseline = dict(brief="pass", deliverable="pass", continuity_or_integrity="pass",
                    use_permitted="pass")
    baseline.update(changes)
    return baseline


def sample(**changes):
    data = dict(asset_id="take-1", slot="Window 01", kind="video",
                goal="The viewer sees the bird in one continuous approach.",
                checks=checks(),
                check_evidence=dict(brief="The viewer crosses to the window in one move.",
                                    deliverable="Decoded 90 frames at 24 fps.",
                                    continuity_or_integrity="The bird stays on the sill.",
                                    use_permitted="User supplied this shot for private review.",
                                    sync="Latch closes on its click.",
                                    timing="Approach finishes on frame 90.",
                                    safety="An unshielded cable crosses the walkway."),
                criteria=[dict(name=n, score=2, evidence=e) for n, e in [
                    ("Intent", "Frames 30–90 show one approach."),
                    ("Clarity", "Eyes turn at frame 76."),
                    ("Fidelity", "Both mittens remain gray."),
                    ("Craft", "Latch aligns with frame 87."),
                    ("Fit", "The window frame stays vertical.")]],
                full_review=True, independent_review=True, defects=[],
                independent_evidence="Second review confirms a single approach through frame 90.",
                next_change="", can_repair=False, retry_authorized=False,
                retries_left=0, repeated_failure=False)
    data.update(changes)
    return data


def failed(**changes):
    data = sample(checks=checks(continuity_or_integrity="fail"), defects=["Bird disappears at frame 78."],
                  next_change="Keep bird visible through frame 90.", retry_authorized=True,
                  retries_left=2)
    data["check_evidence"]["continuity_or_integrity"] = "Bird disappears at frame 78."
    if changes.get("defects", data["defects"]):
        data["defect_ids"] = ["bird.visibility"]
    data.update(changes)
    return data


class ReviewTests(unittest.TestCase):
    def test_approval(self):
        out = review.evaluate(sample())
        self.assertEqual((out["decision"], out["score"], out["exclude_from_edit"]),
                         ("approve", 10, False))

    def test_required_names_and_checks(self):
        data = sample(checks=checks(sync="pass"))
        data["criteria"].reverse()
        for criterion in data["criteria"]:
            criterion["name"] = criterion["name"].upper()
        self.assertEqual(review.evaluate(data)["decision"], "approve")
        for name in ("lighting", "craft", ""):
            data["criteria"][0]["name"] = name
            self.assertEqual(review.evaluate(data)["decision"], "inspect")
        for key in checks():
            for card in [sample(), failed()]:
                del card["checks"][key]
                self.assertEqual(review.evaluate(card)["decision"], "inspect")

    def test_use_permission_overrides_repair_and_retry(self):
        for card in [sample(), failed(), failed(can_repair=True)]:
            card["checks"]["use_permitted"] = "fail"
            out = review.evaluate(card)
            self.assertEqual(out["decision"], "hold")
            self.assertTrue(out["exclude_from_edit"])

    def test_independent_evidence_required_except_for_hard_failure(self):
        for value in ("", None, 123, "Reviewed", "looks good", "  "):
            for card in [sample(), failed(checks=checks())]:
                card["independent_evidence"] = value
                self.assertEqual(review.evaluate(card)["decision"], "inspect")
        for card, expected in [(sample(), "inspect"), (failed(), "retry"),
                               (failed(can_repair=True), "repair")]:
            del card["independent_evidence"]
            self.assertEqual(review.evaluate(card)["decision"], expected)

    def test_defect_ids_survive_rewording(self):
        for first in (failed(), failed(can_repair=True)):
            ledger = io.StringIO()
            first["defects"] = ["The dial hands should be black."]
            first["defect_ids"] = ["dial.hands.color"]
            review.record(ledger, first, review.evaluate(first))
            second = failed(asset_id="replacement", defects=["Clock pointers turn green."],
                            defect_ids=["other", " DIAL.HANDS.COLOR "])
            out = review.record(ledger, second, review.evaluate(second))
            self.assertEqual(out["decision"], "hold")
            self.assertIn("Repeated defect in this slot.", out["reasons"])
        self.assertEqual(review.evaluate(sample(defect_ids=["dial.hands.color"]))["decision"], "inspect")
        for bad in ("string", None, [""], [None], ["..."]):
            with self.assertRaises(ValueError):
                review.evaluate(failed(defect_ids=bad))

    def test_exact_half_points(self):
        data = sample()
        data["criteria"][1]["score"] = 1.5
        out = review.evaluate(data)
        self.assertEqual((out["score"], out["decision"]), (9.5, "hold"))
        self.assertTrue(out["exclude_from_edit"])
        for grade in [True, "2", -1, 1.99, 2.5]:
            data["criteria"][1]["score"] = grade
            with self.assertRaises(ValueError):
                review.evaluate(data)
        for raw in ['{"offset":1e999}', '{"x":1,"x":1}',
                    '{"score":NaN}', '{"score":Infinity}']:
            with self.assertRaises(ValueError):
                review.parse(raw)

    def test_decimal_metadata_and_exact_criterion_scores(self):
        data = review.parse('{"score":9.5,"offset":-0.123,"metadata":{"score":8.75}}')
        self.assertEqual(data, {"score": 9.5, "offset": -0.123, "metadata": {"score": 8.75}})
        for grade in ["1.999999999999999999", "0.50000000000000001", "1e-400", "0.75"]:
            raw = '{"criteria":[{"score":' + grade + '}]}'
            for text in (raw, '{"review":' + raw + ',"score":9.5}'):
                with self.assertRaises(ValueError):
                    review.parse(text)

    def test_cli_decimal_ledger_and_retry_cap(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "review.json"
            log = Path(directory) / "ledger.jsonl"
            cmd = [sys.executable, "-I", "-B", review.__file__, str(source), "--log", str(log)]

            def submit(data):
                source.write_text(json.dumps(data), encoding="utf-8")
                run = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                return json.loads(run.stdout)

            source.write_text(json.dumps(failed()), encoding="utf-8")
            run = subprocess.run(cmd[:-2], check=True, capture_output=True, text=True)
            unlogged = json.loads(run.stdout)
            self.assertEqual(unlogged["decision"], "hold")
            self.assertIn("--log", unlogged["reasons"][0])
            self.assertFalse(log.exists())

            for i, (grade, decision) in enumerate([(1.5, "retry"), (0.5, "retry"), (1.5, "hold")]):
                defect, change = [
                    ("Bird disappears.", "Hold the bird through the end."),
                    ("Mitten turns red.", "Keep both mittens gray."),
                    ("Latch is silent.", "Restore latch sound."),
                ][i]
                data = failed(asset_id=f"attempt-{i}", retries_left=99, metadata={"seconds": 8.125},
                              defects=[defect], next_change=change,
                              defect_ids=[("bird.visibility", "mitten.color", "latch.sound")[i]])
                data["criteria"][0]["score"] = grade
                out = submit(data)
                self.assertEqual((out["score"], out["decision"]), (8 + grade, decision))
            self.assertIn("Slot retry cap reached.", out["reasons"])
            before = log.read_bytes()
            self.assertTrue(submit(data)["duplicate"])
            self.assertEqual(before, log.read_bytes())
            entries = [json.loads(line) for line in before.splitlines()]
            self.assertEqual([row["score"] for row in entries], [9.5, 8.5, 9.5])
            self.assertEqual([row["decision"] for row in entries], ["retry", "retry", "hold"])
            self.assertEqual(entries[0]["review"]["metadata"]["seconds"], 8.125)

    def test_missing_evidence_stops_even_authorized_retry(self):
        for key in review.FIELDS:
            data = failed()
            del data[key]
            expected = "retry" if key == "independent_review" else "inspect"
            self.assertEqual(review.evaluate(data)["decision"], expected, key)
        for data in [failed(checks={}), failed(checks=checks(timing="unknown")),
                     failed(full_review=False), sample(independent_review=False),
                     failed(defects=[" "]), failed(criteria=[])]:
            self.assertEqual(review.evaluate(data)["decision"], "inspect")
        for key, value in [("name", "motion"), ("evidence", ""), ("evidence", "Pass."),
                           ("evidence", None), ("score", None)]:
            data = failed()
            data["criteria"][2][key] = value
            out = review.evaluate(data)
            self.assertEqual(out["decision"], "inspect")
            self.assertEqual(out["score"], None if key == "score" else 10)

    def test_defect_or_failed_check_overrides_perfect_rating(self):
        for data in [sample(checks=checks(safety="fail")), sample(defects=["Frame 5 is blank."]),
                     sample(repeated_failure=True)]:
            self.assertEqual(review.evaluate(data)["decision"], "hold")
        self.assertEqual(review.evaluate(failed(can_repair=True))["decision"], "repair")
        self.assertEqual(review.evaluate(failed())["decision"], "retry")

    def test_retry_gates(self):
        for change in [dict(retries_left=0), dict(repeated_failure=True),
                       dict(retry_authorized=False), dict(defects=[]),
                       dict(next_change=""), dict(next_change="try again")]:
            self.assertEqual(review.evaluate(failed(**change))["decision"], "hold")
        for change in [dict(retries_left=True), dict(retries_left=-1),
                       dict(retry_authorized="true"), dict(defects="missing"),
                       dict(checks={"match": "maybe"})]:
            with self.assertRaises(ValueError):
                review.evaluate(failed(**change))

    def test_ledger_cap_and_repeated_asset(self):
        stream = io.StringIO()

        def submit(**changes):
            data = failed(retries_left=99, **changes)
            return review.record(stream, data, review.evaluate(data))

        self.assertEqual(submit()["decision"], "retry")
        first = stream.getvalue()
        duplicate = submit()
        self.assertTrue(duplicate["duplicate"])
        self.assertEqual(duplicate["decision"], "hold")
        self.assertEqual(first, stream.getvalue())
        self.assertEqual(submit(next_change="Extend the tracking shot.")["decision"], "hold")
        second = submit(asset_id="take-2", defects=["Lamp flickers."], next_change="Lock light.",
                        defect_ids=["lamp.exposure"])
        self.assertEqual(second["decision"], "retry")
        third = submit(asset_id="take-3", slot="  WINDOW  01 ", defects=["Boot changes color."],
                       next_change="Keep both boots black.", defect_ids=["boot.color"])
        self.assertEqual(third["decision"], "hold")
        self.assertIn("Slot retry cap reached.", third["reasons"])
        self.assertEqual(submit(asset_id="take-3", slot="Shop 02")["decision"], "retry")
        self.assertTrue(stream.getvalue().startswith(first))
        self.assertEqual(len(stream.getvalue().splitlines()), 5)

    def test_independent_review_only_waived_for_fully_inspected_hard_failure(self):
        for repair, expected in [(True, "repair"), (False, "retry")]:
            data = failed(independent_review=False, can_repair=repair)
            self.assertEqual(review.evaluate(data)["decision"], expected)
            data["full_review"] = False
            self.assertEqual(review.evaluate(data)["decision"], "inspect")
            data["full_review"] = True
            data["criteria"][0]["evidence"] = ""
            self.assertEqual(review.evaluate(data)["decision"], "inspect")
            subjective = failed(independent_review=False, can_repair=repair, checks=checks(timing="pass"))
            subjective["criteria"][0]["score"] = 1.5
            out = review.evaluate(subjective)
            self.assertEqual((out["decision"], out["score"]), ("inspect", 9.5))
            self.assertTrue(any("Provisional" in s for s in out["reasons"]))
            subjective["independent_review"] = True
            self.assertEqual(review.evaluate(subjective)["decision"], expected)
        perfect = sample()
        del perfect["independent_review"]
        self.assertEqual(review.evaluate(perfect)["decision"], "inspect")

    def test_repeat_stops_repair_and_retry(self):
        for first_repair in (True, False):
            for next_repair in (True, False):
                self.assertEqual(review.evaluate(failed(can_repair=next_repair,
                                                        repeated_failure=True))["decision"], "hold")
                ledger = io.StringIO()
                first = failed(can_repair=first_repair)
                prior = review.record(ledger, first, review.evaluate(first))
                self.assertEqual(prior["decision"], "repair" if first_repair else "retry")
                data = failed(asset_id="new", slot=" WINDOW   01 ", can_repair=next_repair,
                              defects=["New issue.", " Bird... DISAPPEARS at frame-78! "],
                              defect_ids=["other", "bird.visibility"])
                out = review.record(ledger, data, review.evaluate(data))
                self.assertEqual(out["decision"], "hold")
                self.assertIn("Repeated defect in this slot.", out["reasons"])
                data["slot"] = "Other project | Window 01"
                self.assertEqual(review.record(ledger, data, review.evaluate(data))["decision"],
                                 "repair" if next_repair else "retry")

    def test_authorized_ceiling_can_only_decrease(self):
        for stale in (1, 2, 99):
            ledger = io.StringIO()
            first = failed(retries_left=1)
            self.assertEqual(review.record(ledger, first, review.evaluate(first))["decision"], "retry")
            second = failed(asset_id="new", slot=" window    01 ", retries_left=stale,
                            defects=["Lamp flickers."], next_change="Lock the exposure.",
                            defect_ids=["lamp.exposure"])
            out = review.record(ledger, second, review.evaluate(second))
            self.assertEqual(out["decision"], "hold")
            self.assertIn("Retry budget exhausted.", out["reasons"])
        ledger = io.StringIO()
        for i, (left, expected) in enumerate([(2, "retry"), (1, "retry"), (1, "hold")]):
            card = failed(asset_id=str(i), retries_left=left,
                          defects=[["Silent latch.", "Blue bird.", "Missing shop."][i]],
                          defect_ids=[("latch.sound", "bird.color", "shop.visibility")[i]])
            self.assertEqual(review.record(ledger, card, review.evaluate(card))["decision"], expected)

    def test_new_evidence_permits_reinspection(self):
        ledger = io.StringIO()
        for flag, decision in [(False, "inspect"), (True, "approve")]:
            data = sample(independent_review=flag)
            out = review.record(ledger, data, review.evaluate(data))
            self.assertEqual(out["decision"], decision)

    def test_required_observations_per_check(self):
        for factory in (sample, failed):
            card = factory()
            del card["check_evidence"]
            self.assertEqual(review.evaluate(card)["decision"], "inspect")
            for value in (None, "  ", [], 0, False):
                card = factory()
                card["check_evidence"]["continuity_or_integrity"] = value
                self.assertEqual(review.evaluate(card)["decision"], "inspect")
        card = sample()
        card["checks"]["Cut timing"] = "pass"
        self.assertEqual(review.evaluate(card)["decision"], "inspect")
        card["check_evidence"][" CUT   timing "] = "00:00:03:18"
        self.assertEqual(review.evaluate(card)["decision"], "approve")
        card["check_evidence"]["cut timing"] = "00:00:03:18"
        with self.assertRaises(ValueError):
            review.evaluate(card)

    def test_unresolved_job_cannot_approve_repair_or_reserve(self):
        for status in ("pending", "RUNNING", "queued", "unknown", "error", "", None, False):
            for card in (sample(), failed(), failed(can_repair=True)):
                card["source"] = {"status":status}
                self.assertEqual(review.evaluate(card)["decision"], "inspect")
        self.assertEqual(review.evaluate(sample(source={"job_id":"job-1"}))["decision"], "inspect")
        for state in ("local", " COMPLETED ", "succeeded"):
            self.assertEqual(review.evaluate(sample(source={"status":state}))["decision"], "approve")
        ledger = io.StringIO()
        for status, expected in (("pending", "inspect"), ("completed", "retry")):
            card = failed(source={"status":status, "job_id":"job-2"}, retries_left=1)
            self.assertEqual(review.record(ledger, card, review.evaluate(card))["decision"], expected)

    def test_legacy_approval_blocks_same_slot_retry_only(self):
        old = sample()
        del old["check_evidence"]
        ledger = io.StringIO(json.dumps({"review":old, "decision":"approve"}) + "\n")
        for card, expected in ((failed(asset_id="alt", slot=" WINDOW  01 "), "hold"),
                               (sample(asset_id="alt-2"), "approve"),
                               (failed(asset_id="alt-3", slot="Shop 2"), "retry")):
            out = review.record(ledger, card, review.evaluate(card))
            self.assertEqual(out["decision"], expected)
            if expected == "hold":
                self.assertTrue(any("approved" in s for s in out["reasons"]))
        self.assertEqual([json.loads(line)["decision"] for line in ledger.getvalue().splitlines()],
                         ["approve", "hold", "approve", "retry"])

    def test_retry_requires_distinct_defect_ids(self):
        missing = failed()
        del missing["defect_ids"]
        self.assertEqual(review.evaluate(missing)["decision"], "hold")
        for ids in ([], ["bird"], ["bird"," BIRD "], ["bird","lamp","other"]):
            card = failed(defects=["Bird vanishes.", "Lamp flickers."], defect_ids=ids)
            self.assertEqual(review.evaluate(card)["decision"], "hold")
        card = failed(defects=["Bird vanishes.", "Lamp flickers."], defect_ids=["bird","lamp"])
        self.assertEqual(review.evaluate(card)["decision"], "retry")

    def test_placeholder_evidence_does_not_approve_or_reserve(self):
        for placeholder in ("x", "?", "OK.", " . ", "X-X", "good", "passed"):
            for make in (sample, failed):
                for target in ("check", "criterion", "independent"):
                    card = make()
                    if target == "check":
                        card["check_evidence"]["continuity_or_integrity"] = placeholder
                    elif target == "criterion":
                        card["criteria"][0]["evidence"] = placeholder
                    else:
                        card["independent_evidence"] = placeholder
                        card["checks"] = checks()  # subjective reviews need a second opinion
                    self.assertEqual(review.evaluate(card)["decision"], "inspect",
                                     (placeholder, target))
        card = sample()
        card["check_evidence"]["brief"] = "00:00:03:18"
        self.assertEqual(review.evaluate(card)["decision"], "approve")

    def test_missing_local_file_blocks_approval_repair_and_reservation(self):
        with tempfile.TemporaryDirectory() as folder:
            empty = Path(folder) / "empty.mp4"
            empty.touch()
            missing = Path(folder) / "missing.mp4"
            for path in (str(empty), folder, str(missing), missing.as_uri(), "missing.mp4", 7):
                for card in (sample(), failed(), failed(can_repair=True)):
                    card["source"] = {"file": path, "status": "completed"}
                    initial = review.evaluate(card, card_dir=folder)
                    self.assertEqual(initial["decision"], "inspect", path)
                    ledger = io.StringIO()
                    out = review.record(ledger, card, initial, card_dir=folder)
                    self.assertEqual(out["decision"], "inspect")
                    self.assertEqual(json.loads(ledger.getvalue())["decision"], "inspect")

    def test_local_source_relative_to_card_and_legacy_project_path(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / "Full"
            base.mkdir()
            media = base / "shot 1.txt"
            media.write_text("One bird on the sill.", encoding="utf-8")
            card_file = base / "Review.json"
            ledger = Path(folder) / "ledger.jsonl"
            for i, path in enumerate((media.name, "Full/" + media.name, str(media),
                                      media.as_uri(), "missing.mp4")):
                card = sample(asset_id=str(i), source={"status": "local", "file": path})
                card_file.write_text(json.dumps(card), encoding="utf-8")
                run = subprocess.run([sys.executable, "-I", "-B", review.__file__, str(card_file),
                                      "--log", str(ledger)], cwd=folder, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                expected = "inspect" if path == "missing.mp4" else "approve"
                self.assertEqual(json.loads(run.stdout)["decision"], expected, path)
                saved = json.loads(ledger.read_text().splitlines()[-1])
                self.assertEqual(saved["decision"], expected)
                self.assertEqual(saved["review"]["source"]["file"], path)

    def test_remote_inline_and_legacy_cards_still_work(self):
        for source in ({}, {"status": "local"}, {"status": "completed", "job_id": "j-1"},
                       {"file": ""}, {"file": "inline"}, {"file": "inline:result"},
                       {"file": "libfile_001"}, {"file": "library://project/asset"},
                       {"file": "https://example.invalid/clip.mp4"}):
            self.assertEqual(review.evaluate(sample(source=source))["decision"], "approve", source)
        card = sample(source={"status": "pending", "file": "library://project/asset"})
        self.assertEqual(review.evaluate(card)["decision"], "inspect")

    def test_explicit_permission_failure_overrides_baseline_pass(self):
        for key in ("RIGHTS", " Music_Rights ", "usage-permission", "copyright",
                    "commercial license", "permissions", "performer consent", "use permitted"):
            for card in (sample(), failed(), failed(can_repair=True)):
                card["checks"][key] = "fail"
                card["check_evidence"][key] = "The owner denied permission in writing."
                out = review.evaluate(card)
                self.assertEqual(out["decision"], "hold", key)
                self.assertIn("Use is not permitted.", out["reasons"])
        card = failed()
        card["checks"]["right hand"] = "fail"
        card["check_evidence"]["right hand"] = "Hand obscures the bird on frame 8."
        self.assertEqual(review.evaluate(card)["decision"], "retry")

    def test_repair_needs_stable_ids_before_a_reworded_repeat(self):
        for changes in ({"defect_ids": []}, {"defects": [], "defect_ids": []},
                        {"defects": ["Bird vanishes.", "Lamp blinks."], "defect_ids": ["bird"]},
                        {"defects": ["Bird vanishes.", "Lamp blinks."], "defect_ids": ["bird", " BIRD "]}):
            first = failed(can_repair=True, **changes)
            self.assertEqual(review.evaluate(first)["decision"], "hold")
        first = failed(can_repair=True)
        del first["defect_ids"]
        ledger = io.StringIO()
        self.assertEqual(review.record(ledger, first, review.evaluate(first))["decision"], "hold")
        first["defect_ids"] = ["bird.visibility"]
        self.assertEqual(review.record(ledger, first, review.evaluate(first))["decision"], "repair")
        repeated = failed(asset_id="replacement", defects=["No bird in the final ten frames."],
                          defect_ids=["BIRD.Visibility"])
        out = review.record(ledger, repeated, review.evaluate(repeated))
        self.assertEqual(out["decision"], "hold")
        self.assertIn("Repeated defect in this slot.", out["reasons"])

    def test_cli(self):
        for raw, status, expected in [(json.dumps(sample()), 0, "approve"),
                                      ("{", 2, "hold"), ("[]", 2, "hold")]:
            stdout = io.StringIO()
            with patch.object(Path, "read_text", return_value=raw), contextlib.redirect_stdout(stdout):
                self.assertEqual(review.main(["review.json"]), status)
            self.assertEqual(json.loads(stdout.getvalue())["decision"], expected)

    def test_cli_ledger_fails_closed(self):
        class Ledger(io.StringIO):
            def fileno(self):
                return 9

            def __exit__(self, *args):
                return None

        for contents, status, expected in [("", 0, "retry"), ("{broken", 2, "hold"),
                                           ("{}\n", 2, "hold")]:
            ledger = Ledger(contents)
            stdout = io.StringIO()
            with patch.object(Path, "read_text", return_value=json.dumps(failed())), \
                 patch.object(Path, "open", return_value=ledger), \
                 patch.object(review.fcntl, "flock") as lock, contextlib.redirect_stdout(stdout):
                self.assertEqual(review.main(["review.json", "--log", "ledger.jsonl"]), status)
                lock.assert_called_once_with(9, review.fcntl.LOCK_EX)
            self.assertEqual(json.loads(stdout.getvalue())["decision"], expected)
            if status:
                self.assertEqual(ledger.getvalue(), contents)
            else:
                self.assertEqual(json.loads(ledger.getvalue())["decision"], expected)


if __name__ == "__main__":
    unittest.main()
