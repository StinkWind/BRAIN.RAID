import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from handover import receive

class HandoverTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.work = base / "worker"
        self.work.mkdir()
        self.receipts = base / "supervisor"
        self.packet = dict(version=1, id="P01", attempt=1, status="complete", deliverables=["report.md"])

    def publish(self):
        (self.work / "report.md").write_text("2 + 2 = 4\n")
        (self.work / "handover.json").write_text(json.dumps(self.packet))

    def receive(self, code=0, expected=("report.md",)):
        return receive(self.work, self.receipts, "P01", 1, expected, code)[0]

    def test_process_exit_and_recovery(self):
        # Real subprocess, deterministic fixture, no AI provider.
        worker = '''import json, pathlib, os, sys
root = pathlib.Path(sys.argv[1])
(root / "report.md").write_text("2 + 2 = 4")
tmp = root / "handover.tmp"
tmp.write_text(sys.argv[2])
os.replace(tmp, root / "handover.json")
'''
        result = subprocess.run([sys.executable, "-c", worker, str(self.work), json.dumps(self.packet)], timeout=10, check=False)
        self.assertEqual(self.receive(result.returncode), "READY_FOR_EXAMINATION")
        self.assertEqual(self.receive(result.returncode), "DUPLICATE")
        self.assertEqual(json.loads((self.receipts / "P01-1.json").read_text())["assessment"], "pending")

    def test_no_handover(self):
        self.assertEqual(self.receive(), "BLOCKED")

    def test_wrong_id(self):
        self.packet["id"] = "decoy"
        self.publish()
        self.assertEqual(self.receive(), "BLOCKED")

    def test_wrong_attempt(self):
        self.packet["attempt"] = 2
        self.publish()
        self.assertEqual(self.receive(), "BLOCKED")

    def test_missing_report(self):
        self.publish()
        (self.work / "report.md").unlink()
        self.assertEqual(self.receive(), "BLOCKED")

    def test_nonzero_exit(self):
        self.publish()
        self.assertEqual(self.receive(1), "BLOCKED")

    def test_unknown_exit(self):
        self.publish()
        self.assertEqual(self.receive(None), "BLOCKED")

    def test_conflicting_replay(self):
        self.publish()
        self.assertEqual(self.receive(), "READY_FOR_EXAMINATION")
        (self.work / "report.md").write_text("different evidence")
        self.assertEqual(self.receive(), "BLOCKED")

    def test_traversal(self):
        self.packet["deliverables"] = ["../secret"]
        self.publish()
        self.assertEqual(self.receive(expected=("../secret",)), "BLOCKED")

    def test_symlink(self):
        self.publish()
        (self.work / "report.md").unlink()
        (self.work / "report.md").symlink_to(self.work / "handover.json")
        self.assertEqual(self.receive(), "BLOCKED")

    def test_empty_report(self):
        self.publish()
        (self.work / "report.md").write_text(" ")
        self.assertEqual(self.receive(), "BLOCKED")

    def test_corrupt_receipt(self):
        self.publish()
        self.receipts.mkdir(mode=0o700)
        (self.receipts / "P01-1.json").write_text("{")
        self.assertEqual(self.receive(), "BLOCKED")

    def test_noninteger_exit(self):
        self.publish()
        for code in (False, 0.0, "0"):
            self.assertEqual(self.receive(code), "BLOCKED")

    def test_malformed_expected(self):
        self.publish()
        for names in ([[ "report.md" ]], "report.md", [None], ["report.md", "report.md"], ["handover.json"]):
            self.assertEqual(self.receive(expected=names), "BLOCKED")

    def test_worker_controlled_receipt_directory(self):
        self.publish()
        for target in (self.work, self.work/"receipts", self.work.parent):
            self.assertEqual(receive(self.work, target, "P01", 1, ("report.md",), 0)[0], "BLOCKED")

    def test_insecure_receipt_directory(self):
        self.publish()
        self.receipts.mkdir(mode=0o755)
        self.assertEqual(self.receive(), "BLOCKED")

    def test_symlink_receipt_directory(self):
        self.publish()
        target = self.work.parent/"other"
        target.mkdir(mode=0o700)
        self.receipts.symlink_to(target, target_is_directory=True)
        self.assertEqual(self.receive(), "BLOCKED")

    def test_fifo_report(self):
        self.publish()
        path = self.work/"report.md"
        path.unlink()
        os.mkfifo(path)
        self.assertEqual(self.receive(), "BLOCKED")

    def test_hardlinked_report(self):
        self.publish()
        os.link(self.work/"report.md", self.work/"copy")
        self.assertEqual(self.receive(), "BLOCKED")

if __name__ == "__main__":
    unittest.main()
