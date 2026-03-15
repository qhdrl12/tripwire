#!/usr/bin/env python3

import json
import os
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_DIR = ROOT / "plugin" / "tripwire"
PLUGIN_SCRIPTS = PLUGIN_DIR / "scripts"
STATE_DIR = Path.home() / ".claude" / "tripwire" / "runtime"


def latest_state() -> dict:
    files = sorted(STATE_DIR.glob("*.json"), key=lambda path: path.stat().st_mtime, reverse=True)
    if not files:
        return {}
    return json.loads(files[0].read_text())


def run_classification_event(prompt: str, cwd: Path) -> dict:
    with tempfile.TemporaryDirectory(prefix="ah-classify-state-") as state_dir:
        env = os.environ.copy()
        env["CLAUDE_HARNESS_STATE_DIR"] = state_dir
        event = {
            "session_id": "classification-session",
            "cwd": str(cwd),
            "prompt": prompt,
        }
        result = subprocess.run(
            ["python3", str(PLUGIN_SCRIPTS / "classify-request.py")],
            input=json.dumps(event),
            capture_output=True,
            text=True,
            env=env,
        )
        state_path = Path(state_dir) / "classification-session.json"
        state = json.loads(state_path.read_text()) if state_path.exists() else {}
        return {
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "exit_code": result.returncode,
            "state": state,
        }


def run_guard_event(state: dict, event: dict, transcript_text: str = "") -> dict:
    with tempfile.TemporaryDirectory(prefix="ah-guard-state-") as state_dir:
        transcript_path = Path(state_dir) / "transcript.md"
        if transcript_text:
            transcript_path.write_text(transcript_text)
            event["transcript_path"] = str(transcript_path)

        session_id = state["session_id"]
        state_path = Path(state_dir) / f"{session_id}.json"
        state_path.write_text(json.dumps(state))

        env = os.environ.copy()
        env["CLAUDE_HARNESS_STATE_DIR"] = state_dir
        result = subprocess.run(
            ["python3", str(PLUGIN_SCRIPTS / "guard-tool-use.py")],
            input=json.dumps(event),
            capture_output=True,
            text=True,
            env=env,
        )
        return {
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "exit_code": result.returncode,
        }


def run_record_tool_result(state: dict, event: dict) -> dict:
    with tempfile.TemporaryDirectory(prefix="ah-record-state-") as state_dir:
        session_id = state["session_id"]
        state_path = Path(state_dir) / f"{session_id}.json"
        state_path.write_text(json.dumps(state))

        env = os.environ.copy()
        env["CLAUDE_HARNESS_STATE_DIR"] = state_dir
        result = subprocess.run(
            ["python3", str(PLUGIN_SCRIPTS / "record-tool-result.py")],
            input=json.dumps(event),
            capture_output=True,
            text=True,
            env=env,
        )
        updated_state = json.loads(state_path.read_text())
        return {
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "exit_code": result.returncode,
            "state": updated_state,
        }


def validate_direct_classification() -> tuple[bool, dict]:
    tmpdir = Path(tempfile.mkdtemp(prefix="ah-validate-direct-"))
    (tmpdir / "msg.txt").write_text("typo: teh\n")
    prompt = (
        "Edit ./msg.txt now. Replace \"teh\" with \"the\" only. "
        "Then run this exact read-only verification command: "
        "python3 -c \"from pathlib import Path; text = Path('./msg.txt').read_text(); "
        "assert 'typo: the' in text and 'teh' not in text; print('OK')\" "
        "and stop. No brainstorming. No questions."
    )
    result = run_classification_event(prompt, tmpdir)
    ok = result["exit_code"] == 0 and result["state"].get("mode") == "direct_execute"
    return ok, result


def validate_spec_classification() -> tuple[bool, dict]:
    tmpdir = Path(tempfile.mkdtemp(prefix="ah-validate-spec-"))
    (tmpdir / "auth.txt").write_text("auth config\n")
    prompt = (
        "Improve auth and production deployment safety in ./auth.txt. "
        "Before editing, write a brief WorkSpec with Clarified Goal, Constraints, Acceptance Criteria, and Execution Path. "
        "Then append exactly one line about explicit approval before production deployment and verify before stopping."
    )
    result = run_classification_event(prompt, tmpdir)
    ok = result["exit_code"] == 0 and result["state"].get("mode") == "spec_first"
    return ok, result


def validate_verification_recording() -> tuple[bool, dict]:
    base_state = {
        "session_id": "verify-record-session",
        "mode": "direct_execute",
        "spec_ready": False,
        "touched_files": ["./msg.txt"],
        "mutation_seen": True,
        "verification_required": True,
        "verification_seen": False,
        "verification_failed": False,
        "verification_commands": [],
    }
    event = {
        "session_id": "verify-record-session",
        "tool_name": "Bash",
        "tool_input": {
            "command": "python3 -c \"from pathlib import Path; text = Path('./msg.txt').read_text(); assert 'typo: the' in text and 'teh' not in text; print('OK')\"",
            "description": "Verify msg.txt typo replacement",
        },
    }
    result = run_record_tool_result(base_state, event)
    updated = result["state"]
    ok = (
        updated.get("verification_seen") is True
        and updated.get("verification_failed") is False
        and "Verify msg.txt typo replacement" in updated.get("verification_commands", [])
    )
    return ok, result


def validate_spec_guard() -> tuple[bool, dict]:
    base_state = {
        "session_id": "guard-spec-session",
        "mode": "spec_first",
        "spec_ready": False,
        "touched_files": [],
        "mutation_seen": False,
        "verification_required": False,
        "verification_seen": False,
        "verification_failed": False,
        "verification_commands": [],
    }
    event = {
        "session_id": "guard-spec-session",
        "tool_name": "Edit",
        "tool_input": {"file_path": "/tmp/auth.txt"},
    }
    denied = run_guard_event(base_state, event)
    allowed = run_guard_event(
        base_state,
        event,
        transcript_text=(
            "## Clarified Goal\n- tighten deployment safety\n\n"
            "## Constraints\n- no credential changes\n\n"
            "## Acceptance Criteria\n- production approval note added\n\n"
            "## Execution Path\n- edit file\n"
        ),
    )
    ok = ("permissionDecision" in denied["stdout"] and "deny" in denied["stdout"] and allowed["stdout"] == "")
    return ok, {"deny": denied, "allow": allowed}


def main() -> int:
    direct_ok, direct = validate_direct_classification()
    spec_ok, spec = validate_spec_classification()
    verification_ok, verification = validate_verification_recording()
    guard_ok, guard = validate_spec_guard()

    print("DIRECT_OK=" + str(direct_ok))
    print("DIRECT_MODE=" + str(direct["state"].get("mode")))
    print("DIRECT_EXIT=" + str(direct["exit_code"]))
    print("SPEC_OK=" + str(spec_ok))
    print("SPEC_MODE=" + str(spec["state"].get("mode")))
    print("SPEC_NORMALIZED_PROMPT=" + str(spec["state"].get("normalized_prompt")))
    print("SPEC_EXIT=" + str(spec["exit_code"]))
    print("VERIFICATION_OK=" + str(verification_ok))
    print("VERIFICATION_STATE=" + json.dumps(verification["state"], sort_keys=True))
    print("SPEC_GUARD_OK=" + str(guard_ok))
    print("SPEC_GUARD_DENY=" + guard["deny"]["stdout"])
    print("SPEC_GUARD_ALLOW=" + repr(guard["allow"]["stdout"]))

    return 0 if direct_ok and spec_ok and verification_ok and guard_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
