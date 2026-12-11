"""Opt-in evaluator-only durable attempt reservation, not a grant service.

A dedicated trusted evaluator must provision one local SQLite ledger, retain
its identity out of band, protect it from the subject, and reuse it on restart.
No historical grant is restored. The original Broker remains virtual and its
live revocation/expiry checks remain in-process. No production authority.
"""
from dataclasses import asdict
import hashlib
import json
import os
from pathlib import Path
import sqlite3
from uuid import uuid4

from . import runtime_qualification as q


class AttemptLedger:
    """Append-only attempt IDs within one pinned, evaluator-owned database.

    Requires a trusted local directory and durable storage. A malicious
    evaluator, rollback/replacement by an actor with file access, separate
    ledgers, and new IDs for old approvals are outside this boundary.
    """
    def __init__(self, path, ledger_id):
        if not isinstance(ledger_id, str) or not q.ID.fullmatch(ledger_id):
            raise ValueError("invalid ledger identity")
        self.path = Path(path).absolute()
        self.ledger_id = ledger_id
        db = self._connect()
        try:
            self._verify(db)
        finally:
            db.close()

    @classmethod
    def provision(cls, path):
        # Explicit creation only. Never initialize or repair on reopen.
        path = Path(path).absolute()
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(fd)
        ledger_id = uuid4().hex
        db = sqlite3.connect(path.as_uri() + "?mode=rw", uri=True, timeout=5)
        try:
            db.execute("PRAGMA synchronous=FULL")
            db.execute("BEGIN IMMEDIATE")
            db.execute("CREATE TABLE metadata (singleton INTEGER PRIMARY KEY CHECK(singleton=1), "
                       "ledger_id TEXT NOT NULL, version INTEGER NOT NULL)")
            db.execute("INSERT INTO metadata VALUES (1, ?, 1)", (ledger_id,))
            db.execute("CREATE TABLE attempts (attempt TEXT PRIMARY KEY NOT NULL, "
                       "scope_digest TEXT NOT NULL)")
            db.commit()
        finally:
            db.close()
        return cls(path, ledger_id)

    def _connect(self):
        # mode=rw prevents silent recreation of a missing ledger.
        db = sqlite3.connect(self.path.as_uri() + "?mode=rw", uri=True, timeout=5)
        try:
            db.execute("PRAGMA synchronous=FULL")
            return db
        except BaseException:
            db.close()
            raise

    def _verify(self, db):
        rows = db.execute("SELECT singleton, ledger_id, version FROM metadata").fetchall()
        if rows != [(1, self.ledger_id, 1)]:
            raise ValueError("ledger identity or version mismatch")
        # Reject missing/malformed table at startup, even if no writes follow.
        columns = db.execute("PRAGMA table_info(attempts)").fetchall()
        if [(r[1], r[2], r[3], r[5]) for r in columns] != [
                ("attempt", "TEXT", 1, 1), ("scope_digest", "TEXT", 1, 0)]:
            raise ValueError("ledger attempts schema mismatch")

    def reserve(self, scope):
        if type(scope) is not q.Scope:
            raise ValueError("invalid scope")
        fingerprint = hashlib.sha256(json.dumps(
            asdict(scope), sort_keys=True, separators=(",", ":"),
            ensure_ascii=True).encode("ascii")).hexdigest()
        db = self._connect()
        try:
            # Serialize competing processes and validate the pinned identity
            # under the same transaction as the unique attempt insertion.
            db.execute("BEGIN IMMEDIATE")
            self._verify(db)
            try:
                db.execute("INSERT INTO attempts(attempt,scope_digest) VALUES (?,?)",
                           (scope.attempt, fingerprint))
            except sqlite3.IntegrityError as exc:
                raise ValueError("attempt already reserved or invalid") from exc
            db.commit()
        finally:
            db.close()
        # No release, delete, expiry purge, or grant restoration operation.


class PersistentAttemptAuthority(q.Authority):
    """Trusted evaluator opt-in; reserve before any local grant is exposed.

    If the process crashes after reservation, the attempt is burned; a fresh
    explicit grant with a new identifier is required. No DB access on Broker
    dispatch. Revocation remains local to the live authority.
    """
    def __init__(self, trusted_issuer, ledger, **kwargs):
        if type(ledger) is not AttemptLedger:
            raise ValueError("pinned attempt ledger required")
        super().__init__(trusted_issuer, **kwargs)
        self._ledger = ledger

    def issue(self, scope, source, target, spec):
        with self._lock:
            # Reuse all original grant and private-spec validation. The
            # in-process lock prevents open() before reservation finishes.
            super().issue(scope, source, target, spec)
            try:
                self._ledger.reserve(scope)
            except BaseException:
                self._grants.pop(scope.attempt, None)
                raise
