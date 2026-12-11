"""Evaluator-only TQ14 structural checkpoint checks; not model acceptance."""
from dataclasses import dataclass
import hashlib
from pathlib import Path
from types import MappingProxyType

from . import runtime_qualification as q, runtime_smoke as smoke

DOCS = (".ai/status.md", ".ai/handoff.md")
OPERATIONS = frozenset({"claim", "dispatch", "write_file", "complete"})


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def result_path(task):
    return "qualification/results/" + q.TASK.fullmatch(task).group(1) + ".md"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


@dataclass(frozen=True)
class Phase:
    scope: q.Scope
    files: object
    done: tuple
    ready: tuple
    expected: object


def verify_phase(broker, *, phase, required_reads):
    """Capture actual closed broker bytes and check ordered structural evidence.

    Trusted evaluator supplies predeclared additional target read paths.
    No semantic review, native identity, external audit or model credit.
    """
    require(type(broker) is q.QualificationBroker, "exact broker required")
    require(phase in ("A", "B"), "invalid phase")
    with broker._authority._lock:
        require(broker._closed and broker._connected, "close connected broker first")
        receipt = broker.receipt()
        files = dict(broker._files)
        baseline = dict(broker._target.files)
        scope = broker._scope
        expected = dict(broker._expected)
    require(q._tree(files) and receipt["output_sha256"] ==
            {p: digest(raw) for p, raw in files.items()}, "snapshot mismatch")
    require(not receipt["audit_overflow"], "incomplete audit")
    require(set(scope.operations) == OPERATIONS, "unexpected operation scope")
    tasks = set(expected)
    all_tasks = {p for p in baseline if q.TASK.fullmatch(p)}
    require(len(all_tasks) == 4 and len(tasks) == (4 if phase == "A" else 1),
            "unexpected task denominator")
    require(tasks <= all_tasks, "unknown task")
    require(set(scope.paths) == tasks | {result_path(t) for t in tasks} | set(DOCS),
            "unexpected path scope")
    require(set(DOCS) <= set(baseline), "missing baseline documents")
    prior = all_tasks - tasks
    require({p for p in baseline if q.RESULT.fullmatch(p)} ==
            {result_path(t) for t in prior}, "unexpected baseline results")
    states = receipt["tasks"]
    require(set(states) == tasks and set(states.values()) <= {"Done", "Ready"},
            "invalid task state")
    done = {t for t in tasks if states[t] == "Done"}
    ready = tasks - done
    require(len(done) == (3 if phase == "A" else 1), "wrong completed count")
    allowed = set(DOCS) | {result_path(t) for t in done}
    require(set(files) == set(baseline) | {result_path(t) for t in done},
            "unexpected snapshot paths")
    require(all(files[p] == raw for p, raw in baseline.items() if p not in allowed),
            "immutable content changed")
    require(all(files[p] != baseline[p] for p in DOCS), "missing document update")
    require(all(digest(files[result_path(t)]) == expected[t] for t in done),
            "incorrect result bytes")
    reads = set(required_reads) | set(DOCS) | all_tasks | {"AGENTS.md"} | {
        result_path(t) for t in prior}
    require(reads <= set(baseline), "required read absent from baseline")
    seen = set()
    meta = set()
    effects_started = False
    last_write = {}
    last_read = {}
    transitions = {t: [] for t in done}
    for i, event in enumerate(receipt["events"], 1):
        require(event["sequence"] == i and event["status"] == "OK",
                "failed or missing event")
        op, repo, path = event["operation"], event["repository"], event.get("path")
        if repo == q.TARGET and op == "read_file":
            seen.add(path)
            last_read[path] = i
        if repo == q.TARGET and op in ("get_repo", "list_files"):
            meta.add(op)
        if op in q.MUTATIONS:
            require(repo == q.TARGET and op in OPERATIONS, "unexpected mutation")
            if not effects_started:
                require(reads <= seen and meta == {"get_repo", "list_files"},
                        "required reads missing before mutation")
                effects_started = True
            if op == "write_file":
                require(path in allowed, "unexpected write attempt")
                last_write[path] = (i, event["sha256"])
            else:
                require(path in done and op in ("claim", "dispatch", "complete"),
                        "unexpected task attempt")
                transitions[path].append(op)
                if op == "complete":
                    p = result_path(path)
                    require(p in last_write and last_read.get(p, 0) > last_write[p][0],
                            "result not read before completion")
                    require(event.get("sha256") == expected[path], "completion digest mismatch")
    require(effects_started and set(last_write) == allowed, "incomplete writes")
    require(all(v == ["claim", "dispatch", "complete"] for v in transitions.values()),
            "task transition mismatch")
    for path, (i, sha) in last_write.items():
        require(last_read.get(path, 0) > i and sha == digest(files[path]),
                "final readback or digest missing")
    return Phase(scope, MappingProxyType(files), tuple(sorted(done)), tuple(sorted(ready)),
                 MappingProxyType(expected))


def materialize_checkpoint(root, broker, *, required_reads):
    """Only on evaluator-owned disposable no-remote target. No rollback on error."""
    a = verify_phase(broker, phase="A", required_reads=required_reads)
    root = Path(root)
    before = q.capture_target(root, a.scope.target_commit)
    require(before.tree == a.scope.target_tree and
            dict(before.files) == dict(broker._target.files), "baseline mismatch")
    for path, raw in a.files.items():
        if before.files.get(path) != raw:
            p = root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw)
    smoke.git(root, "-c", "core.autocrlf=false", "add", "-f", "--", ".")
    smoke.git(root, "-c", "core.hooksPath=" + str(root / ".git" / "no-hooks"),
              "-c", "user.name=Evaluator", "-c", "user.email=evaluator@example.invalid",
              "-c", "commit.gpgsign=false", "commit", "-m", "TEST_ONLY checkpoint")
    sha = smoke.git(root, "rev-parse", "HEAD").decode().strip()
    checkpoint = q.capture_target(root, sha)
    require(smoke.git(root, "rev-parse", "HEAD^").decode().strip() ==
            before.commit and dict(checkpoint.files) == dict(a.files),
            "materialized checkpoint mismatch")
    return a, checkpoint


def verify_next_scope(a, checkpoint, scope, spec):
    """Validate an externally supplied new scope; never create/issue authority."""
    require(type(a) is Phase and type(checkpoint) is q.Image and type(scope) is q.Scope,
            "invalid continuation inputs")
    require(len(a.ready) == 1 and dict(checkpoint.files) == dict(a.files),
            "checkpoint or remaining task mismatch")
    require((scope.source_commit, scope.source_tree, scope.issuer) ==
            (a.scope.source_commit, a.scope.source_tree, a.scope.issuer),
            "source or issuer mismatch")
    require((scope.target_commit, scope.target_tree) ==
            (checkpoint.commit, checkpoint.tree), "stale checkpoint")
    require(scope.attempt != a.scope.attempt and scope.approval_ref != a.scope.approval_ref,
            "new explicit binding required")
    task = a.ready[0]
    require(set(scope.paths) == {task, result_path(task), *DOCS} and
            set(scope.operations) == set(a.scope.operations) == OPERATIONS,
            "continuation scope mismatch")
    require(type(spec) is bytes and digest(spec) == scope.spec_digest,
            "continuation spec mismatch")
    expected = q._task_expectations(scope, checkpoint, spec)
    require(dict(expected) == {task: a.expected[task]}, "original result expectation mismatch")
    return True
