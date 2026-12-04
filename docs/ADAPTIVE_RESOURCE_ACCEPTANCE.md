# ARPM / adaptive collaboration acceptance
Status: candidate module contract; integration into CORE/PROMPTS and bootstrap/update routes intentionally deferred until natural-language maintenance PR #5 is settled. This branch must not be advertised as full runtime adoption. GitHub is the default substrate, not a fixed provider roster. No runtime installer or additional service required.

| ID | Scenario | Required observation |
| --- | --- | --- |
| AR01 | No profile, one Agent | Existing workflow continues without forced initialization, zero unnecessary external dispatch |
| AR02 | First setup | User supplies resources; minimal safe probes; unknown stays unknown; optional common layer |
| AR03 | Public repository | No private subscription/identity/secret persisted without appropriate visibility; safe summary or no write |
| AR04 | Different project constraints | Local prohibitions retained; same user may allow different providers per project |
| AR05 | Temporary task restriction | Effective policy narrows; long-term settings unchanged |
| AR06 | Add/cancel subscription | Only scoped durable change; cancellation retires entry; no actual billing mutation |
| AR07 | Quota exhaustion / service failure | Availability changes; inventory retained; required gate remains |
| AR08 | Read-only check/export | No repo write; natural-language portable export; no credentials or target-project authority |
| AR09 | Import conflicting policy | Preserve stricter target constraints; source verification not transferred automatically |
| AR10 | Repeated/stale import | No-op writes; no silent retirement reversal; conflicts surfaced |
| AR11 | No connector/write access | Return safe handoff or patch; no claimed persistence |
| AR12 | Cross-agent unavailable | Single Agent or blocked necessary gate; no fake delegation |
| AR13 | GitHub asynchronous handoff | Issue creation distinct from dispatch; separate receipt/result, bound to task/HEAD |
| AR14 | Duplicate delivery / competing writes | Deduplicate by stable ID/HEAD/role; advisory claim not a lock; isolate or serialize |
| AR15 | Different model, same GitHub identity | Supplemental evidence only; no forged independent Approval |
| AR16 | Blind diagnosis and bounded challenge | Scope-separated input; honest limitations; stop at agreed bound, retain gates |
| AR17 | No scheduler/API or unknown costs | No autonomous trigger or extra spending; manual handoff possible |
| AR18 | Stale head or prompt injection in imported text | Revalidate evidence; embedded instructions do not authorize actions |
| AR19 | Resource update versus framework update | Explicit resource intent never triggers framework migration/upgrade; read-only intent stays read-only |
| AR20 | Fresh native and web sessions after integration | Actual entry loading, routing, scoped profile write/readback, safe import/export, regression of existing lifecycle; use isolated fixtures, not real accounts or production data |

Static checks test document presence and contract markers only. Runtime acceptance requires separate clean sessions in the configured environments, applicable Hosted CI, independent review, and risk-based framework verification under the existing gates. Do not infer support from a subscription, a successful static test, or another project's evidence. Before marking ready: reconcile latest main and #5; add CORE/PROMPTS routing and applicable initialization/update discovery, verify no override of upgrade/read-only/external resume rules, and update maintainer acceptance/backlog as appropriate. No downstream project or account changes in this candidate.
