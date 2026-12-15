import json
import pathlib
import tempfile
import unittest
from unittest.mock import Mock, patch
from notification import message_for, notify, smtp_transport, desktop_transport

class NotificationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name)

    def send(self, transport, channel="email"):
        return notify(self.root, "FIXTURE-1", 1, "ACCEPT", channel, transport)

    def test_dedup(self):
        send = Mock()
        self.assertEqual(self.send(send), "SUBMITTED")
        self.assertEqual(self.send(send), "ALREADY_CLAIMED")
        send.assert_called_once()
        self.assertEqual(json.loads(next(self.root.iterdir()).read_text())["state"], "SUBMITTED")

    def test_unknown_does_not_retry_or_log_secret(self):
        send = Mock(side_effect=RuntimeError("secret-not-to-log"))
        self.assertEqual(self.send(send), "UNKNOWN")
        self.assertEqual(self.send(send), "ALREADY_CLAIMED")
        send.assert_called_once()
        self.assertNotIn("secret-not-to-log", next(self.root.iterdir()).read_text())

    def test_interrupted_claim(self):
        (self.root / "FIXTURE-1-1-ACCEPT-email.json").write_text('{"state":"CLAIMED"}')
        send = Mock()
        self.assertEqual(self.send(send), "ALREADY_CLAIMED")
        send.assert_not_called()

    def test_combined_channels(self):
        send = Mock()
        self.assertEqual(self.send(send), "SUBMITTED")
        self.assertEqual(self.send(send, "desktop"), "SUBMITTED")
        self.assertEqual(send.call_count, 2)

    def test_invalid_identity_and_outcome(self):
        for job in ("../private", "A\nB", "x"*65):
            with self.assertRaises(ValueError):
                message_for(job, 1, "ACCEPT")
        with self.assertRaises(ValueError):
            message_for("FIXTURE", 1, "worker supplied arbitrary text")

    def test_private_dir_required(self):
        self.root.chmod(0o755)
        send = Mock()
        with self.assertRaises(ValueError):
            self.send(send)
        send.assert_not_called()

    def test_tls_and_fixed_recipient(self):
        with patch("notification.smtplib.SMTP_SSL") as smtp:
            client = smtp.return_value.__enter__.return_value
            client.send_message.return_value = {}
            send = smtp_transport("mail.example.invalid", 465, "ssl", "fixture", "not-real", "sender@example.invalid", "owner@example.invalid")
            self.assertEqual(self.send(send), "SUBMITTED")
            self.assertTrue(smtp.call_args.kwargs["context"].check_hostname)
            args = client.send_message.call_args
            self.assertEqual(args.kwargs["to_addrs"], ["owner@example.invalid"])
            self.assertNotIn("not-real", args.args[0].as_string())

    def test_starttls_precedes_login(self):
        with patch("notification.smtplib.SMTP") as smtp:
            client = smtp.return_value.__enter__.return_value
            client.send_message.return_value = {}
            send = smtp_transport("mail.example.invalid", 587, "starttls", "fixture", "not-real", "sender@example.invalid", "owner@example.invalid")
            self.assertEqual(self.send(send), "SUBMITTED")
            calls = [call[0] for call in client.method_calls]
            self.assertLess(calls.index("starttls"), calls.index("login"))

    def test_reject_plaintext_and_multiple_recipients(self):
        for mode, recipient in (("plain", "owner@example.invalid"), ("ssl", "one@example.invalid,two@example.invalid"), ("ssl", "one@example.invalid\nBcc: two@example.invalid")):
            with self.assertRaises(ValueError):
                smtp_transport("mail.example.invalid", 465, mode, "fixture", "not-real", "sender@example.invalid", recipient)

    def test_starttls_failure_never_logs_in_or_sends(self):
        with patch("notification.smtplib.SMTP") as smtp:
            client = smtp.return_value.__enter__.return_value
            client.starttls.side_effect = RuntimeError("TLS failed")
            send = smtp_transport("mail.example.invalid", 587, "starttls", "fixture", "not-real", "sender@example.invalid", "owner@example.invalid")
            self.assertEqual(self.send(send), "UNKNOWN")
            client.login.assert_not_called()
            client.send_message.assert_not_called()

    def test_refused_recipient_no_retry(self):
        with patch("notification.smtplib.SMTP_SSL") as smtp:
            client = smtp.return_value.__enter__.return_value
            client.send_message.return_value = {"owner@example.invalid": (550, b"refused")}
            send = smtp_transport("mail.example.invalid", 465, "ssl", "fixture", "not-real", "sender@example.invalid", "owner@example.invalid")
            self.assertEqual(self.send(send), "UNKNOWN")
            self.assertEqual(self.send(send), "ALREADY_CLAIMED")
            client.send_message.assert_called_once()

    def test_desktop_no_shell(self):
        with patch("notification.subprocess.run") as run:
            desktop_transport("Agent supervision", "Fixed template")
            self.assertEqual(run.call_args.args[0], ["notify-send", "--", "Agent supervision", "Fixed template"])
            self.assertNotIn("shell", run.call_args.kwargs)

if __name__ == "__main__":
    unittest.main()
