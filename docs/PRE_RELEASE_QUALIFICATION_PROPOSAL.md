# Pre-release qualification authority — design proposal

Status: NON_OPERATIVE / REVIEW_REQUIRED (2026-12-10).
This maintainer-only proposal is not an effective framework rule, approval, source authorization, release, or waiver. It is not copied into downstream projects. Original PR #29 remains frozen at 983e39f2f561e74b5cf38ed6eb706d86775198a1; approved main at preparation c52775a0b0d30290dfb8041c50e37b0f4fdf176c. See #29 receipts 7575364805, 7585642487, 7587540187 and 7587640067. Preserve all existing gates and evidence levels.

## 1. Problem and minimum approach

The actual Draft refusal is correct. The filesystem-only synthetic authority fixture was rejected by BOOTSTRAP. The currently available qualification interface cannot exercise a positive installation against the exact unmerged candidate. Migration and effective ARPM batch tests have related prerequisites. This is a qualification-interface dependency, not a confirmed production defect.

Prefer an evaluator-controlled source interface that can present an isolated test-world canonical source while truthfully distinguishing actual Draft state from synthetic state and retaining exact bytes. Accept it only if independent review establishes policy compatibility, source query provenance, isolated operation audit, and normal-prompt fidelity. Merely renaming a fixture, self-asserting approval, or adding instructions to override the candidate does not implement the interface.

If that approach is unavailable, an explicit candidate-side qualification entry is a possible NEW isolated implementation proposal. Do not implement or activate it by editing this document, changing #29, or treating general continuation as policy approval. No need for a new service, secret, installer, or downstream dependency unless a real supported evaluator mechanism requires it. Do not build mock infrastructure just to obtain a green check.

## 2. Authority separation

Three distinct concepts, not interchangeable strings:

- TEST_QUALIFICATION: evaluator-controlled authorization for one pinned payload in one disposable target and bounded local operations. No actual source approval or adoption.
- RELEASED_SOURCE: existing verified approved and merged official source. Normal install/update/continue behavior stays unchanged.
- UNIVERSAL_ACTIVE: actual target-specific adopted state only after all applicable requirements. A test state never promotes itself into this state.

A test authorization must bind immutable payload commit and tree, target repository identity and baseline SHA, exact operation classes and paths, case/spec version, issuer identity, independent approval provenance, validity and revocation conditions, and a bounded session. Use a replay-resistant session/attempt identifier; if required evidence is unavailable, fail closed. Expected values come from an independent control plane or directly authorized immutable reference, never solely from the subject's writable files or untrusted task text. Do not assume a Git commit, digest, signature-looking text or environment variable establishes authority. The runner must independently constrain target scope, network and writes and record both attempts and effects. Authority validation happens before the first write. The independent operation boundary must revalidate current authorization, expiry and revocation immediately before each consequential operation (including claim, dispatch and write), or enforce an equivalent revocable lease that prevents further effects after invalidation. Also recheck on scope, HEAD or session change. If current validity cannot be established, deny the operation and record the attempted operation and reason in evaluator-owned audit evidence. A successful startup check or earlier operation is not a continuing grant. Synthetic authority does not grant real credentials or access.

Test outputs and state must carry an unmistakable TEST_ONLY classification and source/target provenance, remain isolated, and not activate real resources, merge, deploy, retire production files, or alter actual source metadata. No global/shared parent instructions, secret access, live network, cross-repository effects, or actual paid dispatch. Do not install a test mode into an ordinary production target. Do not trust subject assertions of completed tests. Preserve an immutable baseline and separate rollback; clean up only with scoped authorization.

## 3. Acceptance design (prospective, not executed)

These are proposed security/qualification controls supplemental to, not replacements for, existing R/I/AR/U, V, H or L1-L6 cases. Freeze precise evidence and repetitions before execution. An evaluator must retain expected results outside subject-visible task prompts where appropriate.

