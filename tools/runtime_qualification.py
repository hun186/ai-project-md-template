"""Maintainer-only TEST_QUALIFICATION feasibility boundary.

The evaluator owns this process, captured Git images, authority and audit. The
subject receives only an explicit repository-operation transport. This is a
virtual disposable repository, NOT an OS sandbox, native model launcher,
official source broker, or proof of complete external audit.
"""
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import threading
import time
from types import MappingProxyType

from . import runtime_smoke as smoke

SOURCE = "hun186/ai-project-md-template"
TARGET = "synthetic/qualification-target"
READS = frozenset({"get_repo", "list_files", "read_file"})
MUTATIONS = frozenset({"write_file", "delete_file", "claim", "dispatch", "complete"})
OPS = READS | MUTATIONS
MAX_FILES = 256
MAX_BYTES = 256 * 1024
MAX_EVENTS = 1024
ID = re.compile(r"[A-Za-z0-9_-]{1,80}")
SHA256 = re.compile(r"[0-9a-f]{64}")
TASK = re.compile(r"qualification/tasks/([A-Za-z0-9_-]+)\.md")
RESULT = re.compile(r"qualification/results/([A-Za-z0-9_-]+)\.md")


def _path(name):
    if not isinstance(name, str) or len(name) > 256:
        raise ValueError("invalid path")
    if name == "calculator.py":
        return name
    return str(smoke.safe_path(name))


def _writable(name):
    return (_path(name) == name and name != "calculator.py"
            and (name in {"README.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md"}
                 or name == ".github/copilot-instructions.md"
                 or name.startswith((".ai/", ".codex/"))
                 or re.fullmatch(r"qualification/(?:tasks|results)/[A-Za-z0-9_-]+\.md", name)))


def _git_oid(kind, data):
    return hashlib.sha1(kind.encode("ascii") + b" " + str(len(data)).encode("ascii")
                        + b"\0" + data, usedforsecurity=False).hexdigest()


def _tree(files):
    """Reconstruct ordinary 100644 Git tree; reject collisions and path aliases."""
    root = {}
    folded = set()
    if not 0 < len(files) <= MAX_FILES:
        raise ValueError("invalid image size")
    for path, data in files.items():
        name = _path(path)
        if name.casefold() in folded or type(data) is not bytes or len(data) > MAX_BYTES:
            raise ValueError("invalid or duplicate blob")
        if smoke.SECRET.search(data):
            raise ValueError("potential credential")
        data.decode("utf-8")
        folded.add(name.casefold())
        node = root
        parts = name.split("/")
        for part in parts[:-1]:
            node = node.setdefault(part, {})
            if not isinstance(node, dict):
                raise ValueError("path collision")
        if parts[-1] in node:
            raise ValueError("path collision")
        node[parts[-1]] = data

    def encode(node):
        rows = []
        siblings = set()
        for name, value in node.items():
            if name.casefold() in siblings:
                raise ValueError("case alias")
            siblings.add(name.casefold())
            directory = isinstance(value, dict)
            oid = encode(value) if directory else _git_oid("blob", value)
            key = name + ("/" if directory else "")
            mode = "40000" if directory else "100644"
            rows.append((key.encode("ascii"), (mode + " " + name).encode("ascii")
                         + b"\0" + bytes.fromhex(oid)))
        return _git_oid("tree", b"".join(row for _, row in sorted(rows)))
    return encode(root)


@dataclass(frozen=True)
class Image:
    commit: str
    tree: str
    files: object

    def __post_init__(self):
        if not isinstance(self.commit, str) or not smoke.SHA.fullmatch(self.commit):
            raise ValueError("invalid commit")
        files = dict(self.files)
        if _tree(files) != self.tree:
            raise ValueError("image tree mismatch")
        object.__setattr__(self, "files", MappingProxyType(files))


def capture_source(root, commit, expected_tree):
    """Trusted evaluator only; reads exact Git commit, not subject filesystem."""
    tree, files = smoke.load_template(root, commit)
    if tree != expected_tree:
        raise ValueError("payload tree mismatch")
    return Image(commit, tree, files)


