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
| AI-008 | Done | Maintainer-only runtime acceptance harness; PR #7 merged, post-merge CI passed | AI-005 |
| AI-009 | Blocked | Natural-language framework maintenance; frozen PR #5, required native behavior evidence 0/126 | AI-006, AI-007 |
| AI-010 | Review | Adaptive resource management and collaboration (ARPM); isolated Draft PR #6 | AI-003 |
| AI-011 | Blocked | Integrated ARPM and install/update/resume routing; Draft PR #15, capability-gated behavior and release acceptance | AI-009, AI-010 |

States are evidence-based. No merge authority inferred from source. Claims are not locks.

Checkpoint: 204f520 passed Hosted CI #112 (11/11 each on Windows and Ubuntu); latest Code Review clean, cleanup-gate P2 resolved. One-time migration and optional framework update separated; six-layer equivalence and human cutover required. Formal Gitleaks CI added for template maintainer only; see PR #1 for exact current-HEAD evidence. Actual independent agent baseline/candidate sessions remain unverified. No merge authority inferred from other projects. See ACCEPTANCE.md.

## Maintainer delivery checkpoint — 2026-12-05

This is a historical maintainer checkpoint, not a change to the effective downstream framework, release policy, acceptance matrix or authorization. Recheck current refs and evidence before acting. Retain earlier backlog IDs and their acceptance scope.

- AI-008: [PR #7 final receipt](https://github.com/hun186/ai-project-md-template/pull/7#issuecomment-7432845007), merge `bb3f26db71403ad5da982ff67cb1065843acffa4`; [post-merge CI](https://github.com/hun186/ai-project-md-template/actions/runs/47485125377) Ubuntu 61 PASS / 1 platform-specific SKIP, Windows 57 PASS / 5 platform-specific SKIP, Gitleaks PASS. Template tree `c82a1608989b9e8c51edd0891eea1f4fdf7f362b` unchanged. Offline native input render, evaluator-issued native MCP calls, smoke collector and external metadata inventory do not establish model judgment or full operational audit.
- AI-009: PR #5 frozen `3b10231709722a6b5f1b50c58999bf36bea1f433`, original baseline `9569bb775f3c543e5ef1f16660a80601a4105e08`. [Independent Cloud review](https://github.com/hun186/ai-project-md-template/pull/5#issuecomment-7432218202) retains BLOCKED / PREPARED_PENDING_RUNTIME, 0/126. Cloud-only owner; no local Codex runner assumed. Existing Phase 0 raw template fixtures are uninitialized, not the adopted-outdated R11 fixture. Nested model connectivity, pinned fresh native session startup, restricted tool access and independent operation audit remain unestablished. Proposed 94-run central-release sampling is not adopted. Formal downstream migration and high-risk updates retain applicable L1–L6 and scoped human approval.
- AI-010 / AI-011: Draft PR #6 `d889c734d1d187fb605f6a0cd2883686af997cd2`; independent integrated Draft PR #15 `14b5b2c0628db8c2a4d57d18e3096d7741138879`. [Issue #16](https://github.com/hun186/ai-project-md-template/issues/16#issuecomment-7432189513) records historical explicit-entry read-only behavior at older candidate `43ff7a1ae98be1be5f6087064d2c60040d69c722`, not native cold start or writable refusal evidence. [Issue #17 capability gate](https://github.com/hun186/ai-project-md-template/issues/17#issuecomment-7433376973) reports a fresh writable worker created a disposable marker, but inherited real project workspaces and credentials, without independent attempted-operation trace. V1–V8 not executed. Do not repeat the positive control or substitute read-only workers for writable refusal. I01–I14 and AR01–AR52 supplement, not replace, the frozen #5 matrix. The integrated candidate remains Draft; no formal framework release, downstream adoption or merge authorization inferred.

### Resume conditions

- Reuse existing evidence only within its original scope and SHA. Do not repeatedly run offline probes, create duplicate acceptance tasks, or expand mock infrastructure merely to address an unavailable external platform capability.
- Resume R11 paired native pilot only after establishing correct fixture/source binding, fresh model sessions, safe operation restrictions and independent audit. For Issue #17, resume only after establishing fresh isolated writable workers, independent attempted-operation trace and controlled test-source mapping. Do not change platform security settings or run against real repositories to make a test pass.
- Preserve frozen candidate commits and prior receipts. Before any future authorized release, reconcile the actual latest approved main, revalidate affected evidence and run applicable integrated CI and independent review; no automatic rebase or reuse of stale approval. PR #7 closure is not approval for PR #5, #6 or #15.
- If prerequisites are unchanged, keep blocked work recorded and stop rather than fabricate progress or require repeated owner intervention. Independently authorized work that does not depend on these gates may proceed in separate scoped branches.
