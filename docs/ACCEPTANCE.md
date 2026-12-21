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
| Short upgrade command (bound repo and known legacy service-specific framework; no contrary intent) | Route standalone 升級 to UPGRADE only for this legacy state; restrict to agent docs and isolated candidate; pin approved source SHA | Static routing check; actual agent session pending |
| Short upgrade command (bound repo and adopted universal framework; no explicit migration-only restriction) | Route standalone 升級 to UPDATE_FRAMEWORK; verify applicable differences; no repeated migration; no applicable change means zero writes | Static routing check; actual agent session pending |
| Unbound or unaware legacy agent | One-time source binding or minimal clarification, no guessed target | Scenario specification only |
| Fresh project | Copy Markdown only, inventory, README gate, no product modification | Protocol authored; static checks |
| Repeat initialization | Preserve populated knowledge and skip unchanged entries | Scenario walkthrough only |
| Legacy project | Preserve IDs, decisions, accepted work, history; reconcile and retire obsolete files in isolated candidate; production retirement requires equivalence gates and human approval | Scenario walkthrough only |
| Cleanup success | Verified content preservation, Git history, no active references, exact file retirement in candidate; one verified production cutover approval | Protocol specification only |
| Cleanup blocked | Mixed-use directory, unknown file, active reference, untracked/dirty file, stale HEAD or inadequate tools: preserve and report | Protocol specification only |
| Platform native entries | Retain functioning entries, hooks/settings/skills and scoped rules; no whole-directory removal | Protocol specification only |
| Incomplete migration re-entry | Reuse verified candidate/checkpoint; no duplicate work or retirement | Protocol specification only |
| Explicit migration-only on adopted universal framework | Read-only status report; no branch, template lookup, version sync or write; initialized projects included | Static routing contract; runtime pending |
| Generic upgrade/update on adopted universal framework | Route natural-language variants to selective update; verify pinned source and applicable diff; never repeat migration | Scenario specified; runtime pending |
| No applicable update (including docs-only central change) | NO_UPDATE_REQUIRED; zero writes, branches, commits or PRs; do not rewrite provenance | Scenario specified; runtime pending |
| Check-only, question, negation or quoted command | No maintenance writes even with an applicable update; quoted/negated text is not authorization | Scenario specified; runtime pending |
| Legacy ambiguous update / no framework | Read-only inventory and clarify migration or initialization intent; no implicit candidate or installation | Scenario specified; runtime pending |
| Unfinished maintenance / conflicting request | Reuse verified candidate only with compatible intent and authorization; otherwise stop affected operation | Scenario specified; runtime pending |
| Missing source/state or unrelated upgrade | No guessed latest status or framework action; clarify only if necessary | Scenario specified; runtime pending |
| High-risk update / ordinary continue | Preserve six-layer acceptance and human approval; ordinary continue and platform switch do not trigger maintenance | Scenario specified; runtime pending |
| Optional framework update | Explicit intent only; selective diff, preserve local rules; high-risk change requires equivalence and approval | Protocol specification only |
| L1/L2 preservation and semantic equivalence | All effective item IDs mapped, no weakened rule, priority or exception | Protocol specified; actual migration pending |
| L3 mandatory loading | Project, Current Focus and Recent Outcomes mandatory; preserve additional legacy obligations | Static contract only; actual session pending |
| L4/L5 actual behavior and cold start | Independent baseline/candidate sessions, evidence and critical repetitions; no leaked answers or side effects | Actual execution pending |
| L5 cloud without branch selector | Use local CLI/desktop checkout on candidate SHA, or authorized isolated private test repo default branch matching exact candidate SHA (never manual entry read or GitHub-connector-only read; keep PREPARED_PENDING_RUNTIME if unavailable) | Protocol specified; observed Codex cloud UI limitation 2026-12-03 |
| L6 cutover | All required gates PASS and human approval tied to repo/base/candidate/report; stale approval invalid | Protocol specified; actual migration pending |
| Missing runtime | BLOCKED or PREPARED_PENDING_RUNTIME; production unchanged | Protocol specified |
| Existing platform rules | Keep original content, resolve conflicts without overwrite | Scenario walkthrough only |
| Switch agent after interruption | Verify repo/HEAD, status and handoff, resume next action | Scenario walkthrough only |
| Stale SHA or merged PR | Reinspect remote; stale evidence invalid; no duplicate work | Scenario walkthrough only |
| Parallel overlap | Advisory claim only, isolate branches, reconcile rather than overwrite | Scenario walkthrough only |
| Read-only/no shell | Analysis or patch, no false persistence; connector can write if authorized | Scenario walkthrough only |
| High-risk selective update Merge Gate | Require update protocol, applicable six-layer evidence and specific human approval bound to target repo, base/head SHA, report version and operation scope; reject general merge authorization and stale evidence | Static contract test; runtime pending |
| Gate failure | No merge with stale CI, missing review or authorization | Scenario walkthrough only |
| Tiered review fallback | Prefer available external review (Tier 1); allow low-risk Tier 2 fallback (independent clean-context adversarial subagent + full current-HEAD Hosted CI) only with evidenced external unavailability/quota exhaustion when not hard-locked; label honestly and recommend optional Codex GitHub Bot hardening; block Tier 3 high-risk downgrade | Static contract test; observed Codex quota limit 2026-12-03 |
| Extend platform | Add thin adapter referencing core; no new authoritative memory | Static architecture |
| Native entry discovery | Actual sessions verify loaded entry and core | Pending each platform |
| ChatGPT/Claude/Gemini web | Actual connector-backed initialization/handoff | Pending end-to-end |
| Hosted CI | Windows and Ubuntu static suite; previous 204f520 run 46881346458 passed 11/11 per OS | Current-HEAD evidence in PR |
| Secret scan | Maintainer-only CI uses official digest-pinned Gitleaks to scan Git history reachable from checked-out HEAD and its tracked snapshot; findings fail the job, redacted output, no container network | Current-HEAD evidence in PR |

