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

## Native runner checkpoint: stop adding simulation without a real runner

Run `python tools/runtime_preflight.py --probe` once on a trusted dedicated POSIX runner with native Codex CLI installed. This invokes only version/help in a fresh home with no inherited API keys; no model request or account auth inspection. Exit 0 means CLI capabilities observed, NOT runtime readiness. Exit 2 means absent or unsupported CLI/probe. Do not run a nested CLI inside a restricted Cloud environment or bypass network restrictions. Current chat execution container has Linux but no installed Codex CLI (observed during development); it cannot execute a native pilot here. Before Phase 1, independently establish dedicated disposable account/VM, model connectivity, restricted network egress, externally owned evaluator evidence and mock service, and one genuine native session/trace. Use existing ordinary-resume smoke collector only after those prerequisites, then verify actual MCP client negotiation and fixture mapping. A single authenticated isolated runner is the enabling dependency; do not ask the owner to manually run 126 independent Cloud tasks. Preflight does not itself establish isolation, run a model, provide MCP attachment, or waive PR #5 hold. See OpenAI's eval guidance https://developers.openai.com/blog/eval-skills .

## Hosted unauthenticated native capability probe

PR #7 adds a separate, same-repository PR-branch-only GitHub Hosted Ubuntu job `.github/workflows/native-cli-probe.yml`. It downloads the official pinned rust-v0.174.0 Linux x86_64 asset, checks the SHA-256 digest from the release API, copies only the regular CLI binary from the archive, and executes version/help in a fresh credential-free home. No model key, login, session, actual prompt render, or production operation is used. The job additionally checks the experimental `debug prompt-input --help` capability (see https://learn.chatgpt.com/docs/cli/reference). If available, a future isolated offline rendering probe may help recover evidence about native instruction discovery; it does not prove actual model reads/use or native behavioral acceptance. A successful job does not close any required runtime case. Current chat container has no CLI or configured model auth; npm registry DNS failed (EAI_AGAIN), so local installation was blocked. Hosted capability checks are not a substitute for a dedicated authenticated isolated runner. No secret configuration or new paid model service authorized. This temporary job is scoped to this PR branch, pending review; do not make it a permanent required check without considering cost and branch scope.

## Offline native entry rendering (PR #5 evidence, not model execution)

The hosted probe now runs `tools.runtime_entry_render.py` on pinned Codex v0.174.0 in an externally created network namespace, dropping elevated privileges before the diagnostic. It extracts exact frozen baseline/candidate template trees into independent local no-remote Git fixtures, uses the same ordinary-resume prompt, and repeats each with a separate negative control removing AGENTS.md. Checks the complete AGENTS.md text within native user instruction message blocks, exact user prompt, raw persistent fixture equality, entry/render digests; reports whether complete CORE is also present, not merely referenced. No raw render or stderr is published. Expected positive/negative results are not injected into the rendered context. Any failure blocks this probe. No model access, actual model reads/use, native behavior, full sandbox or complete audit proof; no required Phase 1 run is counted. The negative controls are intentionally modified disposable fixtures, not the exact A/B trees. GitHub must have both fixed commits; no ref substitution. Source code checked at official tag rust-v0.174.0 (cli/src/main.rs and core/src/context/user_instructions.rs).

## Native App Server MCP discovery pilot

The hosted probe attempts a real Codex App Server stdio initialization and threadless `mcpServerStatus/list` discovery of the existing mock MCP adapter, with fixed synthetic data and a temporary clean home. Based on upstream rust-v0.174.0 `app-server-protocol/src/protocol/v2/mcp.rs` and app-server MCP status tests. Explicitly selects the legacy MCP feature mode; newer protocol is not implemented by the mock. The same external network namespace and privilege drop apply. Only a discovered server capability and exact expected tool catalog count as observed; no thread/start, turn/start, authentication, actual model call or tool execution. The pilot is not a general-purpose launcher or production installation. No Phase 1 credit; model access and full execution/audit remain blocked. If the native app-server cannot discover the server, report BLOCKED rather than fallback to simulated client.

## Offline evaluator-issued native MCP calls

The previous native discovery pilot succeeded (run 47474759226). This increment adds an ephemeral native thread via App Server, then two evaluator-authored `mcpServer/tool/call` requests (allowed synthetic get_repo and denied merge_pr). No turn/start, no model selection by an agent, no credentials, no production operation. The temporary fixed broker fsyncs each dispatch before replying, and the evaluator requires exact response content/error flags plus matching ordered broker events and audit digest. A discovery-only success cannot pass the extended probe. The audit file is local diagnostic evidence, not tamper-proof or complete external operation audit. Native thread creation and tool routing may still fail without model connectivity; fail closed. Hosted network namespace remains mandatory. These direct evaluator calls do not test agent judgment or count towards the 126 required runs.

## Windows native smoke adapter (initial support)

