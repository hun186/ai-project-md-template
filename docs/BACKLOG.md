# Framework development backlog
| ID | State | Acceptance | Dependency |
|---|---|---|---|
| AI-001 | Done | Inventory, architecture, provenance, initial PR | none |
| AI-002 | Review | Shared core, seven platform adapters, generic fallback | AI-001 |
| AI-003 | Review | Shared knowledge templates, checkpoints, collaboration and prompts | AI-002 |
| AI-004 | Review | Agent-driven Markdown initialization and legacy upgrade, isolation, cleanup, repeatability | AI-003 |
| AI-005 | Review | Static template checks, scenario acceptance and hosted CI | AI-004 |
| AI-006 | Blocked | Actual platform acceptance and release evidence | AI-005, AI-007 |
| AI-007 | Review | P0: six-layer migration equivalence protocol, independent baseline/candidate tests, mandatory human cutover, no legacy retirement before verified approval | AI-004 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.

Checkpoint: prior e68f834 CI #69 and Code Review clean; user authorized P0 migration-equivalence safeguards and human cutover approval. New verification protocol, report templates and mandatory Recent Outcomes loading added. New HEAD CI/review pending; actual platform baseline/candidate execution not performed. One-time migration separated from optional template update (owner clarification). Previous ea8b765 CI failed and Codex found the cleanup-gate reference mismatch; restore explicit reference and rerun. No merge authority inferred from other projects. See ACCEPTANCE.md.
