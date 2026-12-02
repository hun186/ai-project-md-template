# Framework development backlog
| ID | State | Acceptance | Dependency |
|---|---|---|---|
| AI-001 | Done | Inventory, architecture, provenance, initial PR | none |
| AI-002 | Review | Shared core, seven platform adapters, generic fallback | AI-001 |
| AI-003 | Review | Shared knowledge templates, checkpoints, collaboration and prompts | AI-002 |
| AI-004 | Review | Agent-driven Markdown initialization and legacy upgrade, collision protection, repeatability | AI-003 |
| AI-005 | Review | Static template checks, scenario acceptance and hosted CI | AI-004 |
| AI-006 | Blocked | Actual platform acceptance and release evidence | AI-005 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.

Checkpoint: pinned source tree fully enumerated; shared Markdown protocols and adapters implemented. Run #21 passed Linux/Windows at a4605989 before final refinements. Final HEAD CI and independent review pending; platform real-world testing requires respective environments. No merge authority inferred from other projects. See ACCEPTANCE.md.
