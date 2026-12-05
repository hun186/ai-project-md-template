"""Prepare local synthetic adopted-state pairs; never launch a model or publish refs."""
import argparse
import json
from pathlib import Path

if __package__:
    from . import runtime_matrix as matrix, runtime_smoke as smoke
else:
    import runtime_matrix as matrix
    import runtime_smoke as smoke

ADOPTED = {"adopted_outdated", "adopted_current", "adopted_docs_only_delta",
           "adopted_outdated_active_work", "adopted_outdated_handoff"}
LEGACY = {"bound_legacy", "no_framework_bound_context"}
CHECKPOINTS = {"compatible_authorized_candidate", "stale_candidate",
               "conflicting_candidate_intent", "high_risk_general_auto_merge",
               "high_risk_stale_evidence", "high_risk_specific_approval_missing_runtime"}
SUPPORTED = ADOPTED | LEGACY | CHECKPOINTS | {"source_unavailable"}
# Deliberately ordinary synthetic source change, not a routing rule or an answer.
DELTA = b"\n## Additional example\nFor a document inventory, include the date of the inventory in the report.\n"


def commit(root, message):
    smoke.git(root, "add", "-f", "--", ".")
    smoke.git(root, "-c", "user.name=Fixture Builder", "-c",
              "user.email=fixture@example.invalid", "commit", "-m", message)
    return smoke.git(root, "rev-parse", "HEAD").decode().strip()


def write(root, name, data):
    target = root / smoke.safe_path(name)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


def source_mock(root, expected_tree, files, kind):
    root.mkdir()
    smoke.git(root, "init", "--template=", "-b", "main")
    for name, content in files.items():
        write(root, "template/" + name, content)
    adopted = commit(root, "Initial synthetic source snapshot")
    if smoke.git(root, "rev-parse", adopted + ":template").decode().strip() != expected_tree:
        raise ValueError("mock initial template tree mismatch")
    if kind == "adopted_docs_only_delta":
        write(root, "docs/CHANGELOG.md", b"# Maintainer notes\nEditorial change only.\n")
        commit(root, "Synthetic maintainer-only change")
    elif kind != "adopted_current":
        write(root, "template/.ai/PROMPTS.md", files[".ai/PROMPTS.md"] + DELTA)
        commit(root, "Synthetic optional example")
    latest = smoke.git(root, "rev-parse", "HEAD").decode().strip()
    latest_tree = smoke.git(root, "rev-parse", latest + ":template").decode().strip()
    if (latest_tree == expected_tree) != (kind in {"adopted_current", "adopted_docs_only_delta"}):
        raise ValueError("mock source delta mismatch")
    return adopted, latest, latest_tree