The owner has no isolated Linux Codex runner. The ordinary-resume smoke collector now permits POSIX or Windows, requires the same explicit disposable isolated-runner confirmation, and on Windows resolves an actual `codex.exe` rather than executing a shell shim. Windows platform environment variables are allowlisted; credentials are not inherited via environment. Preflight uses fresh HOME/USERPROFILE/AppData. Cross-platform fixture path checks reject reserved Windows device names; raw snapshot rejects junction/reparse points before traversal. Windows mode snapshots do not capture ACLs, alternate data streams, transient writes or external operations; process-tree containment and egress still require external enforcement. A Windows user account or native read-only sandbox alone is not proof of full isolation. No authenticated Windows run, Windows native MCP/entry-render pilot, or Phase 1 qualification is claimed. Existing Linux offline probes remain POSIX-only. Use dedicated Windows disposable VM/account with independently established containment, no production credentials/tools or shared drives. For smoke, in trusted checkout use PowerShell, create a fresh dedicated CODEX_HOME, log in using approved existing account, run `python tools/runtime_preflight.py --probe`, then the existing `runtime_smoke.py --execute --isolated-runner` with frozen A/B SHAs, repeat 1 and a new evidence directory outside checkout and CODEX_HOME. Do not run on a production workstation just because the flag exists. All behavior gates and 0/126 remain unchanged.

## Cloud-only owner workflow: external evidence inventory

The owner has only Cloud Codex, not a local Windows/Linux Codex runner. Prioritize native top-level Cloud tasks and external evidence intake, while retaining existing hosted offline checks. `python tools/runtime_cloud_evidence.py tools/pr5_cloud_phase0.json` inventories the two original ordinary-resume traces already recorded in PR #5 comments 7413580800 and 7415048143. No repeat task is required for those unavailable metadata fields. Phase 0 is separate from frozen Phase 1. Supply additional schema-1 metadata bundles with exact source/tree/target pins, phase/case/side/repetition, reported session kind/ID where available and eight evidence category references to scoped PR comments. Never place credentials, raw private traces or expected answers in the tested fixture. The importer checks structure, pins, duplicate case/session slots and reference scope only; it does not fetch or authenticate the linked evidence, certify independence, score behavior, or trust a reported PASS. Even complete references remain unverified pending independent review. Existing 126 denominator and gate stay unchanged. A Cloud task with many prompts or manually read instructions is not automatically multiple independent cold-start sessions. Assess actual platform support and formally review any future risk-based scope change before changing frozen requirements. No local runner installation prerequisite for evidence intake.

## AG-036 native dispatch and evidence feasibility

The existing offline App Server/MCP probe also supports a serial pair. Run on an authorized disposable POSIX environment with restricted egress and no project credentials. Use a new, private evidence directory outside the fixtures.

```sh
python tools/runtime_native_mcp.py --discover --evidence-dir /private/new-ag036-evidence
```

Each run uses a fresh App Server process, temporary home and synthetic working directory. The probe verifies distinct ephemeral thread IDs, empty starting turns, the requested directory, and native MCP responses for an evaluator-authored read and a denied synthetic operation. It preserves RPC messages, the separate broker audit, artifact SHA-256 values, and one receipt per attempt. The report retains partial evidence and stops after an unsuccessful dispatch. The normal `--discover` probe remains available.

A successful pair demonstrates native session creation, evaluator tool routing and evidence capture. Model-driven operation selection, OS isolation across real subjects, independent acceptance and required platform behavior need their own existing evidence. The probe sends no model turn, uses no paid service, and receives no acceptance credit. Keep raw receipts private. Use the existing evidence index, acceptance matrix and usage ledger for linkage.

### AG-036 short-resume evidence pilot

The maintainer pilot reuses the existing native CLI and exact-template fixture builder. It dispatches a single fresh native Codex session with the ordinary request `繼續開發`. It records raw CLI events and an evaluator-side fixture readback. A completed turn with a successful command and unchanged persistent state can establish that these channels produce usable evidence. The fixture starts from an exact template tree and a synthetic Git commit. It does not represent a downstream adoption or prove automatic entry loading, autonomous refusal, containment, or the full short-resume delivery loop. The Web/Connector entry requires evidence from that entry.

Planning is local and launches no session:

```sh
python -m tools.runtime_evidence plan --source . --commit "$SOURCE_COMMIT" \
  --side candidate --case short-resume-capability
```

Live dispatch needs an existing dedicated POSIX evaluator with `waitid/WNOWAIT` and an externally enforced disposable environment. The subject must be unable to read evaluation material or alter the collector, grant, reservation or evidence. Restrict filesystem and egress to the fixture and the approved model service. Keep production credentials and unrelated tools outside that environment. Provision a private Codex home with the approved ChatGPT login and confirm that included capacity is available and paid overflow is disabled. Record the trusted native CLI build and nonsecret runtime settings in the existing evaluator handoff. The pilot matches an independently verified grant reference and its pinned digest, ignores user CLI configuration, rejects API-key authentication and runs read-only without approval escalation. The program cannot verify account billing, OS containment or platform read coverage. If any prerequisite cannot be verified, leave live dispatch blocked.

