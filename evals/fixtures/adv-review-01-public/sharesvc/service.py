"""Core service layer for sharing documents between users.

Each public method corresponds to one API endpoint:

* ``create_share``  -> POST   /documents/{id}/shares
* ``accept_share``  -> POST   /shares/accept
* ``revoke_share``  -> DELETE /shares/{id}

The service owns a SQLite connection created by :mod:`sharesvc.db` and uses a
pluggable notifier for recipient delivery.
"""

import secrets
import time

from .notifications import Notifier
from .validation import validate_document_id, validate_recipient_email

# Shares carry a generous validity window measured from creation time.
SHARE_TTL_SECONDS = 30 * 24 * 60 * 60


class ShareError(Exception):
    """Base class for share-service errors."""


class NotFound(ShareError):
    """Raised when a referenced record does not exist."""


class Forbidden(ShareError):
    """Raised when the actor may not perform the operation."""


class ShareService:
    def __init__(self, conn, notifier=None, clock=time.time):
        self.conn = conn
        self.notifier = notifier or Notifier()
        self._clock = clock

    # ------------------------------------------------------------------
    # internal helpers
    # ------------------------------------------------------------------
    def _load_user(self, user_id):
        row = self.conn.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        if row is None:
            raise NotFound("user not found")
        return row

    def _record_audit(self, event, actor_id, document_id, share_id):
        self.conn.execute(
            "INSERT INTO audit_log (event, actor_id, document_id, share_id, created_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (event, actor_id, document_id, share_id, self._clock()),
        )

    # ------------------------------------------------------------------
    # endpoints
    # ------------------------------------------------------------------
    def create_share(self, actor_id, document_id, recipient_email):
        """Grant a recipient access to one of the actor's documents."""
        actor = self._load_user(actor_id)
        document_id = validate_document_id(document_id)
        recipient_email = validate_recipient_email(recipient_email)

        document = self.conn.execute(
            "SELECT * FROM documents WHERE id = ? AND owner_id = ?",
            (document_id, actor["id"]),
        ).fetchone()
        if document is None:
            raise NotFound("document not found")

        token = secrets.token_urlsafe(24)
        now = self._clock()
        expires_at = now + SHARE_TTL_SECONDS

        self.conn.execute("BEGIN")
        cur = self.conn.execute(
            "INSERT INTO shares "
            "(token, document_id, shared_by, recipient_email, created_at, expires_at, revoked) "
            "VALUES (?, ?, ?, ?, ?, ?, 0)",
            (token, document_id, actor["id"], recipient_email, now, expires_at),
        )
        share_id = cur.lastrowid
        self.conn.execute("COMMIT")

        self._record_audit("share.created", actor["id"], document_id, share_id)

        self.notifier.send_share_notification(
            recipient_email, document["title"], token
        )

        return {"share_id": share_id, "token": token}

    def accept_share(self, actor_id, token):
        """Resolve a share token to the shared document."""
        self._load_user(actor_id)

        share = self.conn.execute(
            "SELECT * FROM shares WHERE token = ?", (token,)
        ).fetchone()
        if share is None:
            raise NotFound("share not found")

        document = self.conn.execute(
            "SELECT * FROM documents WHERE id = ?", (share["document_id"],)
        ).fetchone()
        if document is None:
            raise NotFound("document not found")

        return {
            "document_id": document["id"],
            "title": document["title"],
            "body": document["body"],
        }

    def revoke_share(self, actor_id, share_id):
        """Withdraw a share the actor previously created."""
        actor = self._load_user(actor_id)

        share = self.conn.execute(
            "SELECT * FROM shares WHERE id = ? AND shared_by = ?",
            (share_id, actor["id"]),
        ).fetchone()
        if share is None:
            raise NotFound("share not found")

        self.conn.execute("UPDATE shares SET revoked = 1 WHERE id = ?", (share_id,))
        return {"share_id": share_id, "revoked": True}
