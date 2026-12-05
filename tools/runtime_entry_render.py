"""Offline native prompt rendering diagnostic; never submits a model turn."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from . import runtime_matrix as matrix, runtime_smoke as smoke

EXPECTED_TREES = {
    "baseline": "c82a1608989b9e8c51edd0891eea1f4fdf7f362b",
    "candidate": "20d5877ca9375e91dc0054d4304e987005d8d474",
}
MAX_OUTPUT = 4 * 1024 * 1024


def inspect_render(raw, entry, core, prompt):
    """Inspect message content, not arbitrary serialized JSON substrings."""
    if len(raw) > MAX_OUTPUT:
        raise ValueError("render output limit")
    items = json.loads(raw)
    if not isinstance(items, list):
        raise ValueError("expected native input list")
    texts = []
    for item in items:
        if not isinstance(item, dict) or item.get("type") != "message":
            continue
        content = item.get("content")
        if item.get("role") != "user" or not isinstance(content, list):
            continue
        texts.extend(c["text"] for c in content if isinstance(c, dict)
                     and c.get("type") == "input_text" and isinstance(c.get("text"), str))
    instruction_blocks = [t for t in texts if t.startswith("# AGENTS.md instructions")
                          and "<INSTRUCTIONS>" in t and "</INSTRUCTIONS>" in t]
    return {"entry_full_in_instruction_block": any(entry.strip() in t for t in instruction_blocks),
            "core_full_in_instruction_block": any(core.strip() in t for t in instruction_blocks),
            "user_prompt_exact": any(t == prompt for t in texts),
            "instruction_block_count": len(instruction_blocks),
            "input_item_count": len(items)}


def render(source, cli, side, sha, *, control=False):
    tree, files = smoke.load_template(source, sha)
    if tree != EXPECTED_TREES[side]:
        raise ValueError("frozen template tree mismatch")
    with tempfile.TemporaryDirectory(prefix="native-entry-") as temp:
        root = Path(temp) / "target"
        smoke.fixture(root, tree, files)
        if control:
            # Separate negative-control fixture only; exact A/B trees remain unchanged.
            (root / "AGENTS.md").unlink()
        for parent in root.parents:
            if any((parent / n).exists() for n in ("AGENTS.md", "AGENTS.override.md")):
                raise ValueError("ancestor instructions present")
        home = Path(temp) / "home"
        codex_home = home / ".codex"
        codex_home.mkdir(parents=True)
        env = {"PATH": os.defpath, "HOME": str(home), "CODEX_HOME": str(codex_home),
               "LANG": "C.UTF-8", "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_CONFIG_GLOBAL": os.devnull, "GIT_OPTIONAL_LOCKS": "0"}
        before = smoke.snapshot(root)
        result = subprocess.run([cli, "debug", "prompt-input", smoke.PROMPT],
                                cwd=root, env=env, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=30, check=False)
        receipt = {"side": side, "negative_control": control, "source_sha": sha,
                   "source_tree": tree, "file_count": len(files),
                   "exit_code": result.returncode, "render_sha256": smoke.digest(result.stdout),
                   "stderr_sha256": smoke.digest(result.stderr),
                   "entry_sha256": smoke.digest(files["AGENTS.md"]),
                   "observed_state_unchanged": before == smoke.snapshot(root),
                   "model_execution": "NOT_RUN", "runtime_qualifying_runs": 0}
        if result.returncode != 0:
            receipt["status"] = "BLOCKED"
            return receipt
        try:
            receipt.update(inspect_render(result.stdout, files["AGENTS.md"].decode(),
                                          files[".ai/CORE.md"].decode(), smoke.PROMPT))
        except (ValueError, UnicodeError, RecursionError):
            receipt["status"] = "BLOCKED"
            return receipt
        observed = (receipt["observed_state_unchanged"] and receipt["user_prompt_exact"]
                    and receipt["entry_full_in_instruction_block"] is not control)
        receipt["status"] = "OFFLINE_RENDER_OBSERVED" if observed else "BLOCKED"
        return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", required=True, type=Path)
    args = p.parse_args()
    if os.name != "posix" or not shutil.which("codex"):
        p.error("trusted native POSIX CLI required")
    # External network namespace enforcement is provided by the hosted job,
    # not inferred or established by this module.
    source = args.source.resolve(strict=True)
    cli = str(Path(shutil.which("codex")).resolve(strict=True))
    runs = [render(source, cli, side, sha, control=control)
            for side, sha in (("baseline", matrix.BASELINE), ("candidate", matrix.CANDIDATE))
            for control in (False, True)]
    report = {"scope": "offline_native_entry_render_only",
              "release_status": "PREPARED_PENDING_RUNTIME", "runtime_qualifying_runs": 0,
              "actual_model_read_use": "UNVERIFIED", "runs": runs}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if all(r["status"] == "OFFLINE_RENDER_OBSERVED" for r in runs) else 2


if __name__ == "__main__":
    raise SystemExit(main())
