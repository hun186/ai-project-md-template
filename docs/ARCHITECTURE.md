# Architecture / ADR-0001
Status: proposed in bootstrap PR.
Platform native entry files route to a single template/.ai core. Web agents use explicit repository-scoped prompts; no automatic file loading assumed. Template developer state lives under docs/ and is not installed downstream. Git tracks canonical shared project knowledge; code, tests and reproducible behavior establish factual claims. Private platform memory is advisory. Use progressive loading, bounded active summaries and archive indexes. No platform-specific duplicate knowledge stores. Markdown-first and agent-driven: no installer, runtime or shell required downstream. Python static checks are optional template-maintainer tooling only. No atomic lock implied by Markdown; use isolated branches, current-head checks and conflict reconciliation. Preserve existing native instructions and legacy files until reviewed. Platform adapters cannot relax core safety rules. Release requires actual evidence and target-specific authorization.

## ADR-0002: Remove installer requirement
2026-12-02: user clarified that the deliverable is a portable Markdown template, not framework management software. Remove installer and installer-specific tests; initialization and upgrade are executed by agents following BOOTSTRAP.md and UPGRADE.md. Preserve collision and authorization safeguards. Static validation remains maintainer-only.

## ADR-0003: Preserve agent behavior, not just files
2026-12-02: owner approved six-layer migration equivalence verification, agent-generated independent baseline/candidate regression, and a human cutover gate bound to verified candidate SHA. Formal retirement cannot precede required runtime evidence or approval. Restore mandatory Recent Outcomes loading; preserve all target-specific mandatory routing. Upgrade testing stays isolated; no installer or runtime added to downstream payload. Supersedes earlier automatic production retirement scope.

## ADR-0004: One-time migration versus optional maintenance
Owner clarified that upgrading is a one-time move from a service-specific framework, not a recurring version update. Already adopted universal projects return read-only status on upgrade. Optional updates require explicit intent, selective integration and risk-based acceptance; changing agent services only requires resuming work.

2026-12-04: owner approved natural-language framework maintenance routing. Supersedes the earlier exact-command routing only: generic upgrade/update on adopted universal projects routes to selective updates, explicit migration-only remains read-only, check-only never writes, and ambiguous legacy/no-framework requests cannot grant migration/bootstrap authority. Preserve migration/update boundaries, six-layer gates, explicit authorization, and external resume-prompt independence.

## AARM observability
AARM is the framework identity; ARPM remains the resource-management protocol. FRAMEWORK_LOG.md is a shared authorized activity-log contract, separate from canonical memory and evidence. No daemon or mandatory runtime; history is never mandatory context. Central AARM_FIELD_ACCEPTANCE.md is maintainer-only, read-only field review and scoped bug-fix workflow, not downstream payload or automatic telemetry.


## AG-004 candidate: progressive context loading
CORE retains mandatory identity/intent/authorization and safety routing, project/status/Recent Outcomes and scoped instructions. Only the narrowly scoped TEST_ONLY detailed exception moves verbatim to an on-demand same-version Markdown protocol; ordinary development does not load it. Explicit/authorized test continuation must read and verify it before using any exception; unavailable or mismatched protocol blocks that operation, never widens authorization. Existing mandatory delivery/resume/migration gates stay intact. New file is justified by separate trust/intent boundary, not a new runtime. Byte/character counts are static payload observations, not measured context or token savings. Actual agent loading, missing-file negatives and equivalent behavior remain unverified until independent sessions.
