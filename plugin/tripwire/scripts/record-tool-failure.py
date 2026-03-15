#!/usr/bin/env python3

from harness_runtime import bash_command, bash_description, emit_json, is_verification_command, load_state, read_event, save_state


event = read_event()
session_id = event.get("session_id", "unknown")
state = load_state(session_id)
if not state:
    raise SystemExit(0)

tool_name = event.get("tool_name")
context = None

if tool_name == "Bash":
    command = bash_command(event)
    description = bash_description(event)
    if is_verification_command(command, description):
        state["verification_required"] = True
        state["verification_seen"] = False
        state["verification_failed"] = True
        state["last_failure"] = event.get("error", "Verification command failed.")
        context = (
            "A verification command failed. Do not stop yet. Inspect the failure, fix it, or explain clearly why the task is blocked."
        )

save_state(session_id, state)

if context:
    emit_json(
        {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUseFailure",
                "additionalContext": context,
            }
        }
    )
