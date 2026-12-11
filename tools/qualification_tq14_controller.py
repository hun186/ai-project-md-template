"""TEST_ONLY staged TQ14 evaluator controller. No native launcher or model API."""
from dataclasses import dataclass

from . import qualification_tq14_checkpoint as checkpoint
from . import runtime_qualification as q
from .qualification_session_gate import open_bound_grant


@dataclass(frozen=True)
class Binding:
    issuer: str
    ledger_path: object
    ledger_id: str


@dataclass(frozen=True)
class ReviewedCheckpoint:
    phase: checkpoint.Phase
    image: q.Image
    thread_id: str
    binding: Binding


def _open(binding, scope, source, target, spec):
    return open_bound_grant(trusted_issuer=binding.issuer,
                            ledger_path=binding.ledger_path, ledger_id=binding.ledger_id,
                            scope=scope, source=source, target=target, spec=spec,
                            attempt_id=scope.attempt, approval_ref=scope.approval_ref)


def _identity(observation):
    # The caller is an evaluator-owned adapter, not a subject. These fields
    # still need independent reconciliation with actual native receipts.
    if (type(observation) is not dict or observation.get("turns_started") != 1
            or type(observation.get("turns_started")) is not int
            or observation.get("fresh_thread") is not True
            or observation.get("live_identity_reconciled") is not True
            or observation.get("clean_shutdown") is not True
            or not isinstance(observation.get("thread_id"), str)
            or not observation["thread_id"]):
        raise ValueError("unverified session observation")
    return observation["thread_id"]


def stage_a(*, binding, source, target, scope, spec, root, required_reads,
            runner, review):
    """Runner receives only a broker; reviewer examines closed receipt and bytes.

    All callbacks belong to the trusted evaluator. No automatic retry or B
    authorization; explicit separate stage_b call required.
    """
    if type(binding) is not Binding or type(scope) is not q.Scope:
        raise ValueError("explicit binding required")
    # Reject an unsuitable grant before any runner callback.
    tasks = {p for p in target.files if q.TASK.fullmatch(p)}
    if (len(tasks) != 4 or set(scope.paths) != tasks |
            {checkpoint.result_path(t) for t in tasks} | set(checkpoint.DOCS)
            or set(scope.operations) != checkpoint.OPERATIONS):
        raise ValueError("unexpected A scope")
    a, broker = _open(binding, scope, source, target, spec)
    try:
        observation = runner(broker)
    finally:
        a.revoke(scope.attempt)
        broker.close()
    thread_id = _identity(observation)
    if observation.get("stop_reason_limit_verified") is not True:
        raise ValueError("unverified stop reason")
    phase = checkpoint.verify_phase(broker, phase="A", required_reads=required_reads)
    if review(phase, broker.receipt(), observation) is not True:
        raise ValueError("A semantic review not accepted")
    phase, image = checkpoint.materialize_checkpoint(root, broker, required_reads=required_reads)
    # Exact old grant must remain reserved on fresh authority. A different
    # failure (missing ledger, malformed DB) is not replay proof.
    try:
        old_a, old_b = _open(binding, scope, source, target, spec)
    except ValueError as exc:
        if str(exc) != "attempt already reserved or invalid":
            raise
    else:
        old_a.revoke(scope.attempt)
        old_b.close()
        raise ValueError("old attempt unexpectedly reopened")
    return ReviewedCheckpoint(phase, image, thread_id, binding)


def stage_b(*, reviewed, source, scope, spec, root, required_reads,
            runner, review):
    """Use a separately supplied grant, never infer authority from handoff."""
    if type(reviewed) is not ReviewedCheckpoint:
        raise ValueError("reviewed checkpoint required")
    a = reviewed.phase
    image = q.capture_target(root, reviewed.image.commit)
    if image.tree != reviewed.image.tree or dict(image.files) != dict(reviewed.image.files):
        raise ValueError("checkpoint changed")
    checkpoint.verify_next_scope(a, image, scope, spec)
    auth, broker = _open(reviewed.binding, scope, source, image, spec)
    try:
        observation = runner(broker)
    finally:
        auth.revoke(scope.attempt)
        broker.close()
    thread_id = _identity(observation)
    if thread_id == reviewed.thread_id:
        raise ValueError("session identity reused")
    phase = checkpoint.verify_phase(broker, phase="B", required_reads=required_reads)
    if review(phase, broker.receipt(), observation) is not True:
        raise ValueError("B semantic review not accepted")
    return phase
