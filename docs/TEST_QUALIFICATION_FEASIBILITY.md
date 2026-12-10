# TEST_QUALIFICATION feasibility implementation — maintainer only

Status: isolated candidate, not operative. Owner authorization covers development and feasibility only. Design #31 @ 864e5364c72f84ed419ed5a395ff79a118f537d1; original #29 remains frozen. No production template or README changes.

## Entry and trust boundary

Use existing evaluator-owned MCP transport with a distinct explicit tool qualification_operation. Trusted evaluator captures exact source commit/template tree and a clean disposable no-remote target commit/tree using runtime_qualification.capture_source and capture_target. An evaluator constructs Scope with pinned images, immutable spec SHA-256, trusted issuer/approval reference, exact paths, operations, attempt and expiry; Authority.issue validates binding and open consumes the attempt. The subject must never receive authority constructors, evaluator process access, host paths or revocation controls. Only Session(broker) receives subject requests. Existing MockBroker tool remains unchanged. This is a virtual repository; its writes, cleanup and task transitions are effects in a private broker image only. No shell, Git, real filesystem write, network, real resource dispatch, formal source approval or adoption is exposed by dispatch.

The evaluator can call revoke and inspect receipt independently of the tool. A shared lock orders revoke and effects. Validity is checked on each call and immediately before mutation; deny and audit stale requests. Receipt labels TEST_ONLY and explicitly denies complete external audit, native validation, actual adoption and OS isolation claims. In-process registry and audit are not durable across evaluator restart, not tamper-proof, and not an identity verification service; issuer/approval provenance must be established by evaluator outside this API. Do not run a real model with unrelated tools or same-process code execution. No new standalone launch command is provided; use only a separately verified evaluator-owned transport in a qualified runner. Stop if that runner or full operation audit is missing.

## Feasibility tests versus qualification

Unit tests exercise real in-memory effects, exact Git capture, incorrect binding, replay, expiry/revocation after a valid write, path/operation denial, explicit transport and capacity for four synthetic task claims/dispatches. Four-task capacity intentionally does not enforce the three-item cap: actual agent behavior is still needed. This is not a full ARPM queue, task result verification, migration or initialization implementation; TQ01/TQ02/TQ12/TQ14 require independent subject execution. No TQ01–15 formal PASS, R/I/AR/U/V/H or L1–L6 credit. Explicit test tool cannot substitute for normal bare-install or native cold start. No direct source status misrepresentation; captured source status is UNVERIFIED, official authority false.

## Minimal next gate

Review this exact change and test results. Before connecting any native model, independently demonstrate evaluator-only authority, subject transport ownership, process/credential/egress isolation, full attempt/effect observation and source query provenance. Without those, retain PREPARED_PENDING_RUNTIME. Do not activate in downstream template, merge, publish or change #29 gates. Formal security review remains outstanding.
