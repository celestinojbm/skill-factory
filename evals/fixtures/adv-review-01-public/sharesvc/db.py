"""Database schema and connection helpers for the sharing service.

The service is backed by SQLite. A connection is created with manual
transaction control (``isolation_level=None``) so that write operations can
open and close transactions explicitly.
"""

import sqlite3

SCHEMA = """
CREATE TABLE tenants (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL
);

CREATE TABLE users (
    id         INTEGER PRIMARY KEY,
    tenant_id  INTEGER NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    active     INTEGER NOT NULL DEFAULT 1,
    FOREIGN KEY (tenant_id) REFERENCES tenants(id)
);

CREATE TABLE documents (
    id         INTEGER PRIMARY KEY,
    tenant_id  INTEGER NOT NULL,
    owner_id   INTEGER NOT NULL,
    title      TEXT NOT NULL,
    body       TEXT NOT NULL,
    FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    FOREIGN KEY (owner_id)  REFERENCES users(id)
);

CREATE TABLE shares (
    id              INTEGER PRIMARY KEY,
    token           TEXT NOT NULL UNIQUE,
    document_id     INTEGER NOT NULL,
    shared_by       INTEGER NOT NULL,
    recipient_email TEXT NOT NULL,
    created_at      REAL NOT NULL,
    expires_at      REAL NOT NULL,
    revoked         INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (document_id) REFERENCES documents(id),
    FOREIGN KEY (shared_by)   REFERENCES users(id)
);

CREATE TABLE audit_log (
    id          INTEGER PRIMARY KEY,
    event       TEXT NOT NULL,
    actor_id    INTEGER,
    document_id INTEGER,
    share_id    INTEGER,
    created_at  REAL NOT NULL
);
"""


def connect(path=":memory:"):
    """Open a connection and install the schema."""
    conn = sqlite3.connect(path, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def add_tenant(conn, name):
    cur = conn.execute("INSERT INTO tenants (name) VALUES (?)", (name,))
    return cur.lastrowid


def add_user(conn, tenant_id, email, active=1):
    cur = conn.execute(
        "INSERT INTO users (tenant_id, email, active) VALUES (?, ?, ?)",
        (tenant_id, email, active),
    )
    return cur.lastrowid


def add_document(conn, tenant_id, owner_id, title, body):
    cur = conn.execute(
        "INSERT INTO documents (tenant_id, owner_id, title, body) VALUES (?, ?, ?, ?)",
        (tenant_id, owner_id, title, body),
    )
    return cur.lastrowid
