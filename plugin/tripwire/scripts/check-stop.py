#!/usr/bin/env python3

from harness_runtime import load_state, read_event, save_state, spec_ready_from_transcript


event = read_event()
session_id = event.get("session_id", "unknown")
state = load_state(session_id)
if not state:
    raise SystemExit(0)

spec_ready = spec_ready_from_transcript(event.get("transcript_path", "")) or state.get("spec_ready", False)
touched_files = list(dict.fromkeys(state.get("touched_files", [])))
reasons = []

if state.get("mode") == "spec_first" and state.get("mutation_seen") and not spec_ready:
    reasons.append("spec-first work mutated the workspace before a brief WorkSpec was present in the transcript")

if state.get("verification_failed"):
    reasons.append("a recorded verification command failed")

if state.get("verification_required") and state.get("mutation_seen") and not state.get("verification_seen"):
    reasons.append("workspace changes were made without successful verification evidence")

if state.get("mode") == "direct_execute" and len(touched_files) > 1:
    reasons.append("the direct-execute path expanded beyond one local file")

if reasons:
    if event.get("stop_hook_active") and state.get("last_stop_reasons") == reasons:
        raise SystemExit(0)
    state["last_stop_reasons"] = reasons
    save_state(session_id, state)
    bullet_list = "\n".join(f"- {reason}" for reason in reasons)
    print(
        "{"
        f"\"decision\": \"block\", "
        f"\"reason\": \"Agent harness blocked stop because:\\n{bullet_list}\\nContinue working, or promote the task to a brief WorkSpec if the scope has expanded.\""
        "}"
    )
else:
    state["last_stop_reasons"] = []
    save_state(session_id, state)
