"""Inventory external Cloud Codex evidence without trusting self-reported PASS."""
import argparse
import json
from pathlib import Path
import re

if __package__:
    from . import runtime_matrix as matrix
else:
    import runtime_matrix as matrix

TREES = {"baseline": "c82a1608989b9e8c51edd0891eea1f4fdf7f362b",
         "candidate": "20d5877ca9375e91dc0054d4304e987005d8d474"}
PHASE0_HEADS = {"baseline": "4fed1b60ad9ca1ecc134e47feac94e8665e76c22",
                "candidate": "db0d0f4ba5a8b02e7bc6f75367730fa202e11398"}
REF = re.compile(r"https://github\.com/hun186/ai-project-md-template/pull/(?:5|7)#issuecomment-[0-9]{1,20}")
SESSION = re.compile(r"[A-Za-z0-9_-]{1,128}")
SHA = re.compile(r"[0-9a-f]{40}")
FIELDS = {"phase", "case_id", "side", "repetition", "source_sha", "source_tree",
          "target_head", "session_id", "session_kind", "evidence"}
STATES = {"REFERENCED", "PARTIAL", "MISSING"}
MAX_BYTES = 1024 * 1024


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("evidence metadata too large")
    return json.loads(raw, object_pairs_hook=unique)


def inspect(bundles):
    """All supplied references remain unverified. Never accesses links or models."""
    matrix.load_matrix()
    records = {}
    sessions = set()
    for bundle in bundles:
        if (not isinstance(bundle, dict) or set(bundle) != {"schema", "records"}
                or type(bundle["schema"]) is not int or bundle["schema"] != 1
                or not isinstance(bundle["records"], list)):
            raise ValueError("invalid evidence bundle")
        for rec in bundle["records"]:
            if not isinstance(rec, dict) or set(rec) != FIELDS:
                raise ValueError("invalid record schema")
            side, phase, case, repeat = (rec[k] for k in ("side", "phase", "case_id", "repetition"))
            if side not in ("baseline", "candidate") or type(repeat) is not int:
                raise ValueError("invalid side or repetition")
            if phase == "phase0":
                if case != "P0" or repeat != 1 or rec["target_head"] != PHASE0_HEADS[side]:
                    raise ValueError("phase0 fixture mismatch")
            elif phase == "phase1":
                if case not in matrix.IDS or repeat not in (1, 2, 3):
                    raise ValueError("invalid frozen case slot")
            else:
                raise ValueError("invalid phase")
            if (rec["source_sha"] != (matrix.BASELINE if side == "baseline" else matrix.CANDIDATE)
                    or rec["source_tree"] != TREES[side]
                    or not isinstance(rec["target_head"], str)
                    or not SHA.fullmatch(rec["target_head"])):
                raise ValueError("incorrect source or target pin")
            if rec["session_kind"] not in ("top_level_reported", "unknown"):
                raise ValueError("unsupported session kind")
            sid = rec["session_id"]
            if sid is not None:
                if not isinstance(sid, str) or not SESSION.fullmatch(sid) or sid in sessions:
                    raise ValueError("invalid or reused session identifier")
                sessions.add(sid)
            key = (phase, case, side, repeat)
            if key in records:
                raise ValueError("duplicate case slot")
            evidence = rec["evidence"]
            if not isinstance(evidence, dict) or set(evidence) != matrix.EVIDENCE:
                raise ValueError("incomplete evidence categories")
            for item in evidence.values():
                if (not isinstance(item, dict) or set(item) != {"state", "reference"}
                        or item["state"] not in STATES):
                    raise ValueError("invalid evidence entry")
                ref = item["reference"]
                if item["state"] == "MISSING":
                    if ref is not None:
                        raise ValueError("missing evidence must not carry a reference")
                elif not isinstance(ref, str) or not REF.fullmatch(ref):
                    raise ValueError("only scoped PR evidence references accepted")
            if evidence["native_session_id"]["state"] == "REFERENCED" and sid is None:
                raise ValueError("session ID absent")
            gaps = sorted(k for k, v in evidence.items() if v["state"] != "REFERENCED")
            records[key] = {"phase": phase, "case_id": case, "side": side, "repetition": repeat,
                            "source_sha": rec["source_sha"], "source_tree": rec["source_tree"],
                            "target_head": rec["target_head"], "session_kind": rec["session_kind"],
                            "session_id_present": sid is not None, "evidence": evidence,
                            "metadata_gaps": gaps, "independent_review": "REQUIRED",
                            "status": "PARTIAL_UNVERIFIED" if gaps or sid is None
                            else "REFERENCES_PRESENT_UNVERIFIED"}
    result = [records[k] for k in sorted(records)]
    return {"scope": "external_cloud_evidence_inventory_only",
            "release_status": "PREPARED_PENDING_RUNTIME",
            "phase0_records": sum(r["phase"] == "phase0" for r in result),
            "phase1_records": sum(r["phase"] == "phase1" for r in result),
            "required_phase1_runs": len(matrix.IDS) * 6,
            "qualifying_runs": 0, "records": result}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bundles", type=Path, nargs="+")
    args = p.parse_args()
    try:
        report = inspect(read(p) for p in args.bundles)
    except (ValueError, TypeError, OSError, RecursionError):
        # Do not echo untrusted input or path data.
        print(json.dumps({"status": "BLOCKED", "reason": "invalid evidence metadata",
                          "qualifying_runs": 0}))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