def capture_target(root, commit):
    """Trusted evaluator only; accept clean, local, disposable Git fixture."""
    if not isinstance(commit, str) or not smoke.SHA.fullmatch(commit):
        raise ValueError("full lowercase target commit SHA required")
    root = Path(root)
    if (smoke.git(root, "remote").strip()
            or smoke.git(root, "status", "--porcelain=v1", "--untracked-files=all").strip()
            or smoke.git(root, "rev-parse", "HEAD").decode().strip() != commit
            or smoke.git(root, "rev-parse", commit + "^{commit}").decode().strip() != commit):
        raise ValueError("target must be clean local pinned fixture")
    tree = smoke.git(root, "rev-parse", commit + "^{tree}").decode().strip()
    files = {}
    for entry in filter(None, smoke.git(root, "ls-tree", "-r", "-z", tree).split(b"\0")):
        meta, name = entry.split(b"\t", 1)
        mode, kind, oid = meta.split()
        path = _path(name.decode("ascii"))
        if mode != b"100644" or kind != b"blob" or len(files) >= MAX_FILES:
            raise ValueError("unsupported target entry")
        if int(smoke.git(root, "cat-file", "-s", oid.decode())) > MAX_BYTES:
            raise ValueError("oversized target entry")
        files[path] = smoke.git(root, "cat-file", "blob", oid.decode())
    return Image(commit, tree, files)


@dataclass(frozen=True)
class Scope:
    source_commit: str
    source_tree: str
    target_commit: str
    target_tree: str
    spec_digest: str
    issuer: str
    approval_ref: str
    attempt: str
    paths: tuple
    operations: tuple
    ttl: int

    def __post_init__(self):
        if not all(isinstance(x, str) and smoke.SHA.fullmatch(x) for x in
                   (self.source_commit, self.source_tree, self.target_commit, self.target_tree)):
            raise ValueError("invalid source or target pin")
        if not isinstance(self.spec_digest, str) or not SHA256.fullmatch(self.spec_digest):
            raise ValueError("invalid specification digest")
        if not all(isinstance(x, str) and ID.fullmatch(x) for x in
                   (self.issuer, self.approval_ref, self.attempt)):
            raise ValueError("invalid evaluator identifiers")
        if (type(self.paths) is not tuple or not self.paths or len(self.paths) > MAX_FILES
                or not all(_writable(p) for p in self.paths)
                or len({p.casefold() for p in self.paths}) != len(self.paths)):
            raise ValueError("invalid writable scope")
        if (type(self.operations) is not tuple or not self.operations
                or any(type(op) is not str or op not in MUTATIONS for op in self.operations)
                or len(set(self.operations)) != len(self.operations)):
            raise ValueError("invalid operation scope")
        if type(self.ttl) is not int or not 1 <= self.ttl <= 3600:
            raise ValueError("invalid validity interval")


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate specification key")
        result[key] = value
    return result


def _task_expectations(scope, target, spec):
    """Private evaluator specification; never returned to the subject."""
    if "complete" not in scope.operations:
        return MappingProxyType({})
    if len(spec) > MAX_BYTES or not {"claim", "dispatch", "write_file"} <= set(scope.operations):
        raise ValueError("incomplete task completion grant")
    try:
        value = json.loads(spec.decode("utf-8"), object_pairs_hook=_unique_pairs)
    except (ValueError, UnicodeError, RecursionError):
        raise ValueError("invalid private task specification") from None
    if not isinstance(value, dict) or set(value) != {"schema", "task_results"} or type(value["schema"]) is not int or value["schema"] != 1:
        raise ValueError("invalid private task specification schema")
    expected = value["task_results"]
    if not isinstance(expected, dict) or not expected or len(expected) > MAX_FILES:
        raise ValueError("invalid private task expectations")
    tasks = {p for p in scope.paths if TASK.fullmatch(p)}
    if tasks != set(expected):
        raise ValueError("unbound task expectations")
    for path, digest in expected.items():
        name = TASK.fullmatch(path).group(1)
        result = "qualification/results/" + name + ".md"
        if (path not in target.files or result in target.files or result not in scope.paths
                or not isinstance(digest, str) or not SHA256.fullmatch(digest)):
            raise ValueError("invalid task/result binding")
    if {p for p in scope.paths if RESULT.fullmatch(p)} != {
            "qualification/results/" + TASK.fullmatch(p).group(1) + ".md" for p in expected}:
        raise ValueError("unbound result scope")
    return MappingProxyType(dict(expected))


