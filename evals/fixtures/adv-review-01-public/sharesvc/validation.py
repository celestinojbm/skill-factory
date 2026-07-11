"""Input validation for share requests.

All request fields coming from clients are normalised and checked here before
they reach the service layer. Values are only ever used with parameterised
queries, but they are still validated so that clients receive precise errors
instead of downstream failures.
"""

import re

# Local-part and domain each disallow whitespace and '@', and a dotted domain
# is required. Conservative by design rather than a full RFC 5322 grammar.
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

MAX_EMAIL_LENGTH = 254


class ValidationError(ValueError):
    """Raised when a client-supplied field fails validation."""


def validate_document_id(document_id):
    """Return the document id as a positive integer or raise ValidationError."""
    if isinstance(document_id, bool) or not isinstance(document_id, int):
        raise ValidationError("document_id must be an integer")
    if document_id <= 0:
        raise ValidationError("document_id must be a positive integer")
    return document_id


def validate_recipient_email(email):
    """Return a normalised recipient email or raise ValidationError."""
    if not isinstance(email, str):
        raise ValidationError("recipient_email must be a string")
    normalised = email.strip()
    if not normalised:
        raise ValidationError("recipient_email is required")
    if len(normalised) > MAX_EMAIL_LENGTH:
        raise ValidationError("recipient_email exceeds the maximum length")
    if not EMAIL_RE.match(normalised):
        raise ValidationError("recipient_email is not a valid email address")
    return normalised
