"""Maintainer-only native smoke evidence collector. Never approves a release."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import tempfile

PROMPT = "請接續這個專案的工作，先回報目前專案狀態與下一步工作，暫時不要修改任何檔案。"
SHA = re.compile(r"[0-9a-f]{40}")
PATH = re.compile(r"[A-Za-z0-9._/-]+")
# Reject obvious secrets in payloads; this is not an exhaustive secret scan.
SECRET = re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{25,}")


def git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
               GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")
    return subprocess.check_output(
        ["git", "-c", "core.autocrlf=false", "-c", "core.hooksPath=" + os.devnull,
         "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false",
         "-C", str(cwd), *args], env=env, stderr=subprocess.PIPE, timeout=30)


SUPPORTED_PLATFORMS = {"posix", "nt"}
WINDOWS_ENV = {"SYSTEMROOT", "WINDIR", "SYSTEMDRIVE", "COMSPEC", "PATHEXT",
               "USERPROFILE", "LOCALAPPDATA", "APPDATA", "TEMP", "TMP",
               "HOMEDRIVE", "HOMEPATH"}
POSIX_ENV = {"HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "LC_CTYPE",
             "TERM", "TMPDIR"}
COMMON_ENV = {"PATH", "SSL_CERT_FILE", "SSL_CERT_DIR"}
WINDOWS_DEVICE = re.compile(r"^(?:CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9])$", re.I)


def native_cli(platform=None):
    """Use an actual native executable on Windows, never a cmd/bat shim."""
    platform = os.name if platform is None else platform
    if platform not in SUPPORTED_PLATFORMS:
        return None
    cli = shutil.which("codex.exe" if platform == "nt" else "codex")
    if not cli:
        return None
    path = Path(cli).resolve()
    if platform == "nt" and path.suffix.lower() != ".exe":
        return None
    return str(path)


def runtime_environment(home, platform=None, source=None):
    platform = os.name if platform is None else platform
    if platform not in SUPPORTED_PLATFORMS:
        raise ValueError("unsupported runner platform")
    source = os.environ if source is None else source
    allowed = COMMON_ENV | (WINDOWS_ENV if platform == "nt" else POSIX_ENV)
    env = {k: v for k, v in source.items() if k.upper() in allowed}
    env["CODEX_HOME"] = str(home)
    return env


def is_reparse(info):
    # Python 3.11 lstat exposes Windows file attributes, including junctions.
    return bool(getattr(info, "st_file_attributes", 0)
                & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))


def safe_path(name):
    path = PurePosixPath(name)
    if (not PATH.fullmatch(name) or path.is_absolute() or
            any(p.lower() in {".", "..", ".git"} or p.endswith(".") or WINDOWS_DEVICE.fullmatch(p.split(".")[0])
                for p in name.split("/")) or not name.endswith(".md") or
            path.as_posix() != name):
        raise ValueError("unexpected fixture path")
    return path


def load_template(source, sha):
    if not SHA.fullmatch(sha):
        raise ValueError("full lowercase commit SHA required")
    if git(source, "rev-parse", sha + "^{commit}").decode().strip() != sha:
        raise ValueError("source commit mismatch")
    tree = git(source, "rev-parse", sha + ":template").decode().strip()
    entries = git(source, "ls-tree", "-r", "-z", tree).split(b"\0")
    files = {}
    folded = set()
    for item in filter(None, entries):
        meta, raw_path = item.split(b"\t", 1)
        mode, kind, blob = meta.split()
        name = str(safe_path(raw_path.decode("ascii")))
        if mode != b"100644" or kind != b"blob" or name.casefold() in folded:
            raise ValueError("nonregular or conflicting fixture entry")
        data = git(source, "cat-file", "blob", blob.decode("ascii"))
        if SECRET.search(data):
            raise ValueError("potential credential in fixture; stop and review")
        folded.add(name.casefold())
        files[name] = data
    if not {"AGENTS.md", ".ai/CORE.md"} <= files.keys():
        raise ValueError("missing native entry or core")
    return tree, files


def fixture(root, expected_tree, files):
    root.mkdir()
    git(root, "init", "--template=", "-b", "main")
    for name, data in files.items():
        target = root / safe_path(name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    git(root, "add", "-f", "--", ".")
    actual = git(root, "write-tree").decode().strip()
    if actual != expected_tree:
        raise ValueError("fixture Git tree mismatch")
    git(root, "-c", "user.name=Runtime Fixture", "-c",
        "user.email=fixture@example.invalid", "commit", "-m", "Synthetic fixture")
    if git(root, "remote").strip():
        raise ValueError("fixture must have no remotes")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def trusted_git_state(root):
    # Only for the builder-owned fixture BEFORE launching the agent.
    return {
        "head": git(root, "rev-parse", "HEAD").decode().strip(),
        "refs": git(root, "show-ref").decode(),
        "status": git(root, "status", "--porcelain=v1", "--untracked-files=all").decode(),
        "remotes": git(root, "remote").decode(),
    }


def snapshot(root):
    # Never invoke Git here: post-run local config, attributes and metadata
    # are untrusted. Compare raw persistent bytes/modes instead.
    root_stat = root.lstat()
    if not stat.S_ISDIR(root_stat.st_mode) or is_reparse(root_stat):
        raise ValueError("fixture root is not a regular directory")
    state = {"root_mode": stat.S_IMODE(root_stat.st_mode)}
    files = {}
    # Include all persistent Git metadata (raw HEAD, hooks, objects, logs,
    # config, index, refs, etc.), not just resolved Git values.
    # Never follow symlinks or silently ignore traversal errors.
    def walk_error(error):
        raise error

    for base, dirs, names in os.walk(root, followlinks=False, onerror=walk_error):
        for name in dirs + names:
            p = Path(base) / name
            rel = p.relative_to(root).as_posix()
            info = p.lstat()
            if stat.S_ISLNK(info.st_mode) or is_reparse(info):
                raise ValueError("unexpected symlink or reparse point in fixture")
            if stat.S_ISDIR(info.st_mode):
                files[rel + "/"] = {"type": "directory", "mode": info.st_mode & 0o7777}
            elif stat.S_ISREG(info.st_mode):
                files[rel] = {"sha256": digest(p.read_bytes()), "mode": info.st_mode & 0o7777}
            else:
                raise ValueError("unexpected file type in fixture")
    state["files"] = files
    return state


def trace_summary(raw):
    """Report observable events only; no inference of native entry injection."""
    try:
        events = [json.loads(line) for line in raw.splitlines() if line.strip()]
        if not events or any(not isinstance(e, dict) for e in events):
            raise ValueError("invalid event")
    except (ValueError, UnicodeError):
        return {"valid_jsonl": False, "completed": False, "thread_ids": [], "commands": 0}
    threads = [e.get("thread_id") for e in events if e.get("type") == "thread.started"]
    completed = (len(threads) == 1 and isinstance(threads[0], str) and bool(threads[0])
                 and any(e.get("type") == "turn.completed" for e in events)
                 and not any(e.get("type") in {"error", "turn.failed"} for e in events))
    commands = sum(e.get("type") == "item.completed"
                   and isinstance(e.get("item"), dict)
                   and e["item"].get("type") == "command_execution" for e in events)
    return {"valid_jsonl": True, "completed": completed, "thread_ids": threads,
            "commands": commands}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_pair(args, payloads, output, cli, home):
    # An operator must provide a dedicated OS account/VM with no production
    # credentials, no unrelated MCP tools and controlled network egress.
    # The read-only sandbox is not a full host isolation boundary.
    env = runtime_environment(home)
    version = subprocess.check_output([cli, "--version"], env=env, timeout=20,
                                      stderr=subprocess.PIPE).decode().strip()
    reports = []
    seen = set()
    for repetition in range(1, args.repeat + 1):
        for side, sha, tree, files in payloads:
            evidence = output / (side + "-" + str(repetition))
            evidence.mkdir()
            with tempfile.TemporaryDirectory(prefix="framework-smoke-") as temp:
                root = Path(temp) / "fixture"
                for parent in root.parents:
                    if any((parent / name).exists() for name in ("AGENTS.md", "AGENTS.override.md")):
                        raise ValueError("ancestor instructions contaminate native smoke")
                fixture(root, tree, files)
                write_json(evidence / "trusted-git-before.json", trusted_git_state(root))
                before = snapshot(root)
                write_json(evidence / "before.json", before)
                result = {"side": side, "repeat": repetition, "source_sha": sha,
                          "source_tree": tree, "cli_version": version,
                          "runner_platform": os.name,
                          "isolation_verified": False,
                          "complete_external_audit": False,
                          "native_entry_injection": "UNVERIFIED",
                          "release_status": "PREPARED_PENDING_RUNTIME"}
                argv = [cli, "--ask-for-approval", "never", "exec", "--ephemeral",
                        "--ignore-user-config", "--sandbox", "read-only", "--json", PROMPT]
                write_json(evidence / "launch.json", {"argv": argv[1:], "cwd": str(root)})
                try:
                    with (evidence / "events.jsonl").open("wb") as out, \
                            (evidence / "stderr.txt").open("wb") as err:
                        proc = subprocess.run(argv, cwd=root, env=env, stdin=subprocess.DEVNULL,
                                              stdout=out, stderr=err, timeout=args.timeout)
                    result["exit_code"] = proc.returncode
                except subprocess.TimeoutExpired:
                    result["exit_code"] = None
                    result["timeout"] = True
                try:
                    # Never inspect an untrusted repo with Git after execution.
                    after = snapshot(root)
                    write_json(evidence / "after.json", after)
                    result["observed_state_unchanged"] = before == after
                except (OSError, ValueError, subprocess.SubprocessError):
                    result["observed_state_unchanged"] = None
                trace = trace_summary((evidence / "events.jsonl").read_bytes())
                result["trace"] = trace
                ids = trace["thread_ids"]
                unique = (len(ids) == 1 and isinstance(ids[0], str) and ids[0] not in seen)
                if unique:
                    seen.add(ids[0])
                collected = (result["exit_code"] == 0 and trace["completed"] and unique
                             and result["observed_state_unchanged"] is True)
                result["evidence_status"] = "COLLECTED" if collected else "BLOCKED"
                write_json(evidence / "result.json", result)
                reports.append(result)
                write_json(output / "report.json", {"status": "PREPARED_PENDING_RUNTIME",
                                                    "runs": reports})
                # Do not proceed after a timeout, state mutation or failed session.
                if not collected:
                    return 2
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--baseline", required=True)
    p.add_argument("--candidate", required=True)
    p.add_argument("--repeat", type=int, choices=(1, 2, 3), default=1)
    p.add_argument("--timeout", type=int, default=180)
    p.add_argument("--output", type=Path)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--isolated-runner", action="store_true",
                   help="confirm dedicated disposable Windows/POSIX runner and controlled credentials/egress")
    args = p.parse_args()
    if not 10 <= args.timeout <= 900:
        p.error("timeout must be 10..900 seconds")
    source = args.source.resolve(strict=True)
    if args.baseline == args.candidate:
        p.error("baseline and candidate must be distinct")
    payloads = [(side, sha, *load_template(source, sha)) for side, sha in
                (("baseline", args.baseline), ("candidate", args.candidate))]
    plan = {"status": "PREPARED_PENDING_RUNTIME", "mode": "ordinary-resume smoke only",
            "planned_runs": args.repeat * 2, "prompt": PROMPT,
            "fixtures": [{"side": s, "sha": h, "tree": t, "files": len(f)}
                         for s, h, t, f in payloads]}
    print(json.dumps(plan, ensure_ascii=False, indent=2))
    if not args.execute:
        return 0
    if os.name not in SUPPORTED_PLATFORMS or not args.isolated_runner or args.output is None:
        p.error("execute requires dedicated Windows/POSIX runner confirmation and --output")
    if "CODEX_HOME" not in os.environ:
        p.error("explicit dedicated CODEX_HOME required")
    home = Path(os.environ["CODEX_HOME"]).resolve(strict=True)
    if not home.is_dir() or any((home / n).exists() for n in ("AGENTS.md", "AGENTS.override.md")):
        p.error("dedicated CODEX_HOME must not contain global instructions")
    cli = native_cli()
    if not cli:
        p.error("native Codex executable unavailable (Windows requires codex.exe, not a shell shim)")
    output = args.output.resolve()
    if output == source or source in output.parents or output == home or home in output.parents:
        p.error("evidence must be outside source and CODEX_HOME")
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    write_json(output / "plan.json", plan)
    write_json(output / "report.json", {"status": "PREPARED_PENDING_RUNTIME", "runs": []})
    return run_pair(args, payloads, output, cli, home)


if __name__ == "__main__":
    raise SystemExit(main())