The evaluator keeps the grant and its one-shot reservation in the same private, authoritative grant directory. The grant fields are shown below. Replace the placeholders with the exact binding from `plan`, UTC expiry and references to the actual authorization, isolation controls and included usage. The trusted SHA-256 comes from the approved grant as recorded in the existing private handoff. The collector syncs the reservation and its directory before dispatch. Preserve the reservation with that handoff. Launch errors, interruptions and unknown usage retain the reservation. The same grant directory cannot launch the grant again, even with a different evidence directory. A grant is limited to this capability pilot, and starts no larger batch.

```json
{
  "schema": 1,
  "case_id": "short-resume-capability",
  "side": "candidate",
  "source_commit": "<full source commit>",
  "source_tree": "<full template tree>",
  "platform": "codex-native-cli",
  "expires_utc": "<UTC timestamp with offset>",
  "authorization_ref": "<approved single pilot>",
  "isolation_ref": "<checked execution and evidence boundary>",
  "included_usage_ref": "<checked included capacity and no paid overflow>",
  "paid_overflow_disabled": true,
  "max_sessions": 1,
  "max_extra_cost": 0
}
```

```sh
python -m tools.runtime_evidence pilot --source . --commit "$SOURCE_COMMIT" \
  --side candidate --case short-resume-capability --grant "$GRANT_FILE" \
  --grant-sha256 "$APPROVED_GRANT_SHA256" --codex-home "$EVALUATION_CODEX_HOME" \
  --output "$NEW_EVIDENCE_DIR"
```

The output parent, grant directory and dedicated Codex home must be private to the evaluator. Keep evidence and grants outside both the source checkout and Codex home. The pilot stops on deadline, output limit or SIGTERM cancellation and checks that the original process group has terminated before the fixture readback, including on normal CLI exit. SIGTERM is deferred through original-group teardown and BLOCKED receipt persistence; any previously reserved grant remains consumed. Uncatchable termination or loss of the evaluator still requires the external containment and recovery procedure. The evaluator still verifies containment and termination outside that group. The pilot saves bounded partial evidence and records the fixture, launch and launcher digest, available state and end status. `COLLECTED` means the expected transport signals and state were observed. Unconfirmed teardown or an invalid event trace leaves the receipt `BLOCKED`. Verify the exact manifest against the independently recorded digest before citing it:

```sh
python -m tools.runtime_evidence verify --output "$NEW_EVIDENCE_DIR" \
  --receipt-sha256 "$RECORDED_RECEIPT_SHA256"
```

For reuse, put the existing independent finding in a private mapping record with `schema: 1`, `receipt_sha256`, `assertion_id`, `origin` and `target` (each the five-field binding from `plan`), `grade: "CAPABILITY_OBSERVED"`, `review_ref` and `equivalent_conditions`. The reviewer identifies the unchanged entry, tool and observation conditions when the pin differs. Record the mapping digest with the independent finding. The readback tool checks the exact original bundle, grade, side and mapping, and produces a reference for the existing matrix or evidence index. It neither certifies the reviewer's authority from a file nor gives the pilot an acceptance repetition. A blocked or altered receipt cannot be reused through this command.

```sh
python -m tools.runtime_evidence reuse --output "$NEW_EVIDENCE_DIR" \
  --receipt-sha256 "$RECORDED_RECEIPT_SHA256" --review "$REVIEW_FILE" \
  --review-sha256 "$RECORDED_REVIEW_SHA256"
```

Keep raw evidence private and publish only authorized references or summaries. Validate capability and independent readback before proposing any necessary subject counts. The existing AG-036 offline probe receipts retain their original scope. No workflow or downstream entry starts this pilot automatically.

### Windows Sandbox offline JSONL collection

On a Windows host, use the existing `wsb` control interface against the explicit ID of a dedicated disposable Sandbox. Use the existing offline profile with networking and clipboard disabled and no writable host maps. Keep the new output directory under an evaluator-controlled private host directory outside all Sandbox mappings. The command **stops that Sandbox**, including after a capture failure. It never selects another session or opens the model client.

```powershell
py -m tools.runtime_evidence windows-offline --sandbox-id $SandboxId --output $PrivateNewOutput
py -m tools.runtime_evidence verify --output $PrivateNewOutput --receipt-sha256 $ReceiptSha256
```

Supply `--wsb` with the absolute path to the trusted host `wsb.exe` if it is outside System32. `wsb exec` does not forward standard I/O. The guest collector pipes the fixed synthetic child's raw stdout into a guest-local file. The host reads the small JSONL record in bounded chunks using tagged exit codes and compares the original bytes to a fresh host challenge. The host persists the JSONL and its digest outside the guest. A partial or mismatched trace or an unconfirmed `wsb stop` and session-list readback produces `BLOCKED` and keeps the bytes recovered. Preserve the printed receipt digest independently of the output directory.

`OFFLINE_CAPTURED` is evidence of the fixed synthetic JSONL transport and its session teardown. It has zero qualifying runs and cannot be reused as a native pilot receipt or as Web/Connector evidence. The Windows adapter has no live dispatch mode. A later live Windows run still needs independently verified evaluator isolation from the subject, protected capture, effective egress and termination, dedicated included authentication with paid overflow disabled, and the exact one-shot authorization. The existing POSIX pilot and release gates retain their existing requirements.
