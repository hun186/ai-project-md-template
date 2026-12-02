# Framework development backlog
| ID | State | Acceptance | Dependency |
|---|---|---|---|
| AI-001 | In progress | Inventory, architecture, provenance, initial PR | none |
| AI-002 | Ready | Shared core, seven platform adapters, generic fallback | AI-001 |
| AI-003 | Ready | Shared knowledge templates, checkpoints, collaboration and prompts | AI-002 |
| AI-004 | Ready | Safe installer and legacy upgrade, collision protection, repeatability | AI-003 |
| AI-005 | Ready | Static and simulated regression suite and hosted CI | AI-004 |
| AI-006 | Ready | Actual platform acceptance and release evidence | AI-005 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.
