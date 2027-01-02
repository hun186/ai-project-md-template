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

## AG-036 短指令接續、自主交付與證據保全（第一階段候選，建議列為 v1.1.5 後獨立版本）

| ID | 狀態 | 使用需求 |
|---|---|---|
| AG-036 | 第一階段候選 | 在已綁定專案輸入「繼續開發」或同義簡短指令，依仍有效的批次授權自主探索、接續或選工項、開發、測試與修正、提交 PR、跟進 CI 與獨立審查、查核合併資格、完成已核准的正式交付與知識更新，再接續下一個適合工項。 |

本項以已發布 v1.1.4 規範盤點。進入實作時再核對當時批准的正式基準與各目標有效治理。AG-035 的 PR #43 固定在 `038be9520e196a31ae127623e88e426a614b1c69` 並維持 HOLD。AG-036 屬後續獨立規劃，保留原候選、證據、評級、分母與必要安全／交付閘門。最初盤點授權涵蓋 backlog 規劃。後續實作依各階段已核准範圍進行。 [v1.1.4](https://github.com/hun186/ai-project-md-template/releases/tag/v1.1.4) · [AG-035](https://github.com/hun186/ai-project-md-template/pull/43)

### 現場證據

- SRAF 在實機操作員暫時無法配合時，接續同一職能工作線的 #845–#847。#847 收據記錄精確 HEAD 的 6/6 Hosted workflows、8/8 checks、正式 Codex Code Review、零未解 threads、合併 tree／main 讀回及知識更新。當時實際上游 SQL／Worker、H100 與 XLSX／Word E2E 仍待已授權的現場部署驗證。專案有明定的單輪上限，也已有先保全原文件、讀回比對再濃縮的實例；移植的是交付分流與知識保全做法，各專案依自己的授權與資源界線執行。 [SRAF 交付收據](https://github.com/hun186/poc-agent/issues/813#issuecomment-7768261472) · [SRAF 記憶濃縮](https://github.com/hun186/poc-agent/pull/791)
- AARM AG-035 的獨立收尾暴露矩陣、原始會話與台帳分散的成本。收尾上限 9 次、計入 7 次，原 S01–S08 逐側分母／完整映射待釐清，O13／O14 已有發送前拒絕觀測而獨立認列各 0/3。Codex CLI 的非互動執行、隔離工作樹及 JSONL 選項已從工具說明確認，真正的新隔離會話啟動、取證完整性、服務及費用可用性仍待適用驗證。歷史證據保留原等級與適用範圍。 [AG-035 收尾索引](https://github.com/hun186/ai-project-md-template/pull/43) · [既有資源成本檢討](AARM_FIELD_ACCEPTANCE.md)

### 規範覆蓋與缺口

| 方向 | 已有能力 | 執行落差與待補能力 |
|---|---|---|
| 1. 短指令到完整循環 | [CORE](../template/.ai/CORE.md)、[RESUME](../template/.ai/RESUME.md)、[PROMPTS](../template/.ai/PROMPTS.md) 已路由自然語意；[DELIVERY](../template/.ai/DELIVERY.md) 已定義從選工項到交付後續作的完整循環。 | 在正式入口把「繼續開發」接到既有循環。已綁定並授權的批次自動接續，查詢、引用、否定、框架維護和不同專案各依原路由。可選的長版提詞只供特殊交接。 |
| 2. 感知既有工作 | RESUME、DELIVERY 與 [COLLABORATION](../template/.ai/COLLABORATION.md) 已要求重查 refs、PR、工作認領與證據；選用的 [通用接續規範](UNIVERSAL_RESUME_PROMPT.md) 已涵蓋 Draft、Issue、Review、threads、CI 及下一工項。 | 將其中真正缺漏的步驟收斂回正式入口。依 repo、工項與 base/head 對帳草稿、重疊分支、已合併成果、他人交付、最新 CI／Review。優先接續相容工作；碰到並行變更或未解阻擋時保留原分支，僅在確定安全時續作不重疊工項。 |
| 3. 批次授權與停止 | DELIVERY 已分操作判授權，PROMPTS 有條件式 Auto-Merge；[資源管理](../template/.ai/RESOURCE_MANAGEMENT.md) 與 A1 已定義限制、能力失效和累計資源。 | 重用 checkpoint／handoff 保存可核對的 owner 授權參照、repo、工項範圍、可執行動作、上限與用量、效期／撤銷以及停止原因。跨會話重核來源與當前條件、對帳後續用量，暫停／換工具／換會話不重置。紀錄只索引權威授權；同一有效範圍無須重問，合併、發布與部署各按原適用條件。 |
| 4. 依能力選路徑 | 原生入口、[Web 顯式入口](../template/.ai/platforms/chatgpt-web.md)、[通用入口](../template/.ai/platforms/generic.md) 與 ARPM/ACO 已依工具、權限、可用性、成本和風險作選擇。 | 將選路徑落到每一步：原生工作區／終端機適合編輯及本地驗證；Connector 核對 GitHub 的 refs、PR 與證據；需要真實顯示或無適用介面時用獲准的瀏覽器；非互動 CLI、隔離工作樹和事件輸出只在實際支援且具授權時使用。顯式 Web、原生載入、本地隔離、Connector 和必要實機各保留各自範圍。 |
| 5. 證據可續接 | COLLABORATION、[A1/C](../template/.ai/UPGRADE_VERIFICATION.md)、[矩陣範本](../template/.ai/templates/upgrade-test-matrix.template.md)、[evidence](../template/.ai/evidence.md) 與 [FRAMEWORK_LOG](../template/.ai/FRAMEWORK_LOG.md) 已分流知識、證據和事件。 | 在既有授權的 checkpoint 將矩陣版本、斷言與各側分母、精確 SHA、方法、實際結果、證據等級、獨立裁定及同批用量連回同一索引。既有私有保存位置承接必要原始證據，附可讀回的位置或不可變識別；公開紀錄只存許可摘要。失敗、缺件、摘要及 UNKNOWN 保持原義；不新增儲存服務、活動 Log 依賴或第二套矩陣。 |
| 6. 隔離受測與自動取證 | A1/C 已要求合格獨立驗收、必要實機與最小充分重複；[ADAPTIVE_COLLABORATION](../template/.ai/ADAPTIVE_COLLABORATION.md) 已提供限域、新鮮度、併發與停止原則。 | 研究原生 Codex 啟動全新受測會話、限域工作區、工具事件保存及達停止條件時可靠收尾。實作者、受測者與適格裁定者分離；受測輸入只給正常任務與必要綁定，原始觀測可查，評分與答案留驗收方。保留必要平台、獨立性、Tier 3、安全及費用條件。 |
| 7. 衡量交付效益 | CORE 的 EVCG、FRAMEWORK_LOG 自檢與 AG-005／006／029 已涵蓋品質、成本與證據可信度。 | 用可比工作量及同等必要品質，觀察真正完成的交付、人工介入（必要決策與可避免重問分列）、經過時間、可查額度／成本、重工和實質缺陷。缺量測標 UNKNOWN；工項、PR 與測試數僅作診斷，數量上限用於停止。 |
| 8. 離線、實機阻擋與交接 | CORE、RESUME、COLLABORATION 已規定能力備援、有效 checkpoint、緊急保全及重讀。 | 分清只缺特定服務／實機和整體無法安全續作；使用最後可查證的本地基準完成已授權、不依賴阻擋的工作，分別標記本地測試、CI、live 及部署結果。遇長等待、斷線或上下文將耗盡，按既有欄位保存已查證 HEAD、未提交修改、用量、待驗項及最小下一步；恢復連線先對帳再交付。 |

### 分階段實作計畫

| 階段 | 修改位置與最小交付 | 可驗證成果 |
|---|---|---|
| 1. 接續與交付 | 從當時核准的 Stable 起獨立工作線。先整合 CORE／RESUME／DELIVERY／PROMPTS 的重疊說明；用 COLLABORATION 的既有 checkpoint 保存授權參照與用量。延用 AG-003、AG-019～024、AG-031～034 的成果。 | 後續以已獲准的現有工作線定向觀察：一句指令找到相容既有 PR，辨識 Draft、他人已交付及過期 CI／Review，完成當前可執行工作；只在有明確授權且全部 Gate 通過時交付，之後在同一批次選下一項或按限制交接。 |
| 2. 能力與證據續接 | 在既有平台入口、資源管理、驗收矩陣與證據索引補最小欄位或路由，先用已有資料能支持的行為。沿用 AG-012～017、AG-025～029 與既有保全／隱私政策。 | 後續比較原生與替代路徑；演練離線到恢復連線或跨會話接手，核對矩陣／證據可在已核准位置讀回、用量未重置、失敗與實機阻擋未遺失。僅補新增或受影響的必要斷言。 |
| 3. 派遣與取證可行性 | 在另有適用授權時，於現有驗收方法內選一個必要案例，檢查可否真正啟動、隔離、觀測及可靠停止；可用才評估整合到既有流程。 | 驗證官方支援的執行入口、全新上下文、原生入口或 Web 的實際讀取、隔離身份及工具事件完整性。第一條 Git 之前的行為從無工作樹起點觀測；若工具先建好工作樹，該路徑只用於其實際涵蓋範圍。缺必要能力／權限或產生額外成本，按原規範停止該項。 |
| 4. 效益回讀與收斂 | 以既有 AARM 現場驗收／EVCG 分析可比的工作與實際收據，合併重複說明並只保留有證據的改善。 | 實際交付、品質與必要閘門一致，且可查重複作業、人工作業、時間或用量有何變化。依既有精確 HEAD 驗收、必要獨立 Review 與發布治理評估獨立後續版本。 |

版本號待後續決定。各階段進度及剩餘缺口記錄如下；候選工作線的結果尚未成為正式有效治理。

### 第一階段實作與能力查核

- 在原 [AG-036 PR #44](https://github.com/hun186/ai-project-md-template/pull/44) 對應工作線銜接 CORE／PROMPTS → RESUME → DELIVERY。接續已綁定專案時先對帳 refs、Issue、Draft／PR、CI／Review、其他工作與原批次；沿用 COLLABORATION 的 checkpoint，保留可回查的 owner 授權、已使用資源與停止條件。完成或安全分流後續選仍適合的項目。原交付閘門段落與必要實機驗收維持原規則。
- 以此輪真實 GitHub／Git 工作核對已存在的 Draft 與正式 base，讀回候選內容後續作。Cloud 原 checkout 只保留 Stable；遠端 Git HTTPS 受代理阻擋，以獨立本地副本完成修改和測試，GitHub Connector 更新同一工作線。已觀測本輪的既有工作接續與持久化，中途使用者技術介入 0 次；無可比資料可估節省時間、費用或後續整體成功率。
- 安裝的 Codex CLI `0.172.0-alpha.2` 在無憑證隔離樣本中，兩次本地 prompt render 均保留完全相同的「繼續開發」，載入各自 AGENTS.md，CORE 全文未自動注入。App Server 實際建立兩個不同的 ephemeral thread，各綁定預期目錄且初始 turns 為 0；這項查核未送出模型 turn。實際 CLI 拒絕同時使用 `--worktree`／`--ephemeral`。分開執行時，確認 Codex 建立受管理工作樹，以及另行建立的 Git worktree 可作 ephemeral CLI 的工作目錄。兩路在封閉 loopback 模型端點均產生可保存的 `thread.started`、`turn.started` 與連線錯誤 JSONL，無完成的模型回合。這些是原生入口、執行器與部分取證的觀測；成功的隔離受測派遣、模型依規範完成短指令交付與完整取證仍待驗。
- 本機 `python -m unittest discover -s tests -v` 執行 101 項，100 項通過，Windows 專屬測試略過 1 項；新增的檢查為靜態路由與治理回歸。原始診斷留在本地，原生診斷摘要 SHA-256 `43571c17603a207b78900fde64d59c29417f4b41dad10ea49fa758ef207207eb`。未能核對受管理 CLI 模型額度，未發送付費模型請求，無額外付費。後續在已核對的無增額費用隔離環境中，才以正常入口補實機觀測與獨立裁定。AG-035 仍按原工作線及原驗收證據處理。

### 隔離派遣與取證進展

- 優先重用 `tools/runtime_native_mcp.py`，以可選的 `--evidence-dir` 串行查核兩次原生 App Server 派遣。各次新建程序、暫存 home 與合成目錄。實際觀測兩個不同 ID 的空 ephemeral thread，目錄均符合預期。每次固定、由驗收方下達的 MCP 讀取成功及合成寫入請求拒絕，均與 broker 觀測相符。這些操作在本地 synthetic fixture，未對任何真實 repo 執行 mutation。
- 自動保存兩份 RPC 與兩份 broker JSONL，獨立於產生程式重新讀回 **4/4** SHA-256，對照請求鏈、會話 ID、目錄與 broker 事件，並驗證既有證據目錄拒絕重用。啟動失敗時保存部分證據並停止的分支有回歸測試。此次成對診斷 **0.857 秒**，使用者中途介入 **0 次**；僅量測本地診斷，無適合的模型交付成本或時效對照。原報告 SHA-256 `c7668a5ff1f6044cd83ad1ba089128ed2d09a17cc1ec467a840d6260adf322f5`；原始檔留於私有工作區。 [執行入口](RUNTIME_ACCEPTANCE.md#ag-036-native-dispatch-and-evidence-feasibility)
- 在既有矩陣與 evidence 索引補足可選的逐案／逐側關聯，連回原始取證、資源台帳與獨立裁定。缺件、提前停止及未認列分開。成對診斷無模型 turn、無額外費用、無受測驗收次數；沒有使用 AG-035 的工作線、附件或剩餘額度。
- 受管理 App Server 遇唯讀狀態儲存阻擋；改用隔離狀態目錄後仍遇唯讀檔案系統錯誤，未能核對內含模型用量。本輪保留模型驅動派遣、完整模型操作取證、適用平台行為及精確 HEAD 獨立審查為待驗。可用時依既有核准界線做定向實機驗收；先用相同口徑觀測人工介入、可交付成果與品質，再判斷後續效益。

## v1.2.0 實戰回饋精進（AG-037–AG-042，2026-12-25）

來源：使用者轉交之 Project-DME（Python API + Playwright Browser E2E，雲端短生命週期容器）`v1.0.0 → v1.1.6` 唯讀運作自檢回饋（2026-12-18T11:38Z 至 2026-12-25T11:38Z，5 個合併 PR + 1 個關閉 Draft PR；延伸對照自 2026-12-13 共 18 個合併 PR）。使用者明確授權實作、驗證並發布正式版。未實測之 Token、工時與財務成本維持 `UNKNOWN`，不推算節省比例。

先前基準：v1.1.6 (`43c804e65a2fbb14c54c90cd3414081c62d6a137`，`template` tree `1a4b7987624d3571220b997fbee9c722e6c742e4`) 已發布並關閉 Issue #48；`hun186/sandbox-repo` 與歷史開放 PR 維持未動。

| ID | 狀態 | 驗收與變更範圍 |
|---|---|---|
| AG-037 | Done (P0) | 下游模板解耦與減重：將中央專用 `template/.ai/TEST_ONLY.md` 移至 `docs/TEST_ONLY.md`（中央規則完整保全並更新 `docs/PRACTICAL_TEST_ENTRY.md`）；清除 `template/` 內全部 `TEST_ONLY`、`sandbox-repo`、`1490955477`、`E2E-0x`、`T_*`、`PRACTICAL_TEST_ENTRY`、`PRACTICAL_RELEASE_ACCEPTANCE` 殘留；精簡 `template/AGENTS.md`（5,845 B → 1,984 B，-66.1%）與 `template/.ai/CORE.md`（24,898 B → 11,215 B，-55.0%），根目錄 4 入口合計 8,107 B → 4,246 B（-47.6%），`.ai/` 合計 199,512 B（37 檔）→ 173,968 B（36 檔，-12.8%），`template/` 總體積 207,619 B（41 檔）→ 178,214 B（40 檔，-14.2%）。驗證：`tests/test_layout.py::LayoutTests.test_ag037_downstream_decoupling_and_size_budget`、PR #49 / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |
| AG-038 | Done (P0) | 派生狀態不落盤與抗衝突：`COLLABORATION.md`、`status.md`、`handoff.md`、`RESUME.md` 改為將可由 Git/PR API 即時推導的暫態欄位（PR 編號、HEAD/CI/Review 即時狀態、已合併候選）留給即時查詢，減少平行 PR 在單一現況檔的衝突與一版滯後。驗證：`tests/test_layout.py::LayoutTests.test_ag038_derived_state_and_low_conflict_status_handoff`、隔離 smoke `feat/bl-001-subtract` (`6ccbc0a`)、PR #49 / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |
| AG-039 | Done (P1) | 次要現況檔與證據防漏：`DELIVERY.md` 新增 4 項極簡受影響知識檔檢核清單；`backlog.md` 與 `DELIVERY.md` 要求標記 `Done` 須附程式碼檔案／符號或測試識別，以及已驗證 SHA／PR。驗證：`tests/test_layout.py::LayoutTests.test_ag039_pr_knowledge_checklist_and_done_proof`、隔離 smoke `feat/bl-001-subtract` (`6ccbc0a`)、PR #49 / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |
| AG-040 | Done (P1) | Tier 2 審查標準收據：`DELIVERY.md` 定義 6 欄精簡收據（`Fallback Label`、`Reviewed HEAD`、`External Review Unavailability Evidence`、`Rounds & Scope`、`Findings & Disposition`、`Trust Boundary & Optional Hardening`），避免將 Tier 2 獨立乾淨上下文對抗式審查混淆為外部審查。驗證：`tests/test_layout.py::LayoutTests.test_ag040_tier2_standard_review_receipt`、PR #49 收據 `#8065677995` / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |
| AG-041 | Done (P1) | 雲端無狀態容器觀測：`FRAMEWORK_LOG.md` 新增選用 PR HTML 註解摘要區塊（`<!-- AARM-OBS:v1 ... -->`，僅非敏感欄位）及本地 `.ai/logs/framework/` 為 `LOG_UNAVAILABLE` 時之唯讀掃描退路。驗證：`tests/test_layout.py::LayoutTests.test_ag041_cloud_stateless_pr_observability`、PR #49 / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |
| AG-042 | Done (P2) | 小版升級驗證分級與常駐授權重核：`UPGRADE_VERIFICATION.md` / `UPDATE_FRAMEWORK.md` 釐清低風險文案／選用區塊之 L5 豁免邊界（入口、`CORE.md`、安全／權限／交付閘門／記憶／退場仍保留完整 L1–L6）；`DELIVERY.md` / `RESUME.md` 釐清專案級常駐低風險 Auto-Merge ADR 於每輪新會話之有效重核方式（含非敏感核准 PR／commit 來源與單輪上限／停止條件）。驗證：`tests/test_layout.py::LayoutTests.test_ag042_minor_update_l5_tiering_and_standing_adr`、PR #49 / `b1eec8531b00a504f2d7d37db7130f6f146f49b6`。 |

升級風險提示：下游自 `v1.1.6 → v1.2.0` 屬**高風險選擇性更新**（修改 `AGENTS.md` / `CORE.md` 啟動語意並退場下游 `.ai/TEST_ONLY.md`），仍須遵守完整審查／清理閘門與人工核准，不可誤用 `AG-042` 之低風險豁免。

### v1.1.6 & v1.2.0 正式發布結案（2026-12-25）

- **v1.1.6（`AG-035` & `AG-036`）**：[PR #45](https://github.com/hun186/ai-project-md-template/pull/45) 合併於 `43c804e65a2fbb14c54c90cd3414081c62d6a137`（`template` tree `1a4b7987624d3571220b997fbee9c722e6c742e4`），合併後 Hosted CI [#51563393912](https://github.com/hun186/ai-project-md-template/actions/runs/51563393912) 3/3 `success`，Codex Code Review [`#7918507027`](https://github.com/hun186/ai-project-md-template/pull/45#issuecomment-7918507027)（`33d21a1d57`）無重大問題，正式 Release [`v1.1.6`](https://github.com/hun186/ai-project-md-template/releases/tag/v1.1.6)，Issue #48 已結案。
- **v1.2.0（`AG-037`–`AG-042`）**：[PR #49](https://github.com/hun186/ai-project-md-template/pull/49) 合併於 `b1eec8531b00a504f2d7d37db7130f6f146f49b6`（`template` tree `2cb62627f8acc433fb2bfbb8b3fa1b2af8de11f7`），合併前 Hosted CI [#51782820100](https://github.com/hun186/ai-project-md-template/actions/runs/51782820100) 與合併後 Hosted CI [#51783090969](https://github.com/hun186/ai-project-md-template/actions/runs/51783090969) 皆 3/3 `success`；Tier 2 審查收據 [`#8065677995`](https://github.com/hun186/ai-project-md-template/pull/49#issuecomment-8065677995)（兩輪獨立乾淨上下文對抗式審查：Round 1 抓出 3 P2／6 P3 並於 `9a2c253` 全數修復，Round 2 `PASS`）；配額恢復後補做之 Codex Code Review [`#8083355389`](https://github.com/hun186/ai-project-md-template/pull/49#issuecomment-8083355389)（`b1eec8531b00a504f2d7d37db7130f6f146f49b6`）回報 `has_any_findings: false`（`security_review` 觸發留言 [`#8084863427`](https://github.com/hun186/ai-project-md-template/pull/49#issuecomment-8084863427) 逾 4 分鐘未獲回應，`security_review: null`，誠實標為未觸發／未執行）。隔離本地 smoke `feat/bl-001-subtract` (`6ccbc0a`) 通過（2/2 unittest）。正式 Release [`v1.2.0`](https://github.com/hun186/ai-project-md-template/releases/tag/v1.2.0)。
- **後續觀測（`AG-007`）**：等待下游專案（如 Project-DME）升級至 `v1.2.0` 後的多 PR 實戰回饋，再決定下一階段 `v1.2.x`／`v1.3.0` 範圍；中央 `template/` 本輪維持不變。


## v1.2.1 選用觀測與隱私同意（AG-043，2027-01-01）

來源：使用者轉交 Antigravity 對 Stable v1.2.0 (commit `b1eec8531b00a504f2d7d37db7130f6f146f49b6`, template tree `2cb62627f8acc433fb2bfbb8b3fa1b2af8de11f7`) 的非敏感診斷：短生命週期雲端開發未啟用本地 Log／PR 摘要，直到分析才發現缺乏觀測；原始建議不授權修正，後續 owner 明確討論並核准中央開發、補強與發布 `v1.2.1`。中央正式基準 `e406ad4a4482acf15b7e1cb7d5caf312bc48b0e6`。不記錄目標私人資料，不改下游專案。

| ID | 狀態 | 驗收與變更範圍 |
|---|---|---|
| AG-043 | Done (P1) | 淺白告知（`OBSERVABILITY_NOTICE.md`）、明確自願 opt-in、PR 摘要及本地 Log 各自授權／即時撤銷、沿用既有 ADR 及跨會話有效重核（建立／擴大同意 ADR 排除於 `AG-042` Auto-Merge 之外，核准參照限非敏感 PR／commit 識別）、正常 PR 內文附帶固定最小摘要（嚴格 ASCII 語法、忽略 Markdown code span／fenced code block、fail-closed 無效／重複標記與互斥統計桶）、缺資料與公開可見性告知；零寫入／原安全和交付 Gate 保留、無自動中央回傳、無新增服務。驗證：`tests/test_layout.py::LayoutTests.test_ag043_*`（4 組回歸）、PR #51、`OBS-01`–`07` 隔離本地驗證（8/8 PASS）與 Round 2 增量複驗。 |

### v1.2.1 發布結案與驗證邊界（2027-01-01）

- **P2 / P3 補強**：於 PR #51 依獨立對抗式審查 Round 1（`6cfeaf3`、`PASS_WITH_NOTES`：0 P0/P1、2 P2、5 P3）補強 `P2-1`（同意 ADR 排除 `AG-042` Auto-Merge 與非敏感核准參照對齊 `decisions.md`）、`P2-2`（嚴格 ASCII 語法、忽略 code span／fenced code block、fail-closed／舊版區隔、互斥統計桶）及 `P3-1`–`P3-5`（告知欄位、`私有轉公開`、`RESUME.md` 指標、`docs/FRAMEWORK_USAGE.md`／`docs/ARCHITECTURE.md` 獨立 `v1.2.1`／`ADR-0006`、`review_tier` 與 `AG-040` 收據交叉核對）。
- **審查與測試紀錄**：`6cfeaf3` 已有 Hosted CI [#52512412257](https://github.com/hun186/ai-project-md-template/actions/runs/52512412257)（3/3 `SUCCESS`）與 Codex Code Review [`#8188067814`](https://github.com/hun186/ai-project-md-template/pull/51#issuecomment-8188067814)（`has_any_findings: false`）；最終修正 HEAD 依 owner 確認「Codex review 現在沒額度」採 **Tier 2 獨立乾淨上下文對抗式審查（Round 2）** 與精確 HEAD Hosted CI（`security_review: null`，誠實標為未執行）。完整驗證收據見 [PR #51](https://github.com/hun186/ai-project-md-template/pull/51)。
- **信任邊界**：`OBS-01`–`07` 與增量 `OBS-05`/`OBS-06` 係於本地隔離拋棄式 `no-push` fixture＋同模型獨立乾淨上下文 subagent 驗證，並非外部跨廠商執行器或 `hun186/sandbox-repo` 遠端實測（`sandbox-repo` 維持未動）。
- **升級風險提示**：維持 `AARM-LOG-1` 與 `AARM-OBS:v1` 相容而不改寫歷史；下游自 `v1.2.0 → v1.2.1` 涉及 `CORE.md`、同意授權與外部副作用邊界，**不適用 `AG-042` 低風險 L5 豁免**，須依標準審查與人工核准執行。

## [#54 B] 核心精實化（P0，候選）

- 啟動與零寫入由根入口規範，各平台橋接同一入口。日常保留專案資訊、意圖分流、安全與交付。維護語意和版本路由集中於 UPDATE_FRAMEWORK，初始化、遷移及實機驗收仍由原專責文件規範。
- 選用資源／協作仍按任務載入。本地紀錄保留、封存與清理按授權及維護時機載入。保留模板檔供離線與 Connector 使用，免初始化未用能力。縮小必讀集合的檔案體積，保留原生平台與觀測偏好重核待驗；Token、耗時、呼叫和費用尚無可比實測。
- 與 [#53](https://github.com/hun186/ai-project-md-template/pull/53) 和 [#55](https://github.com/hun186/ai-project-md-template/pull/55) 分開驗收；屬有效入口與載入變更，依高風險驗收，尚未生效。