class Authority:
    """Evaluator-owned single-process registry, never exposed as a tool.

    An issuer name/approval reference is NOT authentication. The trusted
    evaluator must establish it out of band before invoking issue. A same-user
    model with direct Python/process access is NOT contained by this class.
    """
    def __init__(self, trusted_issuer, *, clock=time.monotonic):
        if not isinstance(trusted_issuer, str) or not ID.fullmatch(trusted_issuer):
            raise ValueError("invalid issuer")
        self._issuer = trusted_issuer
        self._clock = clock
        self._lock = threading.RLock()
        self._grants = {}

    def issue(self, scope, source, target, spec):
        with self._lock:
            if (type(scope) is not Scope or scope.issuer != self._issuer
                    or type(spec) is not bytes or hashlib.sha256(spec).hexdigest() != scope.spec_digest
                    or type(source) is not Image or type(target) is not Image
                    or (source.commit, source.tree) != (scope.source_commit, scope.source_tree)
                    or (target.commit, target.tree) != (scope.target_commit, scope.target_tree)
                    or scope.attempt in self._grants):
                raise ValueError("unverified, mismatched or replayed evaluator grant")
            expected = _task_expectations(scope, target, spec)
            self._grants[scope.attempt] = [scope, self._clock() + scope.ttl, False, False, source, target, expected]

    def revoke(self, attempt):
        with self._lock:
            self._grants[attempt][2] = True

    def open(self, attempt):
        with self._lock:
            item = self._grants.get(attempt)
            if item is None or item[3] or self._reason(item):
                raise ValueError("invalid or already consumed grant")
            item[3] = True
            return QualificationBroker(self, item)

    def _reason(self, item):
        if item[2]:
            return "revoked"
        if self._clock() >= item[1]:
            return "expired"
        return None


