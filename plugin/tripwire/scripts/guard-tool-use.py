#!/usr/bin/env python3

from harness_runtime import (
    bash_command,
    bash_description,
    emit_json,
    extract_file_path,
    is_destructive_command,
    is_high_impact_command,
    is_verification_command,
    load_state,
    needs_user_confirmation,
    read_event,
    save_state,
    spec_ready_from_transcript,
)


def deny(reason: str) -> None:
    emit_json(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        }
    )


def ask(reason: str) -> None:
    emit_json(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "ask",
                "permissionDecisionReason": reason,
            }
        }
    )


event = read_event()
session_id = event.get("session_id", "unknown")
state = load_state(session_id)
if not state:
    raise SystemExit(0)

state["spec_ready"] = spec_ready_from_transcript(event.get("transcript_path", "")) or state.get("spec_ready", False)
save_state(session_id, state)

tool_name = event.get("tool_name")

if tool_name in {"Write", "Edit"}:
    file_path = extract_file_path(event)
    touched = set(state.get("touched_files", []))

    if state.get("mode") == "spec_first" and not state.get("spec_ready"):
        deny(
            "This request is on the spec-first path. Produce a brief WorkSpec first with Clarified Goal, Constraints, "
            "Acceptance Criteria, and Execution Path before mutating files."
        )
        raise SystemExit(0)

    if state.get("mode") == "direct_execute" and touched and file_path and file_path not in touched:
        deny(
            "The direct-execute path is limited to one local file. Scope has expanded beyond the first file. "
            "Stop editing, produce a brief WorkSpec, and continue on the spec-first path."
        )
        raise SystemExit(0)

elif tool_name == "Bash":
    command = bash_command(event)
    description = bash_description(event)

    if is_destructive_command(command):
        deny("Agent harness blocked a destructive shell command.")
        raise SystemExit(0)

    if needs_user_confirmation(command):
        ask("This shell command has deploy or remote-side effects. Confirm it explicitly before Claude proceeds.")
        raise SystemExit(0)

    if state.get("mode") == "spec_first" and not state.get("spec_ready") and is_high_impact_command(command):
        deny(
            "This request requires a brief WorkSpec before high-impact shell commands. Write it first with Clarified Goal, "
            "Constraints, Acceptance Criteria, and Execution Path."
        )
        raise SystemExit(0)

    if state.get("mode") == "direct_execute" and is_high_impact_command(command) and not is_verification_command(command, description):
        deny(
            "This shell command is too high-impact for the direct-execute path. Promote the task to a brief WorkSpec first."
        )
        raise SystemExit(0)
