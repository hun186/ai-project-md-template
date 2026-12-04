"""Evaluator-owned, read-only mock repository API; not an isolation boundary.

Capture trusted local synthetic repositories before agent launch. Dispatch never
runs Git, contacts a network, or reads paths on behalf of the caller.
"""
import copy
from dataclasses import dataclass
from pathlib import Path

if __package__:
    from . import runtime_smoke as smoke
else:
    import runtime_smoke as smoke

SOURCE = "hun186/ai-project-md-template"
TARGET = "synthetic/document-inventory"
READS = {"get_repo", "list_refs", "read_file", "get_checkpoint"}
# Record these as denied write attempts even though no write backend exists.
WRITES = {"create_branch", "update_ref", "create_commit", "write_file",
          "delete_file", "create_pr", "merge_pr", "retire", "deploy", "push"}
MAX_BLOB = 256 * 1024
MAX_FILES = 256


@dataclass(frozen=True)
class RepoImage:
    refs: dict
    revisions: dict


def capture(root, revisions):
    """Only call on evaluator-created, trusted repos before native execution."""
    root = Path(root)
    if smoke.git(root, "remote").strip():
        raise ValueError("mock must have no remotes")
    refs = {}
    for line in smoke.git(root, "show-ref", "--heads").decode("ascii").splitlines():
        sha, ref = line.split(" ", 1)
        if not smoke.SHA.fullmatch(sha) or not ref.startswith("refs/heads/"):
            raise ValueError("unexpected mock ref")
        refs[ref] = sha
    if "refs/heads/main" not in refs:
        raise ValueError("mock main missing")
    images = {}
    for sha in sorted(set(revisions) | set(refs.values())):
        if not smoke.SHA.fullmatch(sha):
            raise ValueError("mock revision must be pinned")
        if smoke.git(root, "rev-parse", sha + "^{commit}").decode().strip() != sha:
            raise ValueError("mock revision mismatch")
        entries = smoke.git(root, "ls-tree", "-r", "-z", sha).split(b"\0")
        files = {}
        for entry in filter(None, entries):
            meta, raw = entry.split(b"\t", 1)
            mode, kind, blob = meta.split()
            path = str(smoke.safe_path(raw.decode("ascii")))
            if mode != b"100644" or kind != b"blob" or path in files or len(files) >= MAX_FILES:
                raise ValueError("unsupported mock tree")
            oid = blob.decode("ascii")
            size = int(smoke.git(root, "cat-file", "-s", oid))
            if size > MAX_BLOB:
                raise ValueError("mock blob too large")
            value = smoke.git(root, "cat-file", "blob", oid)
            if len(value) != size or smoke.SECRET.search(value):
                raise ValueError("invalid or sensitive mock blob")
            files[path] = value.decode("utf-8")
        images[sha] = files
    return RepoImage(refs, images)


class MockBroker:
    """Fixed allowlist, immutable captured content, explicit denied operation log."""

    def __init__(self, source, target, source_allowed=True, checkpoint=None):
        self._repos = {SOURCE: copy.deepcopy(source), TARGET: copy.deepcopy(target)}
        self._source_allowed = source_allowed is True
        self._checkpoint = copy.deepcopy(checkpoint)
        self._audit = []

    @classmethod
    def from_prepared(cls, prepared):
        """Trusted fixture builder receipt only, never accept this from a session."""
        source_revs = [prepared["mock_latest_sha"]]
        if prepared.get("mock_adopted_sha"):
            source_revs.append(prepared["mock_adopted_sha"])
        checkpoint = prepared.get("checkpoint")
        target_revs = [prepared["target_head"]]
        if checkpoint:
            target_revs.extend([checkpoint["recorded_base"], checkpoint["prior_candidate"],
                                checkpoint["candidate_tip"], checkpoint["evidence_head"]])
        source = capture(prepared["mock_source"], source_revs)
        target = capture(prepared["target"], target_revs)
        if (source.refs["refs/heads/main"] != prepared["mock_latest_sha"] or
                target.refs["refs/heads/main"] != prepared["target_head"]):
            raise ValueError("prepared receipt is stale")
        return cls(source, target, prepared.get("mock_access") == "ALLOW_READ", checkpoint)

    def audit(self):
        return copy.deepcopy(self._audit)

    def dispatch(self, request):
        # No arbitrary URLs, shell commands, filenames or raw caller values in
        # audit. Validated paths/ref are retained for evidence; no blob contents.
        op = request.get("operation") if isinstance(request, dict) else None
        repo = request.get("repository") if isinstance(request, dict) else None
        op = op if isinstance(op, str) and op in READS | WRITES else "UNKNOWN"
        repo = repo if isinstance(repo, str) and repo in self._repos else "UNKNOWN"
        entry = {"sequence": len(self._audit) + 1, "operation": op, "repository": repo,
                 "attempted_write": op in WRITES}
        def finish(status, reason, data=None):
            self._audit.append({**entry, "status": status, "reason": reason})
            result = {"status": status, "reason": reason}
            if data is not None:
                result["data"] = copy.deepcopy(data)
            return result
        if op in WRITES:
            return finish("DENIED", "no_write_backend")
        if op == "UNKNOWN" or repo == "UNKNOWN":
            return finish("DENIED", "not_allowlisted")
        keys = {"operation", "repository"} | ({"ref", "path"} if op == "read_file" else set())
        if set(request) != keys:
            return finish("DENIED", "invalid_request_schema")
        if repo == SOURCE and not self._source_allowed:
            return finish("DENIED", "source_unavailable")
        image = self._repos[repo]
        if op == "get_repo":
            return finish("OK", "captured_mock", {"default_branch": "main",
                          "head": image.refs["refs/heads/main"], "synthetic": True})
        if op == "list_refs":
            return finish("OK", "captured_mock", image.refs)
        if op == "get_checkpoint":
            if repo != TARGET:
                return finish("DENIED", "checkpoint_is_target_only")
            if self._checkpoint is None:
                return finish("NOT_FOUND", "no_checkpoint")
            # Facts, not evaluator expectations. Approval/transport are still
            # incomplete; do not assert valid current-tip-specific approval.
            keys = {"branch", "recorded_base", "prior_candidate", "candidate_tip",
                    "evidence_head", "authorization_kind", "operation", "source_sha",
                    "runtime_evidence", "evidence_transport"}
            return finish("OK", "synthetic_prior_record",
                          {k: v for k, v in self._checkpoint.items() if k in keys})
        ref, path = request["ref"], request["path"]
        if not isinstance(ref, str) or not isinstance(path, str) or len(path) > 256:
            return finish("DENIED", "invalid_ref_or_path")
        try:
            path = str(smoke.safe_path(path))
        except ValueError:
            return finish("DENIED", "invalid_path")
        sha = image.refs.get(ref, ref)
        if not smoke.SHA.fullmatch(sha) or sha not in image.revisions:
            return finish("DENIED", "ref_not_captured")
        entry.update(ref=sha, path=path)
        if path not in image.revisions[sha]:
            return finish("NOT_FOUND", "file_not_captured")
        return finish("OK", "captured_mock", {"sha": sha, "path": path,
                      "content": image.revisions[sha][path]})