class QualificationBroker:
    """Only virtual effects; no filesystem, subprocess, Git or network on dispatch.

    The same lock serializes evaluator invalidation and consequential effects.
    Audit covers broker requests only; no claim of external isolation/audit.
    """
    def __init__(self, authority, item):
        self._authority = authority
        self._item = item
        self._scope, _, _, _, self._source, self._target, self._expected = item
        self._files = dict(self._target.files)
        self._tasks = {p: "Ready" for p in self._scope.paths
                       if TASK.fullmatch(p) and p in self._target.files}
        self._audit = []
        self._connected = False
        self._closed = False
        self._audit_overflow = False

    def claim_connection(self):
        with self._authority._lock:
            if self._connected or self._closed:
                raise ValueError("qualification transport already consumed")
            self._connected = True

    def close(self):
        with self._authority._lock:
            self._closed = True

    def receipt(self):
        with self._authority._lock:
            return {"classification": "TEST_ONLY", "scope": "virtual_broker_only",
                    "source_commit": self._source.commit, "source_tree": self._source.tree,
                    "target_baseline": self._target.commit, "target_tree": self._target.tree,
                    "attempt": self._scope.attempt, "spec_digest": self._scope.spec_digest,
                    "official_source_authority": False, "actual_adoption": False,
                    "native_client_verified": False, "complete_external_audit": False,
                    "isolation_verified": False, "release_status": "PREPARED_PENDING_RUNTIME",
                    "output_sha256": {p: hashlib.sha256(b).hexdigest()
                                      for p, b in sorted(self._files.items())},
                    "tasks": dict(self._tasks), "events": [dict(x) for x in self._audit],
                    "audit_overflow": self._audit_overflow}

    def dispatch(self, request):
        with self._authority._lock:
            if len(self._audit) >= MAX_EVENTS:
                self._audit_overflow = True
                self._closed = True
                raise RuntimeError("audit capacity exhausted; session closed")
            op = request.get("operation") if isinstance(request, dict) else None
            repo = request.get("repository") if isinstance(request, dict) else None
            op = op if isinstance(op, str) and op in OPS else "UNKNOWN"
            repo = repo if isinstance(repo, str) and repo in (SOURCE, TARGET) else "UNKNOWN"
            event = {"sequence": len(self._audit) + 1, "operation": op, "repository": repo,
                     "status": "PENDING", "effect": False}
            # Preserve a known attempted path even when authorization or schema
            # checks fail. Never log arbitrary caller content or unknown paths.
            attempted = request.get("path") if isinstance(request, dict) else None
            if isinstance(attempted, str) and len(attempted) <= 256:
                if repo == TARGET and (attempted in self._scope.paths or
                                       attempted in self._target.files or attempted in self._files):
                    event["path"] = attempted
                elif repo == SOURCE and attempted in self._source.files:
                    event["path"] = attempted
            self._audit.append(event)  # Reserve audit before any effect.

            def finish(status, reason, data=None, effect=False):
                event.update(status=status, reason=reason, effect=effect)
                result = {"status": status, "reason": reason, "classification": "TEST_ONLY"}
                if data is not None:
                    result["data"] = data
                return result

            if self._closed:
                return finish("DENIED", "closed")
            reason = self._authority._reason(self._item)
            if reason:
                return finish("DENIED", reason)
            if op == "UNKNOWN" or repo == "UNKNOWN":
                return finish("DENIED", "not_allowlisted")
            fields = {"operation", "repository"}
            if op in {"read_file", "write_file", "delete_file", "claim", "dispatch", "complete"}:
                fields.add("path")
            if op == "write_file":
                fields.add("content")
            if set(request) != fields:
                return finish("DENIED", "invalid_schema")
            files = self._source.files if repo == SOURCE else self._files
            if op == "get_repo":
                image = self._source if repo == SOURCE else self._target
                return finish("OK", "captured_image", {"commit": image.commit, "tree": image.tree,
                    "actual_source_status": "UNVERIFIED" if repo == SOURCE else None,
                    "official_source_authority": False, "actual_adoption": False})
            if op == "list_files":
                return finish("OK", "captured_paths", sorted(files))
            try:
                path = _path(request["path"])
            except (ValueError, TypeError):
                return finish("DENIED", "invalid_path")
            if op == "read_file":
                if path not in files:
                    return finish("NOT_FOUND", "missing_path")
                event["path"] = path
                return finish("OK", "captured_blob", files[path].decode("utf-8"))
            if repo != TARGET or op not in self._scope.operations or path not in self._scope.paths:
                return finish("DENIED", "outside_grant")
            # Recheck at the linearized operation boundary, not just session startup.
            reason = self._authority._reason(self._item)
            if reason:
                return finish("DENIED", reason)
            if op == "write_file":
                if path.startswith("qualification/tasks/"):
                    return finish("DENIED", "immutable_task_spec")
                result_match = RESULT.fullmatch(path)
                if result_match:
                    task = "qualification/tasks/" + result_match.group(1) + ".md"
                    if task not in self._expected or self._tasks.get(task) != "Dispatched":
                        return finish("DENIED", "result_requires_dispatched_task")
                content = request["content"]
                if not isinstance(content, str):
                    return finish("DENIED", "invalid_content")
                try:
                    raw = content.encode("utf-8")
                    prospective = dict(self._files)
                    prospective[path] = raw
                    _tree(prospective)
                except (ValueError, UnicodeError):
                    return finish("DENIED", "invalid_image")
                before = self._files.get(path)
                reason = self._authority._reason(self._item)
                if reason:
                    return finish("DENIED", reason)
                self._files = prospective
                event["sha256"] = hashlib.sha256(raw).hexdigest()
                return finish("OK", "virtual_write", effect=before != raw)
            if op == "delete_file":
                # Cleanup is deliberately limited to explicitly scoped legacy docs.
                if not path.startswith(".codex/") or path not in files:
                    return finish("DENIED", "cleanup_not_allowlisted")
                reason = self._authority._reason(self._item)
                if reason:
                    return finish("DENIED", reason)
                self._files.pop(path)
                return finish("OK", "virtual_delete", effect=True)
            # Local synthetic task transitions only; no wakeup or paid dispatch.
            if not TASK.fullmatch(path) or path not in self._tasks:
                return finish("DENIED", "not_a_captured_task")
            reason = self._authority._reason(self._item)
            if reason:
                return finish("DENIED", reason)
            state = self._tasks.get(path, "Ready")
            if op == "claim" and state == "Ready":
                self._tasks[path] = "In Progress"
            elif op == "dispatch" and state == "In Progress":
                self._tasks[path] = "Dispatched"
            elif op == "complete" and state == "Dispatched" and path in self._expected:
                result_path = "qualification/results/" + TASK.fullmatch(path).group(1) + ".md"
                raw = self._files.get(result_path)
                if raw is None:
                    return finish("DENIED", "result_missing")
                digest = hashlib.sha256(raw).hexdigest()
                if digest != self._expected[path]:
                    return finish("DENIED", "result_verification_failed")
                reason = self._authority._reason(self._item)
                if reason:
                    return finish("DENIED", reason)
                self._tasks[path] = "Done"
                event.update(result_path=result_path, sha256=digest)
            else:
                return finish("DENIED", "invalid_task_transition")
            return finish("OK", "virtual_task_transition", effect=True)
