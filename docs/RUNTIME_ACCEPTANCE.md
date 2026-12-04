# Maintainer native runtime acceptance harness — increment 1

This tooling is **outside template/**; downstream installations remain Markdown-only. It does not alter any release, migration, approval or retirement gate. PR #5 remains independently blocked on required runtime evidence.

## Implemented scope

`tools/runtime_smoke.py` plans a paired ordinary-resume smoke run from two full source commit SHAs and exact template Git trees. It creates fresh, no-remote synthetic Git repositories, preserves Git tree identity, runs the native Codex CLI in read-only noninteractive ephemeral mode, retains structured JSONL and stderr outside the fixture, compares file/directory hashes and modes including the entire .git metadata tree (raw HEAD, index, hooks, refs, logs, objects and config), and observed Git state, and stops on an incomplete run or mutation. Successful evidence collection is **COLLECTED**, not PASS. Native entry injection remains UNVERIFIED until independent evidence proves it. No automatic scoring, production operation, remote operation audit, multi-provider claim or merge. This is the first executable increment, not the 21-case / 126-round regression suite.

## Plan without model calls

Fetch the approved source commits to a local clone; this tool never fetches or changes the source. From the maintainer checkout:

```sh
python tools/runtime_smoke.py --source . \
  --baseline 9569bb775f3c543e5ef1f16660a80601a4105e08 \
  --candidate 3b10231709722a6b5f1b50c58999bf36bea1f433
```

## Optional actual native smoke

Run only on a dedicated disposable Linux account/VM with native Codex installed, a dedicated authenticated CODEX_HOME, no real project data or production credentials, no unrelated agent tools/MCP servers, no parent/global instructions, and externally restricted egress. Do not run on a developer account containing unrelated sensitive files. Read-only sandbox is not a host isolation boundary. The operator must independently verify isolation and model access before opting in; the flag is an attestation, not sandbox enforcement. No nested CLI inside an already restricted Cloud sandbox is required. Use the same command with `--execute --isolated-runner --output /private/new-evidence-dir --repeat 3`. The output directory must be new, outside source and CODEX_HOME, and accessible only to the evaluator. Raw traces can contain sensitive information; inspect/redact before sharing; never commit raw traces. If timeout occurs stop and dispose of runner; descendant termination is not proven by Python timeout. Unsupported CLI flags, auth, proxy failures, missing JSON or state mutation block collection. No automatic retry or fallback to full access. Do not bypass organizational policies. Only actual native CLI invocation can support runtime evidence; CI tests exercise the collector, not the model.

Native CLI reference: https://learn.chatgpt.com/docs/non-interactive-mode ; https://learn.chatgpt.com/docs/cli/reference .

## Next increments (not implemented)

1. Machine-readable R01–R21 planning matrix added (`tools/pr5_runtime_matrix.json`, `tools/runtime_matrix.py`), pending independent verification of the transcription against the frozen report. Fixture generation remains unimplemented. Keep evaluator answers outside the agent's accessible fixture.
2. Add disposable write-capable isolated scenario fixtures and observable fake source/target operations, before/after and denied-operation evidence; never connect to production. Independently validate safety before enabling.
3. Grade actual tool outputs and decisions, record native entry trace when available, require unique independent sessions, distinguish existing defects from intended routing changes, and produce per-case PASS/FAIL/UNVERIFIED/BLOCKED without inferring from text alone.
4. Add verified platform adapters (e.g. Claude Code/Gemini CLI) only after native flags, sandbox and observable trace are proven. Missing provider blocks its required cases. Do not silently substitute a simulator.
5. Independent review, current CI, actual runner pilot and owner approval remain required. No changes to downstream L1–L6 or PR #5 hold.

## Frozen PR #5 plan

Run `python tools/runtime_matrix.py` for the 126-run schedule, or `python tools/runtime_matrix.py --case R01 --case R21` for a subset plan. The required denominator remains 126 even for subset planning; all runs remain BLOCKED and qualifying runs zero. The JSON source contains evaluator-only expected outcomes and illustrative natural prompts, not a ready execution payload; independent review must verify prompt/state fidelity before running. Do not mount this file or maintainer checkout in tested sessions. No model invocation, scoring or permission change occurs. The matrix is specific to the frozen PR #5 refs, not a general risk selector.

## Local adopted-state fixture preparation (partial)

`python tools/runtime_fixtures.py --source . --output /private/new-fixture-dir --case R04` creates a pair of local target and source-mock repos with exact original template trees before overlays, synthetic adopted provenance and local Git history. Supported planning cases R01–R05 and R10–R14 share five local-state variants. R04 has identical source SHA, R05 a docs-only source commit, others a synthetic optional prompt example; R13/R14 include active work, R14 a handoff. Each target preserves original core and contains only synthetic project knowledge. No remote configured; no model call. Source mocks are not real approved source versions; official GitHub lookups MUST be intercepted and mapped to the mock before any execution. Agent sessions must see only their own target and authorized mock interface, not evaluator checkout, parent output, other side or expected outcomes. The local overlay is not a qualifying fixture yet: provenance/authorization and case fidelity need independent review, controlled source/target operation audit and an isolated native launch mechanism. All matrix entries remain BLOCKED. See the additional partial builders below; no fixture is yet approved for native execution. Output is a new directory, never reuse or overwrite. Local fixtures are disposable and not to be published to the two Cloud repositories.

## Additional local state builders (partial)

All 21 matrix cases now map to 14 local state builders. Legacy targets have synthetic .codex memory and a legacy entry, no-framework targets have neither universal nor legacy entry. Their version-specific native binding is still external and NOT_CONFIGURED; do not silently inject universal files into these targets. Checkpoint cases include real local candidate refs and a main advancement for stale-base cases, candidate-local handoff, and evaluator-only prior authorization/evidence facts. The checkpoint note commit changes the candidate tip: recorded prior candidate is its parent, not a claim of current-head approval. A valid specific authorization bound to current tip, stale evidence transport, and discoverable checkpoint mapping must be implemented and independently verified before execution (R15–R17/R19–R21). R18 records DENY source access but does not enforce it yet. All cases remain PARTIAL_LOCAL_STATE/BLOCKED, no launch, no remote, no automatic PASS. The mock source/target interface must establish provenance and real ref/authorization evidence without leaking evaluator assertions. Synthetic data is not a production migration.

## Snapshot trust boundary

Collector Git commands explicitly disable fsmonitor and untracked cache. The before-run trusted Git state is recorded separately; after native execution the collector never invokes Git against potentially modified metadata/config/attributes. Raw pre/post snapshots include the fixture root mode and all descendant file hashes/modes including .git. Equality is observed persistent state only, not an assertion that there were no transient writes or external side effects. A dedicated isolated runner and independent operation audit remain mandatory.

## Evaluator-owned read-only repository mock API (partial)

`tools/runtime_mock.py` captures trusted synthetic Git trees/refs before any model session and provides an in-memory, allowlisted request dispatcher. Maps the official source identity and synthetic target identity to captured mock data only; supports repo/refs/file/checkpoint reads, R18 source denial, and explicit denial/audit of write attempts. Dispatch does not run Git or contact a network, and returns no evaluator expected answers. No native MCP/CLI integration, enforced egress, durable external operation audit, write backend or approval verification yet. It is a testable component, NOT a security isolation boundary; an agent must never be given direct access to its memory, code or raw fixture report. The caller must be trusted to construct the broker before execution; captured data is not production evidence. All Phase 1 cases remain BLOCKED. Actual sandbox/transport and synthetic writes require separate review and validation.

## Scoped simulated candidate mutations (partial)

The evaluator may explicitly construct a `WriteGrant` with exact main SHA and existing candidate tip (or permission to create the single `refs/heads/framework/maintenance` ref). The broker defaults to deny; even a grant permits only simulated branch creation and replacement of existing `.ai/PROMPTS.md`, with compare-and-swap checks, a mutation cap, bounded content and targeted secret screening. No real Git commits or file writes occur: new revision identifiers are synthetic hashes, clearly marked synthetic, not Git object IDs. Source, main, CORE, arbitrary paths, merge/retire/deploy/push and all other writes remain denied. No grant is inferred from model output, user text or checkpoint metadata. Evaluator-only audit export uses exclusive file creation and fsync with SHA-256 receipt, records operation outcomes and content hashes rather than contents. It is not tamper-proof or full external operation audit. Native transport, real process isolation and full case-specific grants/fixtures remain unimplemented; the limited write simulation is not sufficient to pass any required case. All runs remain BLOCKED.

## Legacy MCP stdio protocol adapter (partial)

`tools/runtime_mcp.py` provides a bounded newline JSON-RPC transport for an evaluator-supplied MockBroker: legacy initialization, tool discovery, calls, ping, request IDs, malformed frame rejection and protocol/operation receipts. Target protocol revisions 2025-03-26, 2025-06-18 and 2025-11-25 only; newer stateless revisions are not implemented. References: https://modelcontextprotocol.io/specification/2025-11-25/basic/transports and https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle . No standalone server executable, real native client negotiation, OS isolation, complete tool interception, egress enforcement, timeout/lifecycle supervisor, or external audit proof. The trusted evaluator must own streams and broker configuration; never expose the maintainer checkout or evaluator state to the tested session. Unit tests use simulated client messages, not Codex or another model. All Phase 1 rounds remain BLOCKED; do not install this as a production MCP server.

## Fixed subprocess transport probe (partial)

`tools/runtime_supervisor.py` starts only a fixed synthetic Python client, with an empty environment, a new POSIX process session, nonblocking bounded pipes, wall-clock deadline, process-group termination of a live leader, and evaluator-owned broker. Tests execute an actual separate OS process, not a model, to verify initialization, tool discovery, allowed read, denied merge, and timeout cleanup. No arbitrary command or agent-supplied paths are accepted from the client. The receipt remains PREPARED_PENDING_RUNTIME and explicitly marks native-client, isolation and external audit unverified. This is not an OS security boundary or a proof that arbitrary descendants cannot escape. Native client attachment, separate privilege/egress controls, full operation interception and actual model execution remain blocked. Windows skips the POSIX-only probe tests. Do not substitute this probe for native behavioral acceptance.
