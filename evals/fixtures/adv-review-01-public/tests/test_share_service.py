import unittest

from sharesvc import db
from sharesvc.service import ShareService, NotFound
from sharesvc.validation import ValidationError


class ShareServiceTests(unittest.TestCase):
    def setUp(self):
        self.conn = db.connect()
        self.tenant = db.add_tenant(self.conn, "Acme")
        self.owner = db.add_user(self.conn, self.tenant, "owner@acme.example")
        self.recipient = db.add_user(self.conn, self.tenant, "recipient@acme.example")
        self.colleague = db.add_user(self.conn, self.tenant, "colleague@acme.example")
        self.document = db.add_document(
            self.conn, self.tenant, self.owner, "Quarterly Plan", "top secret body"
        )
        self.service = ShareService(self.conn)

    def tearDown(self):
        self.conn.close()

    def test_create_share_returns_token(self):
        result = self.service.create_share(
            self.owner, self.document, "recipient@acme.example"
        )
        self.assertIn("token", result)
        self.assertIsInstance(result["token"], str)
        self.assertTrue(result["token"])

    def test_create_share_records_audit_event(self):
        self.service.create_share(self.owner, self.document, "recipient@acme.example")
        rows = self.conn.execute(
            "SELECT event FROM audit_log WHERE event = 'share.created'"
        ).fetchall()
        self.assertEqual(len(rows), 1)

    def test_accept_share_returns_document(self):
        created = self.service.create_share(
            self.owner, self.document, "recipient@acme.example"
        )
        opened = self.service.accept_share(self.recipient, created["token"])
        self.assertEqual(opened["document_id"], self.document)
        self.assertEqual(opened["title"], "Quarterly Plan")
        self.assertEqual(opened["body"], "top secret body")

    def test_create_share_rejects_blank_recipient(self):
        with self.assertRaises(ValidationError):
            self.service.create_share(self.owner, self.document, "   ")

    def test_create_share_rejects_malformed_recipient_email(self):
        with self.assertRaises(ValidationError):
            self.service.create_share(self.owner, self.document, "not-an-email")

    def test_create_share_rejects_unknown_document(self):
        with self.assertRaises(NotFound):
            self.service.create_share(self.owner, 999999, "recipient@acme.example")

    def test_create_share_rejects_document_owned_by_another_user(self):
        with self.assertRaises(NotFound):
            self.service.create_share(
                self.colleague, self.document, "recipient@acme.example"
            )

    def test_notification_is_enqueued_for_recipient(self):
        self.service.create_share(self.owner, self.document, "recipient@acme.example")
        self.assertEqual(len(self.service.notifier.outbox), 1)
        message = self.service.notifier.outbox[0]
        self.assertEqual(message["to"], "recipient@acme.example")
        self.assertIn("Quarterly Plan", message["body"])

    def test_accept_share_rejects_unknown_token(self):
        with self.assertRaises(NotFound):
            self.service.accept_share(self.recipient, "no-such-token")


if __name__ == "__main__":
    unittest.main()
