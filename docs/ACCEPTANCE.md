# Acceptance matrix
Evidence classification: static checks (files/references), scenario walkthrough (reasoning about a hypothetical state), hosted CI (executed tests), actual platform execution (real agent session). Never equate the first three with the fourth.
## Native instruction discovery reference (checked 2026-12-02)
- Codex: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Claude Code: https://code.claude.com/docs/en/memory
- Gemini CLI: https://geminicli.com/docs/cli/gemini-md/
- Copilot surface support: https://docs.github.com/en/copilot/reference/custom-instructions-support
Web adapters use explicit instructions with repo access, not guaranteed automatic loading. Native adapters are intentionally brief and request the shared core; no automatic loading of all project memory. Actual behavior varies with permissions, configuration and product surface.

## Acceptance scenarios
| Case | Expected result | Evidence status |
|---|---|---|
| Short upgrade command (bound repo/framework) | Route 升級 to UPGRADE; restrict to agent docs; pin approved source SHA | Static routing check; actual agent session pending |
| Unbound or unaware legacy agent | One-time source binding or minimal clarification, no guessed target | Scenario specification only |
| Fresh project | Copy Markdown only, inventory, README gate, no product modification | Protocol authored; static checks |
| Repeat initialization | Preserve populated knowledge and skip unchanged entries | Scenario walkthrough only |
| Legacy project | Preserve IDs, decisions, accepted work, history; reconcile and retire obsolete files under explicit upgrade intent and cleanup gate | Scenario walkthrough only |
| Cleanup success | Verified content preservation, Git history, no active references, exact file retirement; no second per-file approval | Protocol specification only |
| Cleanup blocked | Mixed-use directory, unknown file, active reference, untracked/dirty file, stale HEAD or inadequate tools: preserve and report | Protocol specification only |
| Platform native entries | Retain functioning entries, hooks/settings/skills and scoped rules; no whole-directory removal | Protocol specification only |
| Repeat upgrade | No duplicate legacy memory or backup directory; unchanged files skipped; unresolved retirement not reported complete | Protocol specification only |
| Existing platform rules | Keep original content, resolve conflicts without overwrite | Scenario walkthrough only |
| Switch agent after interruption | Verify repo/HEAD, status and handoff, resume next action | Scenario walkthrough only |
| Stale SHA or merged PR | Reinspect remote; stale evidence invalid; no duplicate work | Scenario walkthrough only |
| Parallel overlap | Advisory claim only, isolate branches, reconcile rather than overwrite | Scenario walkthrough only |
| Read-only/no shell | Analysis or patch, no false persistence; connector can write if authorized | Scenario walkthrough only |
| Gate failure | No merge with stale CI, missing review or authorization | Scenario walkthrough only |
| Extend platform | Add thin adapter referencing core; no new authoritative memory | Static architecture |
| Native entry discovery | Actual sessions verify loaded entry and core | Pending each platform |
| ChatGPT/Claude/Gemini web | Actual connector-backed initialization/handoff | Pending end-to-end |
| Hosted CI | Prior a4605989 run 46866896213 passed Windows and Linux; latest changes require fresh run | Prior baseline verified |

## Release conditions
All Markdown payload files and paths pass static checks; no runtime or installer required downstream. Review full diff, current HEAD CI and appropriate security evidence. Record platform and migration end-to-end tests separately; do not claim universal operational compatibility solely from docs. Release/merge requires target-specific authority and applicable gates. Independent review not yet confirmed.