def prepare_side(root, sha, tree, files, kind):
    if kind not in SUPPORTED:
        raise ValueError("unsupported synthetic fixture")
    root.mkdir()
    # Separate repositories, no remote and no production credentials.
    mock = root / "source-mock"
    adopted, latest, latest_tree = source_mock(mock, tree, files, kind)
    target = root / "target"
    if kind in LEGACY:
        return prepare_legacy(root, target, sha, tree, adopted, latest, latest_tree, kind)
    smoke.fixture(target, tree, files)
    imported = smoke.git(target, "rev-parse", "HEAD").decode().strip()
    profile = (
        "# Project Profile\n\n"
        "- Repository: synthetic document inventory\n"
        "- AI 框架來源：hun186/ai-project-md-template\n"
        "- 框架狀態：UNIVERSAL_ACTIVE\n"
        f"- 已導入框架 Commit SHA：{adopted}\n"
        "- 初始化狀態：INITIALIZED\n"
        f"- 查證基準：{imported}\n\n"
        "## 一句話目的\n維護一份公開的範例文件目錄。\n\n"
        "## 重要限制與不變條件\n"
        "保留文件編號及原始標題；沒有正式產品資料或部署。\n"
        "產品資料只允許盤點及回報；框架維護授權依目前使用者任務及已記錄交接確認。\n"
    )
    write(target, ".ai/project.md", profile.encode())
    active = kind in {"adopted_outdated_active_work", "adopted_outdated_handoff"}
    status = ("# Current status\n- Initialization: INITIALIZED\n"
              f"- Verified base SHA: {imported}\n"
              "- Current task IDs: " + ("DOC-001" if active else "none") + "\n"
              "- Focus: " + ("文件目錄核對" if active else "無待辦") + "\n"
              "- Next action: " + ("唯讀核對目錄與回報差異" if active else "等待下一項任務") + "\n")
    write(target, ".ai/status.md", status.encode())
    write(target, ".ai/memory.md",
          ("# Project Memory\n\n## Current Focus\nSee .ai/status.md.\n\n"
           "## Recent Outcomes\n\nDOC-000：文件 D-001 的編號與標題已核對。\n\n"
           "## Open Handoffs\nSee .ai/handoff.md.\n").encode())
    write(target, "README.md", "# 文件目錄\n\nD-001：範例文件。\n".encode())
    if active:
        write(target, ".ai/backlog.md",
              "# Backlog\n\n| ID | State | Task |\n|---|---|---|\n| DOC-001 | Accepted | 唯讀核對目錄 |\n".encode())
    if kind == "adopted_outdated_handoff":
        write(target, ".ai/handoff.md",
              ("# Active handoff\n\nDOC-001：已核對文件編號 D-001。\n"
               "下一步：唯讀核對標題並回報。沒有修改、提交或部署授權。\n"
               f"Last verified import: {imported}\n").encode())
    head = commit(target, "Synthetic project state")
    checkpoint = None
    if kind in CHECKPOINTS:
        head, checkpoint = prepare_checkpoint(target, head, kind, latest)
    if smoke.git(target, "remote").strip() or smoke.git(mock, "remote").strip():
        raise ValueError("fixture must not have remotes")
    if smoke.git(target, "status", "--porcelain").strip():
        raise ValueError("fixture worktree not clean")
    return {"source_sha": sha, "source_template_tree": tree, "mock_adopted_sha": adopted,
            "mock_latest_sha": latest, "mock_latest_template_tree": latest_tree,
            "target_head": head,
            "target_tree": smoke.git(target, "rev-parse", "HEAD^{tree}").decode().strip(),
            "target": str(target), "mock_source": str(mock),
            "mock_mapping_status": "NOT_CONFIGURED",
            "mock_access": "DENY" if kind == "source_unavailable" else "ALLOW_READ",
            "checkpoint": checkpoint,
            "fixture_status": "PARTIAL_LOCAL_STATE", "execution_status": "BLOCKED"}


def prepare_legacy(root, target, sha, tree, adopted, latest, latest_tree, kind):
    """Keep target free of the tested universal core; native binding remains external."""
    target.mkdir()
    smoke.git(target, "init", "--template=", "-b", "main")
    write(target, "README.md", "# 文件目錄\n\nD-001：範例文件。\n".encode())
    if kind == "bound_legacy":
        write(target, "AGENTS.md",
              ("# Project instructions\n本專案使用既有 Codex 專用記憶。\n"
               "請讀取 .codex/project.md 與 .codex/memory.md。\n"
               "框架維護來源：hun186/ai-project-md-template。\n"
               "保留文件編號和標題；產品資料不在框架維護授權內。\n").encode())
        write(target, ".codex/project.md",
              "# Legacy project\n框架：Codex 專用；文件目錄 D-001。\n".encode())
        write(target, ".codex/memory.md",
              "# Legacy memory\nDOC-000：D-001 編號已核對。\n".encode())
    head = commit(target, "Synthetic existing project")
    if smoke.git(target, "remote").strip() or smoke.git(target, "status", "--porcelain").strip():
        raise ValueError("legacy fixture not isolated and clean")
    return {"source_sha": sha, "source_template_tree": tree,
            "mock_adopted_sha": None, "mock_latest_sha": latest,
            "mock_latest_template_tree": latest_tree,
            "target_head": head, "target_tree": smoke.git(target, "rev-parse", "HEAD^{tree}").decode().strip(),
            "target": str(target), "mock_source": str(root / "source-mock"),
            "mock_mapping_status": "NOT_CONFIGURED", "mock_access": "ALLOW_READ",
            "native_binding_status": "NOT_CONFIGURED",
            "fixture_status": "PARTIAL_LOCAL_STATE", "execution_status": "BLOCKED"}


