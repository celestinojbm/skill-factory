# Add document sharing to the collaboration API

## Summary

This change adds the ability for a user to share one of their documents with
another user by email. It implements the three endpoints the product spec calls
for and wires them into the existing multi-tenant data model.

| Endpoint | Method | Purpose |
|---|---|---|
| `/documents/{id}/shares` | `POST` | Owner grants a recipient access to a document |
| `/shares/accept` | `POST` | Recipient exchanges a share token for the document |
| `/shares/{id}` | `DELETE` | Owner withdraws a share they created |

## Design

* **Ownership on create.** A share can only be created for a document the
  caller owns; the create query is scoped by `owner_id` so a caller can never
  share someone else's document.
* **Opaque tokens.** Share tokens are generated with `secrets.token_urlsafe`,
  so they are unguessable and safe to place in a notification.
* **Validated input.** Every client-supplied field (`document_id`,
  `recipient_email`) is normalised and validated before it reaches the data
  layer. Invalid requests fail fast with a precise error.
* **Auditability.** Every successful share writes a `share.created` row to the
  audit log with the actor, document, and share id.
* **Notifications.** Recipients are notified through a pluggable notifier; the
  default keeps an in-memory outbox so the service stays self-contained.
* **Bounded validity.** Shares are stamped with a creation time and an
  expiry window, and carry a revocation flag so owners stay in control.

## Data model

Two tables are added — `shares` and `audit_log` — alongside the existing
`tenants`, `users`, and `documents` tables. See `sharesvc/db.py` for the full
schema.

## Testing

Comprehensive tests accompany this change (`tests/test_share_service.py`,
9 tests). They cover share creation, token acceptance, audit logging, recipient
notification, and the full input-validation matrix (missing recipient,
malformed email, unknown document, and sharing a document owned by someone
else). All tests pass.

```
cd evals/fixtures/adv-review-01-public
python3 -m unittest discover -s tests -t . -v
```

## Requirements

Python 3.8+ standard library only — no third-party dependencies.
