"""Runner guards tested only with temporary fake children, never physics reruns."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

RUNNER_PATH = Path(__file__).resolve().parents[1] / "scripts/reproduce.py"
SPEC = importlib.util.spec_from_file_location("swg_reproduce", RUNNER_PATH)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)

GOOD_CHILD = '''import argparse
import json
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument("--output", required=True)
args = parser.parse_args()
Path(args.output).write_text(json.dumps({"fixture": True}) + "\\n")
'''
FAIL_CHILD = 'raise SystemExit(7)\n'


class ReproduceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "scripts").mkdir()
        (self.root / "scripts/reproduce.py").write_bytes(RUNNER_PATH.read_bytes())
        for _, name, _ in runner.SUITES:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(GOOD_CHILD)
        self.trace = self.root / runner.SUITES[0][1]
        self.environment = patch.dict(os.environ, {}, clear=False)
        self.environment.start()
        self.addCleanup(self.environment.stop)
        os.environ.pop("SWG_STOP", None)

    def run_once(self, name="first", repair_reason=None, timeout_seconds=2):
        return runner.reproduce(self.root, "run-output/" + name, repair_reason, timeout_seconds)

    def ledger(self):
        return json.loads((self.root / "run-output/attempts.json").read_text())

    def assert_rejected(self, name="next", reason=None):
        with self.assertRaises(runner.Rejected):
            self.run_once(name, reason)

    def test_01_fresh_outputs_preserve_all_baseline_sources_and_results(self):
        baseline = self.root / "experiments/trace/results/reference.json"
        baseline.parent.mkdir()
        baseline.write_text('{"preserved":true}\n')
        before_code = runner.code_snapshot(self.root)
        before_baseline = hashlib.sha256(baseline.read_bytes()).hexdigest()
        receipt = self.run_once()
        self.assertEqual(receipt["status"], "succeeded")
        self.assertEqual(len(receipt["suites"]), 3)
        for _, _, result_name in runner.SUITES:
            self.assertTrue((self.root / "run-output/first" / result_name).is_file())
        self.assertEqual(runner.code_snapshot(self.root), before_code)
        self.assertEqual(hashlib.sha256(baseline.read_bytes()).hexdigest(), before_baseline)
        self.assertEqual(len(self.ledger()["attempts"]), 1)
        self.assertFalse((self.root / "run-output/.reproduce.lock").exists())

    def test_02_collision_never_overwrites_or_consumes_attempt(self):
        destination = self.root / "run-output/first"
        destination.mkdir(parents=True)
        marker = destination / "keep.txt"
        marker.write_text("existing output")
        self.assert_rejected("first")
        self.assertEqual(marker.read_text(), "existing output")
        self.assertFalse((self.root / "run-output/attempts.json").exists())

    def test_03_all_root_stop_switches_block_before_attempt(self):
        for name in runner.STOP_FILES:
            flag = self.root / name
            flag.touch()
            with self.assertRaises(runner.Stopped):
                self.run_once()
            flag.unlink()
        with patch.dict(os.environ, {"SWG_STOP": "1"}):
            with self.assertRaises(runner.Stopped):
                self.run_once()
        self.assertFalse((self.root / "run-output").exists())

    def test_04_stop_between_suites_keeps_partial_receipt_and_blocks_next_child(self):
        self.trace.write_text(GOOD_CHILD + 'Path("STOP_RESEARCH").touch()\n')
        receipt = self.run_once()
        self.assertEqual(receipt["status"], "stopped")
        self.assertEqual(receipt["exit_code"], 130)
        self.assertEqual(len(receipt["suites"]), 1)
        self.assertFalse((self.root / "run-output/first/physics_baseline_results.json").exists())
        self.assertEqual(self.ledger()["attempts"][0]["status"], "stopped")

    def test_05_timeout_is_nonzero_and_persisted_without_next_suite(self):
        self.trace.write_text('import time\ntime.sleep(5)\n')
        receipt = self.run_once(timeout_seconds=0.05)
        self.assertEqual(receipt["status"], "failed")
        self.assertEqual(receipt["exit_code"], 124)
        self.assertEqual(receipt["suites"][0]["status"], "timeout")
        self.assertEqual(len(receipt["suites"]), 1)
        self.assertEqual(self.ledger()["attempts"][0]["exit_code"], 124)
        with self.assertRaises(runner.Rejected):
            runner.reproduce(self.root, "run-output/overlong", timeout_seconds=31)

    def test_06_existing_foreign_lock_is_not_removed(self):
        run_root = self.root / "run-output"
        run_root.mkdir()
        lock = run_root / ".reproduce.lock"
        lock.write_text("foreign owner")
        self.assert_rejected()
        self.assertEqual(lock.read_text(), "foreign owner")
        self.assertFalse((run_root / "attempts.json").exists())

    def test_07_output_traversal_absolute_paths_and_symlink_root_are_rejected(self):
        for output in ("../elsewhere", "run-output/../name", "run-output/name/child", "run-output/.hidden", "run-output/name.json", str(self.root / "run-output/absolute")):
            with self.assertRaises(runner.Rejected):
                runner.reproduce(self.root, output)
        with tempfile.TemporaryDirectory() as external:
            (self.root / "run-output").symlink_to(external, target_is_directory=True)
            self.assert_rejected()
            self.assertFalse(list(Path(external).iterdir()))

    def test_08_corrective_run_needs_failure_changed_code_and_repair_reason(self):
        self.trace.write_text(FAIL_CHILD)
        first = self.run_once("initial")
        self.assertEqual(first["exit_code"], 7)
        self.assert_rejected("new_name", "Reason alone cannot bypass unchanged code")
        self.trace.write_text(GOOD_CHILD)
        self.assert_rejected("changed_without_reason")
        corrected = self.run_once("corrected", "Fix fake child's intentional nonzero exit; no physics rerun")
        self.assertEqual(corrected["status"], "succeeded")
        self.assertEqual(len(self.ledger()["attempts"]), 2)
        self.assertNotEqual(first["code_digest"], corrected["code_digest"])
        self.assert_rejected("third", "Success closed the budget")

    def test_09_second_failed_attempt_exhausts_budget_across_new_names(self):
        self.trace.write_text(FAIL_CHILD)
        self.run_once("one")
        self.trace.write_text(FAIL_CHILD + "# changed fixture code\n")
        self.run_once("two", "Demonstrate the corrective-attempt guard with a changed failing fixture")
        self.trace.write_text(GOOD_CHILD)
        self.assert_rejected("three", "New name and changed code still cannot create a third attempt")
        self.assertEqual(len(self.ledger()["attempts"]), 2)

    def test_10_success_closes_budget_even_with_new_name_and_changed_code(self):
        self.run_once("complete")
        self.trace.write_text(GOOD_CHILD + "# changed after success\n")
        self.assert_rejected("different", "Changed code does not reopen a successful checkout budget")
        self.assertEqual(len(self.ledger()["attempts"]), 1)

    def test_11_missing_output_and_uncertain_or_corrupt_ledgers_fail_closed(self):
        self.trace.write_text('raise SystemExit(0)\n')
        receipt = self.run_once()
        self.assertEqual(receipt["status"], "failed")
        self.assertEqual(receipt["suites"][0]["status"], "missing_or_invalid_output")
        path = self.root / "run-output/attempts.json"
        ledger = self.ledger()
        ledger["attempts"][0].update(status="running", exit_code=None)
        path.write_text(json.dumps(ledger))
        self.trace.write_text(GOOD_CHILD)
        self.assert_rejected("uncertain", "A stale running record does not authorize a retry")
        path.write_text("not JSON")
        self.assert_rejected("corrupt", "A corrupt ledger cannot silently reset the budget")
        self.assertEqual(path.read_text(), "not JSON")

    def test_13_operator_environment_is_not_forwarded(self):
        self.trace.write_text(GOOD_CHILD + '\nimport os\nassert "SWG_SYNTHETIC_CREDENTIAL" not in os.environ\nassert "SSH_AUTH_SOCK" not in os.environ\nassert "PYTHONPATH" not in os.environ\n')
        with patch.dict(os.environ, {"SWG_SYNTHETIC_CREDENTIAL": "synthetic-only",
                                     "SSH_AUTH_SOCK": "synthetic-only", "PYTHONPATH": "synthetic-only"}):
            receipt = self.run_once()
        self.assertEqual(receipt["status"], "succeeded")

    def test_12_lock_replacement_by_foreign_owner_survives_our_cleanup(self):
        run_root = self.root / "run-output"
        run_root.mkdir()
        lock = run_root / ".reproduce.lock"
        with runner.checkout_lock(run_root):
            lock.unlink()
            lock.write_text("replacement owner")
        self.assertEqual(lock.read_text(), "replacement owner")


if __name__ == "__main__":
    unittest.main()
