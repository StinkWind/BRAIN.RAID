import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from assessed_notify import record_assessment, dispatch

class AssessmentNotificationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.job = "EXAMPLE-1"
        self.receipt = self.root / "receipt-EXAMPLE-1-1.json"
        self.write(self.receipt.name, {"id": self.job, "attempt": 1, "assessment": "pending", "delivery": "pending", "handover_sha256": "a"*64, "artifacts": {"report.md": "b"*64}})
        self.policy = {"enabled": True, "isolation_verified": True, "worker_uids": [os.getuid()+1], "channels": ["email"], "smtp": {"host": "mail.example.invalid", "port": 465, "mode": "ssl", "username": "fixture", "sender": "sender@example.invalid", "recipient": "owner@example.invalid"}}

    def write(self, name, obj):
        path = self.root / name
        path.write_text(json.dumps(obj))
        path.chmod(0o600)

    def record(self, outcome="ACCEPT"):
        return record_assessment(self.root, self.job, 1, outcome)

    def run_dispatch(self, send=False):
        return dispatch(self.root, self.job, 1, send=send)

    def configure(self):
        self.write("sender.json", self.policy)
        secret = self.root / "smtp-password"
        secret.write_text("fixture-not-real")
        secret.chmod(0o600)

    def test_handover_alone_never_sends(self):
        self.configure()
        with patch("assessed_notify.smtp_transport") as sender:
            with self.assertRaises(FileNotFoundError):
                self.run_dispatch(True)
            sender.assert_not_called()

    def test_dry_run_without_configuration(self):
        self.record()
        self.assertEqual(self.run_dispatch(), {"state":"DRY_RUN","outcome":"ACCEPT"})

    def test_review_to_send_and_duplicate(self):
        self.record()
        self.configure()
        transport = Mock()
        with patch("assessed_notify.smtp_transport", return_value=transport) as factory:
            self.assertEqual(self.run_dispatch(True), {"email":"SUBMITTED"})
            self.assertEqual(self.run_dispatch(True), {"email":"ALREADY_CLAIMED"})
            self.assertEqual(factory.call_args.kwargs["recipient"], "owner@example.invalid")
            transport.assert_called_once()

    def test_disabled_or_same_uid_refused(self):
        self.record()
        for changes in ({"enabled":False}, {"isolation_verified":False}, {"worker_uids":[os.getuid()]}):
            original=self.policy.copy()
            self.policy.update(changes)
            self.configure()
            with patch("assessed_notify.smtp_transport") as sender:
                with self.assertRaises(ValueError):
                    self.run_dispatch(True)
                sender.assert_not_called()
            self.policy=original

    def test_insecure_configuration_refused(self):
        self.record()
        self.configure()
        (self.root/"sender.json").chmod(0o644)
        with self.assertRaises(ValueError):
            self.run_dispatch(True)

    def test_conflicting_verdict_refused(self):
        self.record()
        self.record()
        with self.assertRaises(ValueError):
            self.record("REVISE")

    def test_changed_receipt_refused(self):
        self.record()
        self.write(self.receipt.name, {"changed": True})
        with self.assertRaises(ValueError):
            self.run_dispatch()

    def test_blocker_needs_no_worker_receipt(self):
        self.receipt.unlink()
        self.record("BLOCKED")
        self.assertEqual(self.run_dispatch()["outcome"],"BLOCKED")

    def test_symlinked_password_refused(self):
        self.record()
        self.configure()
        secret=self.root/"smtp-password"
        secret.unlink()
        secret.symlink_to(self.root/"sender.json")
        with patch("assessed_notify.smtp_transport") as sender:
            with self.assertRaises(OSError):
                self.run_dispatch(True)
            sender.assert_not_called()

    def test_malformed_receipt_refused(self):
        original = json.loads(self.receipt.read_text())
        for changes in ({"artifacts": "not-a-map"}, {"handover_sha256": "bad"}, {"artifacts": {"../report": "b"*64}}, {"artifacts": {"report.md": "bad"}}, {"delivery": "sent"}, {"extra": True}):
            self.write(self.receipt.name, dict(original, **changes))
            with self.assertRaises(ValueError):
                self.record()

if __name__ == "__main__":
    unittest.main()
