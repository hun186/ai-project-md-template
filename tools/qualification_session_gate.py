"""TEST_ONLY evaluator bootstrap used before a subject transport starts."""
from . import runtime_qualification as q
from .qualification_attempt_ledger import AttemptLedger, PersistentAttemptAuthority


def open_bound_grant(*, trusted_issuer, ledger_path, ledger_id, scope, source,
                     target, spec, attempt_id, approval_ref):
    """Open one explicit evaluator grant; no implicit provisioning or fallback.

    Caller supplies independently established scope, attempt, approval and
    ledger identity. This comparison does not authenticate the caller.
    """
    if (type(scope) is not q.Scope or scope.attempt != attempt_id
            or scope.approval_ref != approval_ref or scope.issuer != trusted_issuer):
        raise ValueError("evaluator grant binding mismatch")
    ledger = AttemptLedger(ledger_path, ledger_id)
    authority = PersistentAttemptAuthority(trusted_issuer, ledger)
    authority.issue(scope, source, target, spec)
    try:
        broker = authority.open(attempt_id)
    except BaseException:
        authority.revoke(attempt_id)
        raise
    return authority, broker
