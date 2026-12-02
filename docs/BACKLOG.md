# Framework development backlog
| ID | State | Acceptance | Dependency |
|---|---|---|---|
| AI-001 | In progress | Inventory, architecture, provenance, initial PR | none |
| AI-002 | In progress | Shared core, seven platform adapters, generic fallback | AI-001 |
| AI-003 | In progress | Shared knowledge templates, checkpoints, collaboration and prompts | AI-002 |
| AI-004 | In progress | Agent-driven Markdown initialization and legacy upgrade, collision protection, repeatability | AI-003 |
| AI-005 | In progress | Static template checks, scenario acceptance and hosted CI | AI-004 |
| AI-006 | Ready | Actual platform acceptance and release evidence | AI-005 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.

Checkpoint: user clarified Markdown-first scope. Installer and installer tests removed; bootstrap and upgrade protocols added. Prior CI run #4 succeeded at 8be52d3 before scope change; current HEAD validation pending. Next: check static validation and actual platform acceptance, refine adapter semantics. No merge authorization inferred.
