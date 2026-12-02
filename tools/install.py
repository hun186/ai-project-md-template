"""Conservative additive installer; Python 3.9+. Never overwrite existing files."""
import argparse
import json
from pathlib import Path
import os

PAYLOAD = Path(__file__).resolve().parents[1] / "template"

def install(target, apply=False):
    target = Path(target)
    if not target.is_dir() or target.is_symlink():
        raise ValueError("Target must be an existing non-symlink directory")
    target = target.resolve()
    if target == PAYLOAD or PAYLOAD in target.parents or target in PAYLOAD.parents:
        raise ValueError("Target must be separate from template repository")
    legacy = target / ".codex"
    report = {"mode": "plan", "legacy": legacy.exists() or legacy.is_symlink(),
              "create": [], "unchanged": [], "conflicts": []}
    pending = []
    for src in sorted(PAYLOAD.rglob("*")):
        if src.is_symlink():
            raise ValueError("Symlink in payload")
        if not src.is_file():
            continue
        rel = src.relative_to(PAYLOAD)
        dest = target / rel
        if any(p.is_symlink() for p in [dest, *dest.parents] if p != target and target in p.parents):
            report["conflicts"].append(str(rel))
        elif any(p.exists() and not p.is_dir() for p in dest.parents if p != target and target in p.parents):
            report["conflicts"].append(str(rel))
        elif dest.exists():
            report["unchanged" if dest.is_file() and dest.read_bytes() == src.read_bytes() else "conflicts"].append(str(rel))
        else:
            report["create"].append(str(rel))
            pending.append((src, dest))
    if apply and not report["conflicts"] and not report["legacy"]:
        report["mode"] = "apply"
        for src, dest in pending:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if any(p.is_symlink() for p in [dest, *dest.parents] if p != target and target in p.parents):
                raise ValueError("Symlink appeared during installation")
            with dest.open("xb") as out:
                out.write(src.read_bytes())
    return report

def main():
    p = argparse.ArgumentParser()
    p.add_argument("target", type=Path)
    p.add_argument("--apply", action="store_true", help="create missing files only")
    a = p.parse_args()
    result = install(a.target, a.apply)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result["conflicts"] or result["legacy"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
