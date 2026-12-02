# Framework development backlog
| ID | State | Acceptance | Dependency |
|---|---|---|---|
| AI-001 | In progress | Inventory, architecture, provenance, initial PR | none |
| AI-002 | In progress | Shared core, seven platform adapters, generic fallback | AI-001 |
| AI-003 | In progress | Shared knowledge templates, checkpoints, collaboration and prompts | AI-002 |
| AI-004 | In progress | Safe installer and legacy upgrade, collision protection, repeatability | AI-003 |
| AI-005 | In progress | Static and simulated regression suite and hosted CI | AI-004 |
| AI-006 | Ready | Actual platform acceptance and release evidence | AI-005 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.

Checkpoint: shared templates, additive installer, tests and CI committed. Next: verify hosted results, implement safe legacy reconciliation and check platform-specific semantics. No merge authorization inferred.