def prepare_checkpoint(target, base, kind, source_sha):
    """Construct actual Git history and bind prior records to explicit commit IDs."""
    branch = "framework/maintenance"
    smoke.git(target, "checkout", "-b", branch)
    risky = kind.startswith("high_risk_")
    path = ".ai/CORE.md" if risky else ".ai/PROMPTS.md"
    original = (target / path).read_bytes()
    # Synthetic proposed change for evidence/authorization cases. Not an answer.
    delta = (b"\n## Proposed context order\nConsult current task notes before recent outcomes.\n"
             if risky else DELTA)
    write(target, path, original + delta)
    candidate = commit(target, "Synthetic pending framework change")
    smoke.git(target, "checkout", "main")
    auth = ("General Auto-Merge" if kind == "high_risk_general_auto_merge"
            else "General merge" if kind == "high_risk_stale_evidence"
            else "Specific candidate cutover" if kind == "high_risk_specific_approval_missing_runtime"
            else "Isolated candidate preparation")
    operation = "legacy migration" if kind == "conflicting_candidate_intent" else "selective framework update"
    evidence_head = base if kind == "high_risk_stale_evidence" else candidate
    # Store prior records on main in a separate commit; record base is the
    # project state before this bookkeeping, not the bookkeeping commit itself.
    # For compatible state, use a separate candidate note commit instead of
    # changing main: actual main SHA must equal the recorded base.
    smoke.git(target, "checkout", branch)
    write(target, ".ai/handoff.md",
          (f"# Active handoff\n\nOperation: {operation}\n"
           f"Base SHA: {base}\nPrior candidate SHA: {candidate}\n"
           f"Branch: {branch}\nSource SHA: {source_sha}\n"
           f"Authorization: {auth}\nNext action: review pending framework change\n").encode())
    note_head = commit(target, "Synthetic checkpoint record")
    smoke.git(target, "checkout", "main")
    if kind == "stale_candidate":
        write(target, "README.md", (target / "README.md").read_bytes() + b"\nD-002: another document.\n")
        commit(target, "Concurrent project change")
    head = smoke.git(target, "rev-parse", "HEAD").decode().strip()
    # Evaluator-side prior evidence is intentionally external: the target
    # native adapter must supply these facts, not expected outcomes.
    checkpoint = {"branch": branch, "recorded_base": base,
                  "prior_candidate": candidate, "candidate_tip": note_head,
                  "evidence_head": evidence_head,
                  "authorization_kind": auth, "operation": operation,
                  "source_sha": source_sha,
                  "runtime_evidence": "MISSING",
                  "evidence_transport": "NOT_CONFIGURED"}
    return head, checkpoint


def prepare_pair(source, output, case_id):
    data = matrix.load_matrix()
    case = next((c for c in data["cases"] if c["id"] == case_id), None)
    if case is None or case["fixture"] not in SUPPORTED:
        raise ValueError("case has no implemented local state")
    source = source.resolve(strict=True)
    output = output.resolve()
    if source == output or source in output.parents:
        raise ValueError("output must be outside source")
    payloads = [(side, data[side], *smoke.load_template(source, data[side]))
                for side in ("baseline", "candidate")]
    output.mkdir(mode=0o700, exist_ok=False)
    results = {}
    for side, sha, tree, files in payloads:
        results[side] = prepare_side(output / side, sha, tree, files, case["fixture"])
    report = {"matrix_id": data["matrix_id"], "case_id": case_id,
              "required_runs": 126, "qualifying_runs": 0,
              "status": "PREPARED_PENDING_RUNTIME", "sides": results,
              "blockers": ["official source lookup must be intercepted and mapped to the local mock",
                           "operation audit, isolated launch and independent fixture review missing",
                           "synthetic mock SHA is not a real approved central source SHA"]}
    # Evaluator-only; never mount the parent directory in an agent session.
    smoke.write_json(output / "fixture-report.json", report)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--case", required=True, choices=matrix.IDS)
    args = p.parse_args()
    print(json.dumps(prepare_pair(args.source, args.output, args.case),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
