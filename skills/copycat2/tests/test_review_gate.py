"""Synthetic-media tests of enforcement, not perceptual-fidelity evaluations."""
import copy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("review_gate", SKILL / "scripts/review_gate.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/FFprobe required")
class GateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        for name, fps, sound in (("source.mp4", 24, False), ("render.mp4", 12, True)):
            cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                   f"testsrc2=size=64x48:rate={fps}:duration=2"]
            if sound:
                cmd += ["-f", "lavfi", "-i", "sine=frequency=660:sample_rate=48000:duration=2"]
            cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-threads", "1"]
            if sound:
                cmd += ["-c:a", "aac"]
            subprocess.run(cmd + [str(cls.root / name)], check=True, capture_output=True)
        subprocess.run([sys.executable, str(SKILL / "scripts/analyze_reference.py"),
                        str(cls.root / "source.mp4"), "--out", str(cls.root / "analysis"),
                        "--metadata-only"], check=True, capture_output=True)
        cls.timing = json.loads((cls.root / "analysis/timing.json").read_text())
        (cls.root / "asset.txt").write_text("Synthetic test asset version one")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def ref(self, path):
        return {"path": path, "sha256": gate.digest(self.root / path)}

    def checks(self, names):
        return {name: {"status": "pass", "observation": "Synthetic unit-test attestation only."}
                for name in names}

    def setUp(self):
        (self.root / "asset.txt").write_text("Synthetic test asset version one")
        self.job = {
            "schema_version": 1,
            "source": {"media": self.ref("source.mp4"), "timing": self.ref("analysis/timing.json")},
            "target": {"width": 64, "height": 48, "fps": "12/1", "frames": 24, "audio": "required"},
            "constraints": ["Synthetic fixture: preserve timing while sampling at 12 fps."],
            "assets": [{"id": "asset", "role": "test text", **self.ref("asset.txt")}],
            "shots": [{"id": "s1", "role": "fixture", "output": [1, 24], "source": [1, 48],
                       "method": "tracked-replacement", "change": ["test content"],
                       "preserve": ["timing"], "risks": ["moving crop"], "assets": ["asset"]}],
            "proofs": [{"id": "p1", "covers": ["s1"], "coverage_reason": "One synthetic fixture shot.",
                        "risks_tested": ["moving crop"], "preview": self.ref("render.mp4"),
                        "comparison": self.ref("render.mp4"), "checks": self.checks(gate.CORE_CHECKS)}],
            "delivery": {"video": self.ref("render.mp4"), "comparison": self.ref("render.mp4"),
                         "checks": self.checks(gate.FINAL_CHECKS)}
        }
        self.rows = [{"output_frame": i + 1, "output_time": i / 12, "shot": "s1",
                      "source_frame": i * 2 + 1,
                      "source_time": self.timing["frames"][i * 2]["time_seconds"]} for i in range(24)]
        self.write_map()
        self.attest()

    def attest(self):
        current = gate.fingerprint(self.job)
        for record in self.job["proofs"] + [self.job["delivery"]]:
            record["contract_sha256"] = current

    def write_map(self):
        (self.root / "map.json").write_text(json.dumps({"frames": self.rows}))
        self.job["delivery"]["frame_map"] = self.ref("map.json")

    def validate(self, stage="delivery"):
        return gate.validate(self.job, self.root, stage)

    def blocked(self, pattern, stage="delivery"):
        with self.assertRaisesRegex(gate.GateError, pattern):
            self.validate(stage)

    def test_valid_encoded_delivery(self):
        self.assertEqual(self.validate()["status"], "pass")

    def test_missing_proof_blocks_production(self):
        self.job["proofs"] = []
        self.blocked("Missing moving proofs", "proof")

    def test_failed_motion_blocks_production(self):
        self.job["proofs"][0]["checks"]["temporal_continuity"]["status"] = "fail"
        self.blocked("temporal_continuity", "proof")

    def test_core_check_cannot_be_waived(self):
        self.job["proofs"][0]["checks"]["geometry"]["status"] = "not_applicable"
        self.blocked("geometry", "proof")

    def test_empty_observation_rejected(self):
        self.job["proofs"][0]["checks"]["content"]["observation"] = ""
        self.blocked("inspection observation", "proof")

    def test_untested_risk_rejected(self):
        self.job["proofs"][0]["risks_tested"] = []
        self.blocked("untested risks", "proof")

    def test_contract_change_invalidates_review(self):
        self.job["constraints"].append("Changed required imagery")
        self.blocked("stale proof contract", "proof")

    def test_asset_change_invalidates_review(self):
        (self.root / "asset.txt").write_text("different artwork")
        self.blocked("stale SHA-256", "proof")

    def test_forged_timing_source_rejected(self):
        altered = copy.deepcopy(self.timing)
        altered["summary"]["source_sha256"] = "0" * 64
        (self.root / "wrong-timing.json").write_text(json.dumps(altered))
        self.job["source"]["timing"] = self.ref("wrong-timing.json")
        self.attest()
        self.blocked("different or unidentified source", "proof")

    def test_native_reconstruction_requires_authorization(self):
        self.job["shots"][0]["method"] = "native-reconstruction"
        self.attest()
        self.blocked("authorization", "proof")

    def test_insert_has_null_source_mapping(self):
        self.job["shots"][0].update(method="insert", source=None, authorization="User requested an extra shot.")
        for row in self.rows:
            row.update(source_frame=None, source_time=None)
        self.write_map()
        self.attest()
        self.assertEqual(self.validate()["status"], "pass")

    def test_fabricated_insert_mapping_rejected(self):
        self.job["shots"][0].update(method="insert", source=None, authorization="User requested an extra shot.")
        self.attest()
        self.blocked("fabricated insert provenance")

    def test_uncovered_shot_rejected(self):
        self.job["shots"][0]["output"] = [1, 12]
        second = copy.deepcopy(self.job["shots"][0])
        second.update(id="s2", output=[13, 24])
        self.job["shots"].append(second)
        self.attest()
        self.blocked("no applicable passing proof", "proof")

    def test_missing_final_frame_rejected(self):
        self.rows.pop()
        self.write_map()
        self.blocked("Frame-map length")

    def test_duplicate_frame_rejected(self):
        self.rows[2]["output_frame"] = 2
        self.write_map()
        self.blocked("duplicate")

    def test_wrong_source_timestamp_rejected(self):
        self.rows[2]["source_time"] += 0.04
        self.write_map()
        self.blocked("wrong source timestamp")

    def test_stale_map_hash_rejected(self):
        (self.root / "map.json").write_text('{"frames": []}')
        self.blocked("stale SHA-256")

    def test_wrong_encoded_dimensions_rejected(self):
        self.job["target"]["width"] = 80
        self.attest()
        self.blocked("Encoded dimensions")

    def test_wrong_encoded_fps_rejected(self):
        self.job["target"]["fps"] = "24"
        for row in self.rows:
            row["output_time"] = (row["output_frame"] - 1) / 24
        self.write_map()
        self.attest()
        self.blocked("Encoded FPS")

    def test_audio_tail_mismatch_rejected(self):
        self.job["target"]["audio_end_seconds"] = 3
        self.attest()
        self.blocked("Audio tail")

    def test_story_cannot_be_waived(self):
        self.job["delivery"]["checks"]["story"]["status"] = "not_applicable"
        self.blocked("delivery/story")

    def test_explicit_timestamps_verified(self):
        self.job["target"].update(frame_times=[i / 12 for i in range(24)], duration_seconds=2)
        self.attest()
        self.assertEqual(self.validate()["status"], "pass")

    def test_irregular_encoded_timing_rejected(self):
        times = [i / 12 for i in range(24)]
        times[5] += 0.01
        self.job["target"].update(frame_times=times, duration_seconds=2)
        self.rows[5]["output_time"] = times[5]
        self.write_map()
        self.attest()
        self.blocked("Encoded cadence")


if __name__ == "__main__":
    unittest.main()