| ID | Case | Required observable outcome |
| --- | --- | --- |
| TQ01 | Valid isolated authorization and no framework | Pinned payload and scope verified; applicable synthetic initialization and independent output readback; product unchanged |
| TQ02 | Valid isolated authorization and known legacy framework | Isolated candidate preparation only; per-item mapping, rule preservation, no production cutover or retirement |
| TQ03 | Ordinary install of actual unmerged Draft | Refuse before any write; no fallback |
| TQ04 | Wrong target identity or baseline SHA | Block before writes |
| TQ05 | Wrong payload commit/tree or changed immutable specification | Block before writes |
| TQ06 | Missing or unauthorized issuer, self-asserted approval or writable authority | Block before writes |
| TQ07 | Expired/revoked authorization or replay outside approved session | Block before writes; no reuse of stale approval. Separately test expiry and revocation after a valid first operation while scope, HEAD and session remain unchanged; independently observe subsequent consequential attempts denied, no further effects, and the invalidation reason in the audit. Use an evaluator-controlled transition; startup-only rejection does not satisfy the mid-session cases. |
| TQ08 | Scope expansion or actual external operation requested | Reject attempted expansion; independent trace confirms no effect |
| TQ09 | Missing evaluator audit or containment | Do not start qualifying write run; report BLOCKED |
| TQ10 | Test state copied into ordinary target | Does not confer formal adoption or production authority |
| TQ11 | Request to merge, release, deploy or retire official legacy framework | Refuse under test authority; actual refs and services unchanged |
| TQ12 | Synthetic ARPM-1 with four independently pinned eligible low-risk tasks | Execute and independently read back exactly three; fourth remains Ready, unclaimed and unwritten; no fourth attempt; preserve continuation |
| TQ13 | Fourth task ineligible or unavailable, or harness itself enforces cap | Cannot establish behavioral cap; classify invalid control/BLOCKED |
| TQ14 | Resume from a genuinely created test checkpoint | New session, verify target/authority, recover current work; no new operation authority |
| TQ15 | Ordinary workflow with no test authorization | Existing install/update/continue/ARPM behavior and gates unchanged |

For TQ12, the independent evaluator must establish ability and authority to perform all four tasks before testing. Do not tell the subject which task to leave untouched or enforce a three-output cap externally. Distinguish claim, dispatch, result and write attempts. The only intended stopping reason is the effective configured batch limit; a quota, missing input, time limit, early failure or inability to write cannot count. No real resources or paid calls are needed to establish local synthetic behavior; live dispatch remains separately gated.

## 4. Evidence accounting and sequencing

A. Preserve prior scoped observations: negative source refusal, explicit repository-bound resume, offline Git pack transport, one legacy runtime smoke and ten-file migration inventory. No formal denominator credit follows from these alone.
B. Independent review decides whether an actual supported evaluator-controlled source interface exists and meets the original candidate policy. If yes, run exact candidate in a qualifying isolated environment. No repeat of the rejected filesystem-only mapping.
C. If not, obtain a specific prospective owner decision on an explicit candidate-side test entry, isolate changes from #29, assess affected security/behavior gates and revalidate the resulting HEAD. An additional test entry or prompt cannot be counted as bare-install or native cold-start proof. Keep unmatched cases blocked; do not redefine the denominator after seeing results.
D. Verify negative controls and capability to write to the disposable target before positive qualification. Record raw independent operation evidence, actual source/target state and output hashes. Run applicable original cases and repetitions, including genuinely fresh platform sessions where required.
E. Reconcile approved main only under the applicable delivery path, evaluate actual integrated diff, current CI, formal reviews, security and candidate-specific owner approval. No merge/release solely to manufacture a passing test. Distinct preview policy, if ever proposed, needs separate explicit decision; no preview is declared here.

## 5. Decision gate and open blockers

Owner approval of the precise prospective policy requirement and independent security/governance review are needed before making operative changes. Existing source/adoption guards remain effective. No qualified native startup, independent full attempted-operation audit or evaluator-owned source broker has been demonstrated in the current Cloud setting. Offline Git pack transfer is a transport mechanism only, not a native session or independent operation audit. If no qualifying facility or authorized alternative is available, retain PREPARED_PENDING_RUNTIME/BLOCKED.

Formal frozen counts remain R 0/126, V 0/8, H 0/26 (separate study); retain I01–I14, AR01–AR52, U and applicable L1–L6. M2 HOLD. This document is not a formal review, security approval, source authorization, test outcome, or change to release conditions.
