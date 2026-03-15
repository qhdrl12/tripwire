#!/usr/bin/env python3

from harness_runtime import (
    bash_command,
    bash_description,
    emit_json,
    extract_file_path,
    is_high_impact_command,
    is_verification_command,
    load_state,
    read_event,
    save_state,
)


event = read_event()
session_id = event.get("session_id", "unknown")
state = load_state(session_id)
if not state:
    raise SystemExit(0)

tool_name = event.get("tool_name")
context = None

if tool_name in {"Write", "Edit"}:
    file_path = extract_file_path(event)
    touched = state.get("touched_files", [])
    if file_path and file_path not in touched:
        touched.append(file_path)
    state["touched_files"] = touched
    state["mutation_seen"] = True
    state["verification_required"] = True
    if len(touched) == 1:
        context = (
            "Agent harness recorded a local file mutation. Keep the scope tight, and run targeted verification before stopping."
        )

elif tool_name == "Bash":
    command = bash_command(event)
    description = bash_description(event)
    if is_verification_command(command, description):
        state["verification_required"] = True
        state["verification_seen"] = True
        state["verification_failed"] = False
        commands = state.get("verification_commands", [])
        record = description or command
        if record not in commands:
            commands.append(record)
        state["verification_commands"] = commands
        context = "Agent harness recorded successful verification evidence for this session."
    elif is_high_impact_command(command):
        state["mutation_seen"] = True
        state["verification_required"] = True
        if state.get("mode") == "direct_execute":
            context = (
                "A high-impact shell command ran during a direct-execute path. If the task expands further, promote it to a brief WorkSpec."
            )

save_state(session_id, state)

if context:
    emit_json(
        {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": context,
            }
        }
    )
