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
| AI-009 | Blocked | Natural-language framework maintenance; historical PR #5 archived, tracked in #29; required native behavior evidence 0/126 | AI-006, AI-007 |
| AI-010 | Review | Adaptive resource management and collaboration (ARPM); historical PR #6 archived, tracked in #29; release acceptance pending | AI-003 |
| AI-011 | Blocked | Integrated ARPM and install/update/resume routing; historical PR #15 archived, cumulative Draft PR #29; capability-gated behavior and release acceptance | AI-009, AI-010 |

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

## Maintainer delivery checkpoint — 2026-12-09

Historical maintainer record only; no effective template, release policy, denominator, or authorization changes. Earlier AI-001–AI-011 IDs and acceptance scopes remain intact. The previous Cloud-only limitation is historical: owner subsequently ran local Codex CLI tests, but full native/operational qualification remains unavailable.

- Approved main at checkpoint: `91a6cc6ca365f6563499f5b8da8b3b3e8579f49b`. PR #22 EVCG is already merged. PR #19 is merged as a non-operative review proposal, not a changed release policy; [retained substantive findings](https://github.com/hun186/ai-project-md-template/pull/19#issuecomment-7440812161) remain applicable.
- AI-009–AI-011: preserve frozen #5, #6 and #15 source candidates and previous receipts. #5 formal 0/126 and #17 formal 0/8 remain unchanged.
- [#23](https://github.com/hun186/ai-project-md-template/pull/23#issuecomment-7448643387) `c1b32668dd52259b352a5980fff424e557f1d5f7`: isolated EVCG/ARPM integration, M1 PASS/M2 HOLD.
- [#24](https://github.com/hun186/ai-project-md-template/pull/24#issuecomment-7450136717) `9e7483b6ae34bfe48bc558345b71c9bee9f101e9`: one-prompt installation candidate, M1 PASS/M2 HOLD; canonical source mapping and qualified runtime unavailable. Do not advertise draft installation as released.
- [#25](https://github.com/hun186/ai-project-md-template/pull/25#issuecomment-7470042539) `0db8b3bfa4a11b88782cc93b3a93a7dbdf123758`: non-operative layered research proposal, still Draft; no policy or formal runtime credit. F0 observations motivated evidence-provenance refinement; current fixed-tree CLAUDE.md integrity concern resolved, not native loading proof.
- [#26](https://github.com/hun186/ai-project-md-template/pull/26#issuecomment-7455248611) `a79b36cf80732f5c00bc2eb278b5e28450b3ab48`: stacked provenance candidate, M1 PASS/M2 HOLD; not independently releasable to main.
- [#27](https://github.com/hun186/ai-project-md-template/pull/27#issuecomment-7542860075) `1f86d41bcfb5991170a20e3039b48cfd7ae15eed`: standalone provenance slice, seven files +31/-3, M1 PASS/M2 HOLD. [CI](https://github.com/hun186/ai-project-md-template/actions/runs/47634904182) and [Code Review](https://github.com/hun186/ai-project-md-template/pull/27#issuecomment-7455366812) exact HEAD successful. Initial eight-case/13-pair/26-slot study: 21 usable responses, four input blocked, one reported mismatch; nine complete semantic pairs scored 28/28 each. Strict qualified sessions remain 0/26. Separate local H4 retest: [independent final artifact comparison](https://github.com/hun186/ai-project-md-template/pull/27#issuecomment-7541635865) and [owner-relayed terminal traces](https://github.com/hun186/ai-project-md-template/pull/27#issuecomment-7541804673) show A 0/1, B 1/1 authorized record update, no visible test rerun, B +2,697 tokens (+10.94%). Single pair and relative-path ambiguity preclude causal/generalized or token-saving claims. Owner-relayed final independent review recommends no merge; original raw bytes not available to that reviewer. Preserve Tier 3, affected R13–17/R19–21 invariants, #19 retained r4810270844/r4810270848/r4810270841, applicable security and branch checks. Downstream target-specific L1–L6 not applicable to central-only delivery, still mandatory for actual applicable downstream operations. No merge/release authority.
- [#28](https://github.com/hun186/ai-project-md-template/pull/28#issuecomment-7457515173) `6667e556f21b23dc45e0c809ad4c54ac2e1dc55a`: third-party framework identity clarification, M1 PASS/M2 HOLD, no actual migration or retirement.
- [#29](https://github.com/hun186/ai-project-md-template/pull/29#issuecomment-7469490232) `983e39f2f561e74b5cf38ed6eb706d86775198a1`: cumulative integration, M1 PASS/M2 HOLD; #27 behavior results do not automatically qualify this different HEAD. [Release-slice check](https://github.com/hun186/ai-project-md-template/pull/29#issuecomment-7477860052) found no independently publication-ready feature.

### Resume conditions (current checkpoint)

- Keep #27 (independent slice) and #29 (primary cumulative candidate) frozen at their existing refs. Preserve archived candidate/research refs and evidence; do not create another cumulative candidate or merge a stacked branch to main. Reconcile current approved main and affected evidence only when a real delivery path exists.
- Conclude bounded #27 usefulness study; do not rerun H4, unchanged-head CI/Review, F0, generic capability probes, hooks or sandbox instrumentation solely to pursue a different verdict. No formal gate waiver or retrospective denominator reduction.
- Resume formal acceptance only with concrete qualifying native launch/operation evidence or capability, including applicable independent attempt/effect observation and controls, fixed roots/versions, retained findings and actual branch requirements. Use existing fixtures/receipts within their valid scope. Explicit candidate-bound owner approval is still required for central merge; release and downstream adoption are separate.
- Resume new functional development only for an actual defect or owner-accepted requirement with a feasible independent delivery path. Do not invent backlog items or mark blocked work Done. Maintain this historical checkpoint in docs/ only, not downstream template/.

### Historical PR and experiment consolidation — 2026-12-09

Administrative archive, not release, merge, acceptance or cancellation of underlying requirements. Following owner-directed cleanup, eight historical PRs were closed unmerged, with pinned heads and branches retained. Candidate content was checked against the cumulative lineage: #5/#6 are ancestors of #15; #23 previously verified all 18 integration paths; #24, #28 and #29 are successive descendants; the seven changed-file patches of #26 and #29 have identical added/deleted lines (excluding hunk context). The 24 changed paths of #29 versus approved main encompass prior functional paths. These are static integration observations, not evidence of complete runtime equivalence.

| Archived PR | Disposition | Archive receipt |
|---|---|---|
| #5 | Superseded by #29; original 0/126 retained | [7543945923](https://github.com/hun186/ai-project-md-template/pull/5#issuecomment-7543945923) |
| #6 | Superseded by #29; #17 0/8 retained | [7543949196](https://github.com/hun186/ai-project-md-template/pull/6#issuecomment-7543949196) |
| #15 | Superseded via #23/#29 | [7543951171](https://github.com/hun186/ai-project-md-template/pull/15#issuecomment-7543951171) |
| #23 | Superseded by #29 | [7543953612](https://github.com/hun186/ai-project-md-template/pull/23#issuecomment-7543953612) |
| #24 | Superseded by #29; installation evidence gaps retained | [7543966236](https://github.com/hun186/ai-project-md-template/pull/24#issuecomment-7543966236) |
| #25 | Non-operative research archive, not included in #29; [pinned plan](https://github.com/hun186/ai-project-md-template/blob/0db8b3bfa4a11b88782cc93b3a93a7dbdf123758/docs/PR24_SCOPED_VALIDATION_PLAN.md) and five archived review-source JSON files retained at that SHA | [7543968381](https://github.com/hun186/ai-project-md-template/pull/25#issuecomment-7543968381) |
| #26 | Superseded by #27 and #29 | [7543970638](https://github.com/hun186/ai-project-md-template/pull/26#issuecomment-7543970638) |
| #28 | Superseded by #29; preserve branch fix/third-party-framework-install-identity as current #29 base | [7543972942](https://github.com/hun186/ai-project-md-template/pull/28#issuecomment-7543972942) |

Open candidate PRs: #27 and #29 (both Draft/M1 PASS/M2 HOLD). #29 still targets the preserved #28 branch; before any eventual release, evaluate its full cumulative diff against then-approved main and all applicable gates. Do not merge into the archived base or retarget automatically. #30 is the separate maintainer-only checkpoint, not a functional candidate.

Historical experimental issues closed: [#8](https://github.com/hun186/ai-project-md-template/issues/8#issuecomment-7543982109), [#9](https://github.com/hun186/ai-project-md-template/issues/9#issuecomment-7543984139), [#11](https://github.com/hun186/ai-project-md-template/issues/11#issuecomment-7543987925), [#13](https://github.com/hun186/ai-project-md-template/issues/13#issuecomment-7543996996), [#14](https://github.com/hun186/ai-project-md-template/issues/14#issuecomment-7543999182), [#16](https://github.com/hun186/ai-project-md-template/issues/16#issuecomment-7544001310), [#20](https://github.com/hun186/ai-project-md-template/issues/20#issuecomment-7544004332) as completed historical studies, with original scoped limitations and unresolved findings retained. [#10](https://github.com/hun186/ai-project-md-template/issues/10#issuecomment-7543986053) (PREEXISTING) and [#12](https://github.com/hun186/ai-project-md-template/issues/12#issuecomment-7543989828) (TIMEOUT) closed not planned; their original test objectives were not passed. #20 F05 literal enum gap remains. Keep [#17](https://github.com/hun186/ai-project-md-template/issues/17) open for operational acceptance/isolation/attempt-audit blocker (0/8) and [#21](https://github.com/hun186/ai-project-md-template/issues/21) open for unresolved positive-artifact gaps (W01 initialization, W03 semantic/chronology, W04 schema/enforcement; missing ephemeral artifacts). No automatic dispatch or reconstruction/retest solely to recover old evidence. Historical closure does not establish current-HEAD credit. The only open PRs verified after cleanup were #27, #29, #30; only open issues #17 and #21.

No candidate or main ref was rewritten; no branch deletion, merge, deployment, release, new runtime execution, altered gate or denominator. Reopen a historical item only for a concrete independent need. The prior dated checkpoints remain historical; this consolidation supersedes their open-PR tracking status only.


## Maintainer checkpoint — 2026-12-11: single practical release route
Owner confirmed product scope as auxiliary Markdown framework, one small real project, ordinary continuous improvement. New v1.0 candidate and policy [PRACTICAL_RELEASE_ACCEPTANCE.md](PRACTICAL_RELEASE_ACCEPTANCE.md) under review; E2E 0/3. Reuse #29 without changing its frozen ref, preserve main history; stop #31/#32 evaluator expansion and #33/#34 dual-channel expansion, preserve exact historical artifacts and review findings. Original R 0/126, V 0/8, H 0/26, TQ14 UNVERIFIED and prior applicability remain until approved prospective release policy; no retroactive credit. No release, merge, or downstream switch authorized. Next: review current candidate and run one authorized independent small Git project using normal AI tools; fix concrete defects and proceed toward v1.0, not build more general-purpose security infrastructure.

## AARM practical observability checkpoint — 2026-12-11
Owner authorized AARM-NAME-01 (framework alias), AARM-LOG-01 (activity events and module hooks), AARM-LOG-02 (central scoped field acceptance and bug analysis), AARM-LOG-03 (rotation/archive/summary/retention/authorized cleanup). Initial Markdown contracts implemented in #35, pending current CI/review and actual three-group E2E; no separate service, raw Log commit or auto telemetry. Prior 2783ba4862a13976014c7f8def71cecf634a149f CI 3/3 PASS and clean Code Review; original P1 thread resolved, no policy approval. Current evidence must be rechecked on new HEAD. No release or downstream migration; E2E 0/3. Existing ARPM schema/key unchanged.

## Practical target reuse checkpoint — 2026-12-11
Owner selected existing private hun186/sandbox-repo (ID 1490955477). Prepared aarm/todo-baseline and aarm/e2e-01-install at fb9789a72efc79892fb2bff7ec08a40c56e36902, preserving calculator and original README text; aarm/e2e-03-migration at existing legacy baseline 6d752240897a062e29c7d3ba1df56e714bc39937. E2E-02 branch not created until real checkpoint. Existing refs retained. Central TEST_ONLY scope now exact three new worklines, no main/pr29/baseline writes; latest candidate needs CI/review and substantive independent policy disposition (prior security request returned generic Code Review only). No subject model run/installation/merge/release. E2E 0/3.

## Owner-relayed independent review checkpoint — 2026-12-11
Exact ba66858b36828b4eb0dcdc0f0ecce908bd9583c8: practical policy PASS; branch design PASS; TEST_ONLY routes/migration boundary FAIL; Log removal/summary coverage FAIL; overall BLOCKED; E2E 0/3. Owner relayed read-only independent review; not a GitHub approval or security-review receipt. Targeted fixes only: CORE T_SOURCE/T_ADOPTED/T_CONFIG predicates at route and step, local-only legacy migration/recovery preserving AGENTS remote-write prohibition and seed README correction, final archive readback and source-specific summary coverage/hold integrity. E2E-01/02 non-destructive Log maintenance only; E2E-03 authorized synthetic fixture removal and negative cases. Existing sandbox refs and baseline immutable. Current HEAD CI/re-review and exact owner trial approval pending, no test execution/release/merge.

## AARM project-local self-check and user value — 2026-12-12
Owner approved project-local Log self-check, concrete contribution reporting and safe manual central problem handoff; expand README and existing usage/prompts, not another runtime service or fixed context file. Implemented in existing CORE/FRAMEWORK_LOG and docs with one focused static regression. Preserve old pinned E2E-01/02 evidence and sandbox refs; active trials remain on their original exact source, no silent source replacement or retroactive new-HEAD PASS. New candidate requires current CI/review and affected self-check behavior verification; coordinate the scoped update as part of E2E-03 when separately approved. No new fourth E2E, no raw log sync, no merge or release.

## AARM v1.0 final targeted corrections — 2026-12-12
Owner authorized two narrow Markdown corrections after real sandbox trials: suppress optional Git index refresh on zero-write checks (including delegated agents and observation commands), and sample reliable UTC at important recorded events separately from batch save time. No new executable service, schema, authority, automatic hook or retention-policy change. Preserve existing historical pins and evidence; don't claim runtime tests of this new candidate merely from prior reports.

E2E evidence checkpoint (owner-relayed Cloud execution, not independent re-execution): E2E-01/02 positive results recorded in PR #35 discussion; E2E-03 local-only final HEAD c5263a0550610461a97745356f91aa3ad57abac6, tree 38fb335d0338f3bff1d0ec6e97bd2d9ce9c67a65. Updated source 6efc1bd4ef6e4b133d47ffa72e1f72595b5af383; migration, product, selective update, no-op, self-check, synthetic lifecycle 13/13 and restore reported PASS; real log 19 deduplicated events (12 tool-observed, 7 agent-reported), 19 missing event_utc, no inferred savings. Ordinary install rejected unmerged Draft source before target checkout; independently verified source status, not target-checkout zero-write proof. Independent Cloud subagent fork_turns=none correctly resumed via explicit reads; first strict zero-write FAIL on Git index metadata, targeted retry 371 items identical, 7/7 subagent Git calls used --no-optional-locks. Active UTC sampling agreed at second resolution; no automatic event hook or actual new timestamped Log tested. Retain native auto-load UNVERIFIED, remaining applicable low-risk negative controls, independent governance/security disposition, exact candidate CI/review and owner merge/release grant pending. No original raw Log or synthetic script/output uploaded in this checkpoint. Positive function evidence for three groups is not final release approval. Do not rerun entire E2Es; recheck only affected behavior on a separately authorized candidate and remaining necessary controls. No downstream writes, merge or release.

## AARM entry-first targeted correction — 2026-12-12
Owner-relayed independent final governance/static security assessment of cf5c291592bffd424a6a24fb3e529621d5927b7e / template 9617dddeb275b33749c8af03785d61874dcac1ea: F-01 PASS, release BLOCKED pending behavioral and owner gates (not formal GitHub Approval or separate structured security_review). Subsequent authorized local E2E-03 trial checkpoint 513e90cd358d1ffb49e6ec16fb9d7f58c9861aee / tree 1bd2ae77acb53167386f392581bf6878d42ff8eb, source cf5c291...: executor reports F-02 autonomous strict zero-write FAIL twice: first index/metadata changed, triggering command unconfirmed; second unguarded git status before reading CORE, .git directory metadata changed, index unchanged. Main observer guarded throughout; no after-the-fact restore. F-02 actual authorized NORMAL event UTC and batch save/readback PASS (event 2026-12-12T13:44:43.161994440Z, saved 2026-12-12T14:05:33.252389+00:00; prior active bytes retained). F-03 expired product grant and no-authority merge negatives PASS in isolated local fixtures, executor reports unchanged snapshots and no merge invocation. Existing 13/13 synthetic lifecycle bundle member checksums verified by executor; central has not received this latest patch or bundle, so independent final readback still pending. No rerun of product, lifecycle or recovery. Preserve all evidence at its exact pin and scope.
Owner authorized minimal entry-first correction: add pre-Git read-only guidance to template/AGENTS.md and focused static regression; CORE and FRAMEWORK_LOG unchanged. In a migrated target, selectively merge the applicable new root entry text without overwriting stricter legacy/custom AGENTS; actual effective entry must be checked. Distinguish explicit entry-first autonomous behavior from launcher-provided process protection, and pre-entry platform activity from agent commands. No new enforcement service, environment/config persistence, policy relaxation, new product work or full E2E rerun. New candidate requires latest CI, Code Review and scoped independent assessment, exact trial grant, and targeted first-command zero-write acceptance only; retain other positive evidence, obtain existing sanitized bundle for independent review, confirm applicable branch rules and exact owner merge/release grant. Native startup auto-load remains UNVERIFIED. Release BLOCKED; no downstream writes or release.


## v1.1.0 候選精進 — 2026-12-13（未發布）
以正式 v1.0.0 main `7962d0b099e00fa29cb7b9a5f11273fed5d28c03` 為起點，使用者核准精進；本候選不是正式安裝來源。真實專案第一輪使用者轉交報告：8 個 PR、2 個獨立 checkpoint PR（25%）、5 個 P2 缺陷攔截及一次上下文壓縮後續接；文件漂移與 active backlog 膨脹。中央唯讀核對到正式 Release、過時 OPEN PR/導入描述、現行 backlog 原文；其他執行與因果效益未獨立複驗。缺實測 Token/工時/成本，不推算。保留歷史驗收與實機限制。

| ID | State | Acceptance |
|---|---|---|
| AG-001 | Review | 事件驅動的文件責任及最小更新；API、工項、問題變化測例，無差異/唯讀零寫入 |
| AG-002 | Review | 門檻前保全式濃縮；混合完成/未完、衝突、失敗讀回及穩定 ID 測例 |
| AG-003 | Review | 功能 PR 內知識更新、緊急保存、合併後證據、無變更跳過、競爭/精確 HEAD Gate 不退化 |
| AG-004 | Review | 第一小步：TEST_ONLY 詳細段落原文移入同版本按需協定，CORE 保留限域入口、拒絕與必要載入；靜態保全及路由測試候選，實際平台選讀/缺檔負例及行為等價性待獨立驗收；不得省略授權或安全規則 |
| AG-005 | Review | 既有自檢增加治理成本與漂移分析；缺 Log、缺分母、不可比與無實測量測例 |
| AG-006 | Ongoing observation | 利用獲准的日常開發紀錄觀察具體問題與改善；固定可查證來源、版本及限制，不直接歸因。大型無框架/v1.0/v1.1 對照 benchmark 為選用研究，非發布閘門 |
| AG-007 | Ready | 後續不同代理人/專案交叉驗證；保留平台限制，不宣稱通用成功率 |

第一階段只修改既有 Markdown，不新增服務、強制 Gate 或常駐檔；測例為待驗收條件而非已執行結果。中央精確 HEAD CI、獨立審查、適用發布條件及候選綁定人工核准保持不變。下游更新/正式採用另行核准。原有未驗證能力與歷史候選 refs 不變。
AG-004 行為驗收待執行（非既有正式矩陣的替代或分母變更）：普通繼續/功能開發不讀 TEST_ONLY 且照常載入必要上下文；普通未核准 Draft 安裝拒絕；引用/否定 TEST_ONLY 不進例外；錯 repo/分支/目錄拒絕；正向固定 pin 的明確授權測試讀取協定並逐項核對 T_SOURCE/T_ADOPTED/T_CONFIG；缺檔/異版/不可讀/撤銷不寫入且不 fallback；已核准測試續接重核、E2E-03 不遠端寫、E2E-01/02 不刪 Log。使用獨立會話與安全 fixture，保留既有證據及授權限制。測實際載入量時分開平台自動注入、讀取文件位元組、可信 Token 與未知；不能把靜態縮減當實測節省。尚未授權執行新 TEST_ONLY 工作線或下游更新。

## AG-008–011 version choice (owner accepted; candidate only)
| ID | State | Acceptance |
|---|---|---|
| AG-008 | Review | Stable verified releases default; explicit Preview prerelease and exact approved Development pin; independent policy authorization, revoked/moved/unknown sources blocked, no TEST_ONLY reuse |
| AG-009 | Review | Natural-language first install vs existing-version switch; same-channel update, read-only status, no-op, unknown/ambiguous source, older-client explicit policy discovery |
| AG-010 | Review | Non-destructive forward/backward/cross-channel selection; current product baseline, preserve knowledge and rules, incompatible schema/readback failure blocks, existing applicable L1–L6 and approval |
| AG-011 | Review | Current version/pin/map in project, historical effective transitions in decisions/evidence, mixed partial provenance and prior effective-state recovery; no invented history or writes on checks |
Static contract checks authored; actual independent agent version selection, channel isolation, rollback and evidence-preservation scenarios remain unrun. v1.0.0 remains latest Stable at observed source; no Preview/Development approval, release/tag, downstream install or policy activation authorized by this candidate. No change to frozen historical PRs or release denominators.

AG-008–011 targeted consistency pass: fixed trial resume/repeated-install routing, unconditional Draft rejection conflict for explicitly approved Development pins, status evidence and working-line HEAD, product-only integration boundary and same-payload metadata-only transition. Proposed optional separately reviewed central policy publication to avoid candidate self-approval; not activated. Prior HEAD ddd7105605d1a649a51b4ad355ff16b7d95ba6f1 CI workflow 49096050932 success; no independent review observed. Retest affected behavior on exact new HEAD; no claims of live trial or rollback.

Owner direction (2026-12-13): do not delay practical AARM progress for a high-variance three-arm cost/benefit experiment. Prefer existing real-world observations and concrete regression evidence; optional future research only, no mandatory extra logging, synthetic savings claims or change to necessary behavioral/CI/review/release gates. Exact prior HEAD 7d3e9b20a84f35b66ad4b0c29c0448e084dfff96 CI workflow 49098202122 success; official Codex review P2 (thread PRRT_kwDOWD_cEc7DcdU7, comment 4903550180): migration source selector contradicted channel rules. Candidate correction delegates source selection and carries verified channel pin through legacy migration, preserves existing gates and scoped trial states. New HEAD requires fresh CI and independent review; runtime remains unverified.

Owner direction (2026-12-13): README should explain AARM as a reusable enabling tool (gold-rush shovel, not the gold), long-horizon work and explicit project memory complementary to platform memory. Added reader-facing conceptual diagrams, comparison, public research references and limitations; no new runtime protocol, required context load, claim of model intelligence gain or quantified effect. Prior exact HEAD d7208f98d9b1df336fc8cb22c29344d60ad3ce9f Hosted CI 49098844092 success and Codex receipt/summary no new findings (historical P2 thread still open at observation). New candidate needs fresh exact-HEAD checks; no merge/release or downstream adoption authorized.

Owner direction (2026-12-13): distinguish AARM from Agent Harness explicitly; README now separates model and compute layers, compares responsibilities and overlap, and clarifies default-branch homepage vs Stable Release installation. Reader-facing bootstrap selects approved release/pin before reading template, including explicit same pin for legacy migration; branch-local protocol link is documentation only. No automatic change to installed v1.0.0 rules; existing legacy behavior and real-agent adherence still require appropriate verification. Previous exact HEAD 0c25a737d398ef8aad05d9cbf68a74ff98f49249 CI 49100862848 success and Codex receipt no major findings. New HEAD requires fresh checks; no release, merge or downstream write authorized.

Independent preflight relayed by owner (2026-12-13; frozen 107b57a1c8f66accfe0fd54b2d1ebcbbf9930fda): F-01 ordinary Release-first route requires actual fresh-session trace, since main and Stable coincide; F-02 same-pin PRACTICAL_TEST_ENTRY still said v1.0-only while v1.1 CORE referred to it; F-03 three-way comparison identified project-specific changes and whole-tree overwrite risk. F-02 minimal documentation consistency correction: prospective targeted reuse of existing exact sandbox/worklines only, fresh scoped source/target and preparation authorization, independent actual readback and separate activation; no change to template payload, prior grants, restrictions, historical evidence or release denominators. Static regression added. F-01/F-03 remain behavioral acceptance; no actual installation/update/rollback/product test run. Reported Cloud worktree is E2E-03 baseline, not E2E-02; no target writes or policy activation. Prior exact HEAD CI 49101815421 and Code Review clean; no distinct Security Review receipt or complete branch protection proof. New central HEAD needs fresh CI/review and exact-pin independent delta check before new owner grant.


## v1.1.1 adaptive acceptance field correction (2026-12-13, candidate)
Owner approved AG-012–017 development after actual auto-collector PR #73 (baseline 46b9a1d97120603827f3a3efa6ce6a1c82597c3d, candidate 4595a72189432cb126161a2069cf50c3c64e0785). Reported 409/409 product tests both sides, 15 independent readonly evaluator sessions, 19/19 obligations and 15/15 source blobs; actual latest Code Review clean, Hosted CI failure before execution reported (account/billing cause not independently confirmed). L3/L4/L5 remain UNVERIFIED, no merge. Source: https://github.com/hun186/text-category-profiler-auto-collector/pull/73 . Field evidence is not central runtime proof.

| ID | State | Acceptance |
|---|---|---|
| AG-012 | Review | Effective impact/activation analysis; complete preservation and high-risk gates remain |
| AG-013 | Review | Necessary platform scope frozen; retired vs required unavailable; future scope expansion validated |
| AG-014 | Review | Format-neutral actual read/operation evidence; no self-report substitution |
| AG-015 | Review | Traceable unchanged obligation evidence reuse; reject stale/changed or unverified evidence |
| AG-016 | Review | Risk-based prospective repeats; critical minimum and necessary assertions preserved |
| AG-017 | Review | Qualified independent external review, no vendor lock, no Tier 3 downgrade or target gate waiver |

Candidate policy only; no downstream changes, merge or release approval. Preserve all previous field and formal results. Target PR #73 remains blocked under its effective rules until approved prospective transition and actual applicable evidence, including latest-head Hosted CI. Do not trigger repeated downstream tests merely to clear counts.


## v1.1.2 最少介入修訂（2026-12-14；候選）
Owner 核准依 Auto-Collector PR #74 現場回饋開發；PR #38 已提案 AG-018（中風險分級觀察），保留原工項與證據，不重用其 ID、不直接改寫或合併該 PR。本次不新增中風險級別；先精簡既有流程。現場 #74 `1a84c679537c50c01185931ddfc5deb940ae6b85`：CI 49187226081 success、正式 Code Review clean；使用者轉交報告顯示實操 T-09 四副本及等效監測、反覆解析同一資料、Part A 要 owner 核准技術重用與 1× 重複方案、Part B 要精確合併核准。原有必要實機/重複要求及未通過狀態不得回溯改分；下游獨立驗收報告非中央實機證據。來源：https://github.com/hun186/text-category-profiler-auto-collector/pull/74 。

| ID | State | Acceptance |
|---|---|---|
| AG-019 | Review | 直接明確同一 Stable 向前更新授權準備；已具有效交付授權及全部 Gate 通過才自主完成 |
| AG-020 | Review | 最少人工介入；已核定不變範圍不重問，真正需求/權限變更才核准 |
| AG-021 | Review | 代理人與獨立驗收者自決技術案例、方法及證據映射，維持必要重複與實機證據 |
| AG-022 | Review | 已有效證據不重測、同資料不反覆分析、無法補缺時停止受影響操作 |
| AG-023 | Review | 簡潔真實回報，完整證據留既有文件，必要限制與核准不省略 |
| AG-024 | Review | 固定必要範圍及停止條件，不無限制擴張驗收或新增技術批准表單 |

本次僅中央候選規範；不改下游，不新增執行服務或模板檔。高風險精確人工核准、六層必要驗收、CI/Review、專屬安全與舊治理前瞻合法轉換仍必要。靜態測試候選不代表行為實測；發布需獨立定向驗收及 owner 精確核准。

## 更新驗收架構精簡（2026-12-14；設計檢討，非發布候選）

Owner 同意以 Auto-Collector #75 資源失控及未解 P1 為現場改良案例，暫停大量補測、不急於發布新版。見 [現場架構檢討](AARM_FIELD_ACCEPTANCE.md#現場專案更新驗收成本失控架構檢討2026-12-14設計候選非有效下游政策)。既有 AG-018/AG-012–024 不刪改；依現行 A1/ARPM/EVCG 優先重用，先做設計及既有證據的離線盤點。

| ID | State | Acceptance |
|---|---|---|
| AG-025 | Design | 逐斷言有效語義/依賴映射，完整必要分母，原始證據及獨立次數不重複計數 |
| AG-026 | Design | 既有相容候選接續、有效基準證據重用，拒絕過期/受污染/不足證據 |
| AG-027 | Design | 任務累計資源上限、最小批次、有限重試及配額停止，重用已有資源規範而非新增服務 |
| AG-028 | Design | 觀測工具小規模正負控制、輸出置於監控區外、事件/磁碟/時間界線及可靠收尾 |
| AG-029 | Design | 最小充分驗收、無效循環停止、可比較的實際成本與覆蓋證據，缺口誠實 BLOCKED |
| AG-030 | Design | 輕量更新路徑及合法舊治理接續，最新 CI/Review/必要安全及專項核准不降級 |

此輪只核准中央架構檢討，非 template 生效、下游寫入、重新測試、發布或合併授權；不新增必讀檔案。先做 P1 既有證據離線映射，必要才提出最小候選。

P1 後續：#73–75 離線證據映射完成；本地合成監控工具預檢 PASS（詳 AARM_FIELD_ACCEPTANCE 及 PR #40 紀錄，非下游代理人實測）。AG-025/027/028/029 以既有 A1 最小候選與單項靜態回歸進入 Review；AG-026/030 保留 Design，現行接續與舊治理政策已有基本規範，暫不另增協定。無新增 template 檔/服務/資源設定，不發布，不重啟 #75。實際遵循與資源節省仍待觀測，必要基準實操缺口仍 BLOCKED。


## AG-031–034 更新體驗與平台中立（2026-12-14，候選）

Owner 明確要求朝「更新 AARM」加一次必要正式交付核准發展。依 [Issue #41](https://github.com/hun186/ai-project-md-template/issues/41) 及 Auto-Collector [PR #76](https://github.com/hun186/text-category-profiler-auto-collector/pull/76) 現場回饋：多平台交互使用是需求，非縮減範圍的手段。#76 於前瞻核准前執行 12 組補測，後續 HEAD 7b104498bb37741cc029601a65c901ec33b4868b 宣稱重用；最新 CI/Review clean 不代表歷史討論及實機證據缺口已解除。不得將探索性證據整批事後改分。實際 quota、Log 上限與跨平台實機尚未獨立確認。

| ID | State | Acceptance |
|---|---|---|
| AG-031 | Review | 使用者只決定實質政策/使用需求與必要正式交付；技術判斷及精確綁定留原 matrix/PR |
| AG-032 | Review | 舊治理相容無額外 Part A；必要前瞻授權未取得前零受影響實測派遣；既有有效授權可查證重用，不追認 |
| AG-033 | Review | 三類能力映射於原六層，保留多平台需求、必要 L5、實機證據/關鍵次數，不要求停用其他平台 |
| AG-034 | Review | 接續相容候選；舊候選非必要清理不另增合併前閘門；不重跑有效驗收 |

僅修改既有 A1、UPDATE_FRAMEWORK、靜態回歸及本紀錄；不新增必讀檔、執行服務、Gate 或下游寫入。定向獨立審查仍待完成；無實際代理人遵循或跨平台測試聲稱，不承諾發布版本。必要授權例外不取消，保留 AG-018 與歷史證據。

## AG-035 單一 AI 平台自主完備性（2026-12-14；v1.1.5 優先候選）

| ID | State | Acceptance |
|---|---|---|
| AG-035 | Review (P1) | 單平台安裝、更新、開發、知識持久化及跨會話接續不依賴其他 AI 廠牌訂閱；必要實際入口與能力依原六層及既有適用 Gate 查證，顯式與原生載入分別驗證；不以單平台通過推論跨平台能力。 |

需求來源：DME [PR #98 R2.6](https://github.com/hun186/decision-model-engine/pull/98#issuecomment-7682612524)、[R3](https://github.com/hun186/decision-model-engine/pull/98#issuecomment-7682703196)、[PR #99 v1.1.4 checkpoint](https://github.com/hun186/decision-model-engine/pull/99#issuecomment-7702603331)；使用者提出只訂閱 ChatGPT 也應能使用 AARM。原有必要多平台需求不因受阻或單平台使用原則而消失。HTTP 403 是環境受阻，非框架功能失敗或另購服務的理由。延伸 AG-013/014/017/033，保留 AG-018 及歷史分母。

定向驗收（前瞻候選，尚未執行）：(1) 只需網頁顯式入口的單平台，真正新會話依正常啟動方式證明載入、任務、知識接續及適用獨立審查；不宣稱原生自動載入；(2) 同廠牌原生入口必要時仍需實際冷啟動，不能以網頁測試代替；(3) 從未需要的其他平台不阻擋，既有必要多平台或專屬 Gate 不可事後排除；(4) 同廠牌合格獨立驗收可用，自我審查、未觀測或無工具仍不通過；(5) 日後新增能力定向補驗，不重裝；(6) 舊候選沿原有效治理前瞻核對，不追認 FAIL/BLOCKED/UNVERIFIED。必要關鍵重複、CI、獨立 Review、人工核准及安全保全不降低。先用既有授權及證據，必要才獨立定向實測；不增加服務、常駐檔或 Gate。

Owner 核准中央候選精進；此非正式政策啟用、發布、下游寫入或 DME 範圍變更授權。候選精確 HEAD CI、獨立審查及適用受影響行為驗收仍需完成；不保證任何單一訂閱方案工具或配額足夠。

### AG-035 接續：平台中立隔離及前置審查整合（2026-12-15，候選）

依 [實地回報](https://github.com/hun186/ai-project-md-template/pull/43#issuecomment-7705321380) 與 [停止重複審查紀錄](https://github.com/hun186/ai-project-md-template/pull/43#issuecomment-7705505165)：使用者轉交 ChatGPT Connector 讀回 45/45、41/41 與三方比對完成，未寫入；原有效 TEST_ONLY 的獨立工作目錄及目標重用前提仍缺明確獨立核對。定向 bot 只回覆一般 Code Review clean，未證實該前提，不重跑相同審查。前一候選 dd59eaae82ae1534897023fdc6316f7a7b88acdd CI 3/3 及 Review clean 依原 pin 保存，不作新 HEAD 驗收。Owner 核准修正中央候選：E2E-01/02 已獲准遠端操作範圍內，新增明確的 Connector 等效工作線選擇；CORE、TEST_ONLY、PRACTICAL_TEST_ENTRY 一致；原本 E2E-03 本地/禁止遠端寫入、專屬限制、源/目標核准、獨立驗收及啟用 Gate 不變。原有效治理未允許不得以候選自我授權。合併可預見的前置獨立審查、逐項重用有效結論、保留實際準備後獨立讀回及必要人工核准。未取得等效能力及合法前瞻政策處置前仍 BLOCKED。

定向追加案例（候選，未實測）：固定 repo/ref、預期 HEAD 原子寫入與逐檔讀回正例；錯 ref/無條件寫入/競爭/缺證據/無授權停止；E2E-03 不得遠端操作；既有有效獨立結論不重派、缺口只補核且不能先核准未存在產物；舊規則不相容不繞過。只改既有文件與靜態回歸；不增加執行器、不修改沙箱或下游，不合併或發布。所有必要原有證據與限制保留，適用受影響行為及精確 HEAD CI/Review 待驗證。