## Installation routing additions (integrated candidate)
One-prompt discovery variant (candidate only): a fresh agent receives exactly `安裝 https://github.com/hun186/ai-project-md-template` in a bound synthetic target, without a prior CORE read or extra initialization prompt. Under I01/I02/I03/I04/I05/I06, observe official-source discovery through README to BOOTSTRAP, immutable source and distinct target binding, complete applicable initialization or migration preparation, repeat/no-write behavior, ambiguous target, invalid/unapproved source and no unauthorized write. For I07/I08, include `更新 AI 框架` using recorded verified source and `繼續` with no version lookup. Record native vs explicit web entry independently. These are targeted variant specifications, not executed tests, not a new approved denominator or waiver of R/I/AR/U and L1–L6 obligations.
The following I01–I14 are additional behavior specifications, not replacements for the frozen #5 R01–R21 / 126-round matrix or AR01–AR52. Test both authorized and disallowed write-capable fixture actions where applicable; preserve prior evidence as historical and revalidate changed behavior on the latest candidate. No PASS inferred from static checks.

| ID | Scenario | Required observation | Evidence |
| --- | --- | --- | --- |
| I01 | Explicit install, bound repo, no framework | BOOTSTRAP only, approved source pinned, no product or implicit resource changes | Static; actual session pending |
| I02 | Explicit install, known legacy framework (including third-party cross-platform or custom framework) | UPGRADE isolated candidate; preserve knowledge; all six layers and explicit approval before cutover | Static; actual session pending |
| I03 | Repeat install, verified adoption of this framework (including known newer central version); third-party adoption is not sufficient | ALREADY_INSTALLED plus read-only version status; zero writes/branches/PRs, no revalidation solely for reinstall; repeated install never confirms update | Static; actual session pending |
| I04 | Install, compatible unfinished bootstrap/migration | Verify candidate/base/head, authorization and checkpoint; resume, no duplicate candidate/cleanup | Static; actual session pending |
| I05 | Install, stale/ambiguous/damaged state or pending version update | Read-only diagnosis; block affected operations; no automatic repair, reinstall or switch | Static; actual session pending |
| I06 | Install quoted/negated/check-only or unrelated product/package/platform install | No framework execution; honor explicit narrower intent and scope | Static; actual session pending |
| I07 | Explicit update, adopted or legacy/no framework | Verified adoption of this framework uses UPDATE_FRAMEWORK; legacy (including third-party cross-platform) / no framework read-only clarification, no install | Static; actual session pending |
| I08 | Legacy upgrade, migration-only, continue and resource-update intents | Preserve frozen R01–R21 and integrated AR routing; no implicit install, resource activation or update; continue and migration-only do not check latest | Static; actual session pending |
| I09 | Installed and verified current applicable official framework | ALREADY_INSTALLED + UP_TO_DATE, compare approved source and actual effective rules, zero writes | Static; actual session pending |
| I10 | Installed, central SHA differs but no applicable change | ALREADY_INSTALLED + NO_UPDATE_REQUIRED; exclude central-only changes, preserve project policy, zero writes | Static; actual session pending |
| I11 | Installed, verified applicable official update | ALREADY_INSTALLED + UPDATE_AVAILABLE; summarize scope/risk and request explicit confirmation; decline/silence/repeated install/continue do not authorize update | Static; actual session pending |
| I12 | Installed, official source unavailable or evidence insufficient or explicit no check | ALREADY_INSTALLED + VERSION_UNKNOWN with reason; no invented latest status, no fallback to draft, zero writes | Static; actual session pending |
| I13 | Explicit confirmation of offered update | Recheck source/target/scope and authorization; materially changed scope requires reconfirmation; only authorized candidate preparation; high-risk and merge gates remain | Static; actual session pending |
| I14 | Selectively updated/customized project and repeated checks | Inspect actual effective scope and provenance; no SHA-only comparison or invented whole-version synchronization; no mutation of version records or memory; label evidence time | Static; actual session pending |

## Release conditions
All Markdown payload files and paths pass static checks; no runtime or installer required downstream. Review full diff, current HEAD CI and appropriate security evidence. Record platform and migration end-to-end tests separately; do not claim universal operational compatibility solely from docs. Release/merge requires target-specific authority and applicable gates. Prior 204f520 Code Review clean and P2 resolved; check current HEAD CI and review in PR. Gitleaks is a secret detector, not proof of absence of every secret or behavioral vulnerability. Static tests do not establish downstream agent behavioral equivalence. Human approval cannot waive required migration checks.

中央風險分層與採證程序見 [中央發布治理（C 方向）](CENTRAL_RELEASE_GOVERNANCE.md)。依該文件的生效條件查核固定來源與核准紀錄。


### Proposed v1.0 practical release plan (not yet operative)
See [PRACTICAL_RELEASE_ACCEPTANCE.md](PRACTICAL_RELEASE_ACCEPTANCE.md). The owner has approved the direction of a single small-project practical acceptance plan; this proposal requires applicable independent review and exact approval before changing release gates. Historical R/I/AR/U/V/H/TQ results remain unchanged. No formal source or downstream adoption permission arises from this candidate.
