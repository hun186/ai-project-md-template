"""Native Codex capability preflight; never starts a model or approves a release."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

if __package__:
    from . import runtime_smoke as smoke
else:
    import runtime_smoke as smoke

# Match the exact flags used by the existing smoke collector. Help is only a
# capability hint; it cannot establish model access or enforced sandboxing.
ROOT_FLAGS = ("--ask-for-approval",)
EXEC_FLAGS = ("--ephemeral", "--ignore-user-config", "--sandbox", "--json")
PROBES = {"version": ("--version",), "root_help": ("--help",),
          "exec_help": ("exec", "--help"), "mcp_help": ("mcp", "--help")}
VERSION = re.compile(r"codex(?:-cli)?\s+([0-9][A-Za-z0-9.+-]{0,79})")


def has_flag(text, flag):
    return re.search(r"(?<![\w-])" + re.escape(flag) + r"(?![\w-])", text) is not None


def run_help(cli, args, cwd, env):
    # Trusted operator-installed executable only. No authentication or model call.
    result = subprocess.run([cli, *args], cwd=cwd, env=env,
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=10, check=False)
    if result.returncode != 0 or len(result.stdout) > 1024 * 1024:
        raise ValueError("native help command failed or exceeded limit")
    return result.stdout.decode("utf-8", errors="replace")


def inspect(probe=False):
    report = {"scope": "native_cli_preflight_only",
              "release_status": "PREPARED_PENDING_RUNTIME",
              "runtime_qualifying_runs": 0, "platform": os.name,
              "cli_present": False, "cli_version": None, "help_probed": False,
              "required_flags": {}, "mcp_command_advertised": None,
              "native_model_access": "UNVERIFIED",
              "native_entry_injection": "UNVERIFIED",
              "mcp_native_negotiation": "UNVERIFIED",
              "os_isolation": "UNVERIFIED",
              "egress_enforcement": "UNVERIFIED",
              "complete_external_audit": "UNVERIFIED",
              "status": "BLOCKED", "blockers": []}
    cli = smoke.native_cli()
    report["cli_present"] = bool(cli)
    if os.name not in smoke.SUPPORTED_PLATFORMS:
        report["blockers"].append("unsupported smoke runner platform")
    if not cli:
        report["blockers"].append("native Codex CLI not found")
        return report
    if not probe:
        report["blockers"].append("native help capability not probed; use --probe")
        return report
    # A fresh home/cwd avoids inspecting actual account auth, project config,
    # global instructions, or inherited API keys. Keep only platform essentials.
    allowed = {"PATH", "LANG", "LC_ALL", "LC_CTYPE", "SYSTEMROOT", "WINDIR",
               "SYSTEMDRIVE", "COMSPEC", "PATHEXT", "TEMP", "TMP", "TMPDIR"}
    env = {k: v for k, v in os.environ.items() if k.upper() in allowed}
    try:
        with tempfile.TemporaryDirectory(prefix="codex-preflight-") as temp:
            root = Path(temp)
            home = root / "home"
            home.mkdir()
            codex_home = home / ".codex"
            codex_home.mkdir()
            env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(codex_home))
            if os.name == "nt":
                for key, name in (("APPDATA", "Roaming"), ("LOCALAPPDATA", "Local")):
                    directory = home / "AppData" / name
                    directory.mkdir(parents=True)
                    env[key] = str(directory)
            outputs = {name: run_help(str(Path(cli).resolve()), args, root, env)
                       for name, args in PROBES.items()}
    except (OSError, ValueError, subprocess.SubprocessError):
        report["blockers"].append("native version/help probe failed")
        return report
    report["help_probed"] = True
    match = VERSION.search(outputs["version"])
    report["cli_version"] = match.group(1) if match else None
    # Some global options appear only on root help, others on exec help.
    flags = {f: has_flag(outputs["root_help"], f) or has_flag(outputs["exec_help"], f)
             for f in ROOT_FLAGS}
    flags.update({f: has_flag(outputs["exec_help"], f) for f in EXEC_FLAGS})
    report["required_flags"] = flags
    report["mcp_command_advertised"] = bool(re.search(r"\b(?:add|list)\b", outputs["mcp_help"]))
    if not report["cli_version"] or not all(flags.values()):
        report["blockers"].append("version or required smoke flags unverified")
    if not report["mcp_command_advertised"]:
        report["blockers"].append("native MCP command not verified")
    if not report["blockers"]:
        report["status"] = "CLI_CAPABILITIES_OBSERVED"
    # Never turn help output into execution approval. No readiness claim.
    report["blockers"].extend(["dedicated runner isolation and egress not verified",
                               "native model access, entry trace and MCP negotiation not verified",
                               "Phase 1 fixture/authorization fidelity and audit incomplete"])
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--probe", action="store_true",
                   help="execute version/help only on trusted installed Codex; no model")
    args = p.parse_args()
    report = inspect(args.probe)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "CLI_CAPABILITIES_OBSERVED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
