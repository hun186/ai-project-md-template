# Architecture / ADR-0001
Status: proposed in bootstrap PR.
Platform native entry files route to a single template/.ai core. Web agents use explicit repository-scoped prompts; no automatic file loading assumed. Template developer state lives under docs/ and is not installed downstream. Git tracks canonical shared project knowledge; code, tests and reproducible behavior establish factual claims. Private platform memory is advisory. Use progressive loading, bounded active summaries and archive indexes. No platform-specific duplicate knowledge stores. Markdown-first and agent-driven: no installer, runtime or shell required downstream. Python static checks are optional template-maintainer tooling only. No atomic lock implied by Markdown; use isolated branches, current-head checks and conflict reconciliation. Preserve existing native instructions and legacy files until reviewed. Platform adapters cannot relax core safety rules. Release requires actual evidence and target-specific authorization.

## ADR-0002: Remove installer requirement
2026-12-02: user clarified that the deliverable is a portable Markdown template, not framework management software. Remove installer and installer-specific tests; initialization and upgrade are executed by agents following BOOTSTRAP.md and UPGRADE.md. Preserve collision and authorization safeguards. Static validation remains maintainer-only.

## ADR-0003: Preserve agent behavior, not just files
2026-12-02: owner approved six-layer migration equivalence verification, agent-generated independent baseline/candidate regression, and a human cutover gate bound to verified candidate SHA. Formal retirement cannot precede required runtime evidence or approval. Restore mandatory Recent Outcomes loading; preserve all target-specific mandatory routing. Upgrade testing stays isolated; no installer or runtime added to downstream payload. Supersedes earlier automatic production retirement scope.

## ADR-0004: One-time migration versus optional maintenance
Owner clarified that upgrading is a one-time move from a service-specific framework, not a recurring version update. Already adopted universal projects return read-only status on upgrade. Optional updates require explicit intent, selective integration and risk-based acceptance; changing agent services only requires resuming work.
