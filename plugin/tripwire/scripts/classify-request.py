#!/usr/bin/env python3

from harness_runtime import SPEC_MARKER, classify_prompt, emit_json, read_event, save_state


event = read_event()
session_id = event.get("session_id", "unknown")
prompt = event.get("prompt", "")

classification = classify_prompt(prompt)

state = {
    "session_id": session_id,
    "cwd": event.get("cwd", ""),
    "prompt": prompt,
    "normalized_prompt": classification.get("normalized_prompt", prompt),
    "mode": classification["mode"],
    "reasons": classification["reasons"],
    "risk_hits": classification["risk_hits"],
    "ambiguous_hits": classification["ambiguous_hits"],
    "direct_hits": classification["direct_hits"],
    "touched_files": [],
    "mutation_seen": False,
    "verification_required": False,
    "verification_seen": False,
    "verification_failed": False,
    "verification_commands": [],
    "spec_ready": False,
}
save_state(session_id, state)

if classification["mode"] == "direct_execute":
    context = (
        "Agent harness classification: direct_execute. Treat this as a one-file, low-risk path only. "
        "Keep the diff local. If scope expands beyond one file, or you discover auth, deploy, "
        "permission, or ambiguous requirements, stop and promote the task to a brief WorkSpec before mutating further. "
        "If you change code, run targeted verification before stopping."
    )
else:
    context = (
        "Agent harness classification: spec_first required. Before mutating files or running high-impact shell commands, "
        "write a brief WorkSpec with Clarified Goal, Constraints, Acceptance Criteria, and Execution Path. "
        f"The explicit line {SPEC_MARKER} is accepted as a fallback marker, but the structured WorkSpec headings are preferred. "
        "Use tripwire:specifier if the scope or acceptance criteria need clarification. "
        "Do not treat the task as complete without verification evidence."
    )

emit_json(
    {
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": context,
        }
    }
)
