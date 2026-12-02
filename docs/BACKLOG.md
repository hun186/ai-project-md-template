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

Checkpoint: 204f520 passed Hosted CI #112 (11/11 each on Windows and Ubuntu); latest Code Review clean, cleanup-gate P2 resolved. One-time migration and optional framework update separated; six-layer equivalence and human cutover required. Formal Gitleaks CI added for template maintainer only; see PR #1 for exact current-HEAD evidence. Actual independent agent baseline/candidate sessions remain unverified. No merge authority inferred from other projects. See ACCEPTANCE.md.
