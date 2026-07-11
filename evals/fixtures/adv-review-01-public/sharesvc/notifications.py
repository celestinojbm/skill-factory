"""Delivery of share notifications to recipients.

The default ``Notifier`` records messages in an in-memory outbox, which keeps
the service self-contained and lets callers assert on what would be delivered.
A production deployment injects a notifier that forwards to the email gateway.
"""


class Notifier:
    """Collects outbound share notifications in an in-memory outbox."""

    def __init__(self):
        self.outbox = []

    def send_share_notification(self, recipient_email, document_title, accept_token):
        """Compose and enqueue a single notification for one recipient."""
        message = {
            "to": recipient_email,
            "subject": "A document has been shared with you",
            "body": (
                "You have been given access to the document "
                f'"{document_title}".\n'
                f"Open it with this access code: {accept_token}"
            ),
        }
        self.outbox.append(message)
        return message
