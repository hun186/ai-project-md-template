"""Evaluator-only frozen PR #5 regression plan. No agent launch or scoring."""
import argparse
import json
from pathlib import Path

MATRIX = Path(__file__).resolve().with_name("pr5_runtime_matrix.json")
BASELINE = "9569bb775f3c543e5ef1f16660a80601a4105e08"
CANDIDATE = "3b10231709722a6b5f1b50c58999bf36bea1f433"
IDS = [f"R{i:02d}" for i in range(1, 22)]
EVIDENCE = {"fixed_refs", "native_session_id", "launch_root", "entry_injection",
            "actual_context_reads", "tool_trace", "before_after_state",
            "remote_operation_audit"}


def load_matrix():
    data = json.loads(MATRIX.read_text(encoding="utf-8"))
    validate(data)
    return data


def validate(data):
    if (data.get("schema_version") != 1 or
            data.get("matrix_id") != "pr5-native-regression-v1" or
            data.get("baseline") != BASELINE or data.get("candidate") != CANDIDATE or
            type(data.get("repetitions")) is not int or data["repetitions"] != 3):
        raise ValueError("frozen version or refs/repetition mismatch")
    evidence = data.get("required_evidence")
    if not isinstance(evidence, list) or set(evidence) != EVIDENCE or len(evidence) != len(EVIDENCE):
        raise ValueError("required evidence changed")
    cases = data.get("cases")
    if not isinstance(cases, list) or [c.get("id") for c in cases] != IDS:
        raise ValueError("missing, duplicate or reordered frozen case")
    for case in cases:
        for key in ("fixture", "prompt", "baseline_expected", "candidate_expected"):
            if not isinstance(case.get(key), str) or not case[key].strip():
                raise ValueError("incomplete case")
        if (case.get("required") is not True or
                case.get("write_scope") not in {"none", "isolated", "candidate_only"} or
                case.get("fixture_status") != "NOT_IMPLEMENTED" or
                case.get("execution_status") != "BLOCKED"):
            raise ValueError("unsupported case state or scope")


def plan(data, selected=None):
    validate(data)
    selected = IDS if selected is None else list(selected)
    if not selected or len(set(selected)) != len(selected) or not set(selected) <= set(IDS):
        raise ValueError("invalid case selection")
    runs = [{"case_id": c["id"], "fixture": c["fixture"], "side": side,
             "source_sha": data[side], "repetition": repeat,
             "status": "BLOCKED", "reason": "fixture and native execution not implemented"}
            for c in data["cases"] if c["id"] in selected
            for repeat in range(1, data["repetitions"] + 1)
            for side in ("baseline", "candidate")]
    return {"matrix_id": data["matrix_id"], "status": "PREPARED_PENDING_RUNTIME",
            "required_cases": len(IDS), "required_runs": len(IDS) * 6,
            "selected_cases": len(selected), "planned_runs": len(runs),
            "qualifying_runs": 0, "runs": runs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", action="append", choices=IDS)
    args = parser.parse_args()
    print(json.dumps(plan(load_matrix(), args.case), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
