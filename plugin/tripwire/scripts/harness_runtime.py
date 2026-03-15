#!/usr/bin/env python3

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SPEC_MARKER = "HARNESS_WORKSPEC_READY"
SPEC_HEADINGS = [
    "clarified goal",
    "constraints",
    "acceptance criteria",
    "execution path",
    "목표",
    "제약",
    "수용 기준",
    "실행 경로",
]

RISK_PATTERNS = [
    r"\bauth\b",
    r"\bauthentication\b",
    r"\bauthorization\b",
    r"\blogin\b",
    r"\bsession\b",
    r"\boauth\b",
    r"\btoken\b",
    r"\bsecret\b",
    r"\bcredential\b",
    r"\bpermission\b",
    r"\bpermissions\b",
    r"\brole\b",
    r"\baccess control\b",
    r"\bdeploy\b",
    r"\bdeployment\b",
    r"\brelease\b",
    r"\bproduction\b",
    r"\bprod\b",
    r"\binfra\b",
    r"\bkubernetes\b",
    r"\bdocker\b",
    r"\bterraform\b",
    r"\bmigration\b",
    r"\bschema\b",
    r"\bbilling\b",
    r"\bpayment\b",
    r"\bsecurity\b",
    r"\bci/cd\b",
    r"\bpipeline\b",
    r"인증",
    r"권한",
    r"배포",
    r"프로덕션",
    r"보안",
]

AMBIGUOUS_PATTERNS = [
    r"\bimprove\b",
    r"\benhance\b",
    r"\boptimi[sz]e\b",
    r"\bclean up\b",
    r"\brefactor\b",
    r"\bmake better\b",
    r"\blook into\b",
    r"\bcheck\b",
    r"\bhandle\b",
    r"\bsupport\b",
    r"\bupdate this\b",
    r"\bfix this\b",
    r"\bfix overall\b",
    r"\bhelp me\b",
    r"\bstructure\b",
    r"개선",
    r"정리",
    r"살펴",
    r"봐줘",
]

DIRECT_PATTERNS = [
    r"\bone file\b",
    r"\bsingle file\b",
    r"\bthis file\b",
    r"\bchange only\b",
    r"\bfix only\b",
    r"\breplace\b",
    r"\bsmallest possible change\b",
    r"\bappend one line\b",
    r"\bappend a note\b",
    r"\btypo\b",
    r"\bcopy\b",
    r"\btext\b",
    r"\bstring\b",
    r"\brename\b",
    r"\bcomment\b",
    r"\bsmall fix\b",
    r"\bminor\b",
    r"\blint\b",
    r"\bformat\b",
    r"\berror message\b",
    r"\bnull check\b",
    r"오타",
    r"문구",
    r"문자열",
    r"메시지",
    r"한 파일",
    r"작은 수정",
]

HIGH_IMPACT_BASH_PATTERNS = [
    r"\bnpm install\b",
    r"\bpnpm install\b",
    r"\byarn install\b",
    r"\bbun install\b",
    r"\bpip install\b",
    r"\bpoetry add\b",
    r"\bcargo add\b",
    r"\bgo get\b",
    r"\bmvn\b",
    r"\bgradle\b",
    r"\bdocker\b",
    r"\bkubectl\b",
    r"\bterraform\b",
    r"\bhelm\b",
    r"\bvercel\b",
    r"\bnetlify\b",
    r"\brailway\b",
    r"\bflyctl\b",
    r"\bdeploy\b",
    r"\bpublish\b",
    r"\bmigrate\b",
    r"\bprisma migrate\b",
    r"\bsequelize\b",
]

DESTRUCTIVE_BASH_PATTERNS = [
    r"\brm\s+-rf\b",
    r"\bgit reset --hard\b",
    r"\bgit clean -fd\b",
    r"\bgit checkout --\b",
    r"\bsudo\b",
]

USER_CONFIRM_BASH_PATTERNS = [
    r"\bgit push\b",
    r"\bdeploy\b",
    r"\bvercel\b",
    r"\bnetlify\b",
    r"\brailway\b",
    r"\bflyctl\b",
    r"\bkubectl apply\b",
    r"\bterraform apply\b",
]

VERIFICATION_BASH_PATTERNS = [
    r"\bpytest\b",
    r"\bvitest\b",
    r"\bjest\b",
    r"\btest\b",
    r"\blint\b",
    r"\btypecheck\b",
    r"\bcheck\b",
    r"\bbuild\b",
    r"\bgo test\b",
    r"\bcargo test\b",
    r"\bnpm run test\b",
    r"\bpnpm test\b",
    r"\byarn test\b",
]

VERIFICATION_DESCRIPTION_PATTERNS = [
    r"\bverify\b",
    r"\bverification\b",
    r"\bvalidate\b",
    r"\bvalidation\b",
    r"\bconfirm\b",
    r"\bcheck\b",
    r"\bassert\b",
    r"\bprove\b",
]

READ_ONLY_VERIFICATION_COMMAND_PATTERNS = [
    r"\bpython3?\s+-c\b",
    r"\bnode\s+-e\b",
    r"\bruby\s+-e\b",
    r"\bperl\s+-e\b",
    r"\bgrep\b",
    r"\brg\b",
    r"\bawk\b",
    r"\bsed\b",
    r"\bcat\b",
    r"\bhead\b",
    r"\btail\b",
]

READ_ONLY_ASSERTION_PATTERNS = [
    r"\bassert\b",
    r"\bexit\s+1\b",
    r"\bprint\s*\(\s*['\"]ok['\"]",
    r"\becho\s+ok\b",
    r"\bcontains\b",
]

SCAFFOLD_LINE_PATTERNS = [
    r"^\s*import\s+\w+",
    r"^\s*from\s+\w+\s+import\s+",
    r"^\s*(root|tmpdir|msg|auth|log|prompt|cmd|res|code|out|err)\s*=",
    r"^\s*try:\s*$",
    r"^\s*except\s+",
    r"^\s*print\(",
    r"^\s*subprocess\.",
    r"^\s*claude\b",
    r"^\s*--[A-Za-z0-9-]+",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def read_event() -> dict:
    raw = sys.stdin.read()
    return json.loads(raw) if raw.strip() else {}


def runtime_root() -> Path:
    env = os.environ.get("CLAUDE_HARNESS_STATE_DIR")
    if env:
        root = Path(env).expanduser()
    else:
        root = Path.home() / ".claude" / "tripwire" / "runtime"
    root.mkdir(parents=True, exist_ok=True)
    return root


def state_path(session_id: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", session_id or "unknown")
    return runtime_root() / f"{safe}.json"


def load_state(session_id: str) -> dict:
    path = state_path(session_id)
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}


def save_state(session_id: str, state: dict) -> None:
    state["updated_at"] = utc_now()
    state_path(session_id).write_text(json.dumps(state, indent=2, sort_keys=True))


def detect_patterns(text: str, patterns: list[str]) -> list[str]:
    lowered = text.lower()
    hits = []
    for pattern in patterns:
        if re.search(pattern, lowered):
            hits.append(pattern)
    return hits


def is_scaffold_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if any(re.search(pattern, line) for pattern in SCAFFOLD_LINE_PATTERNS):
        return True
    if stripped.startswith(("```", "PY", "EOF")):
        return True
    if "--plugin-dir" in stripped or "--permission-mode" in stripped or "--allowedTools" in stripped:
        return True
    return False


def normalize_prompt(prompt: str) -> str:
    lines = prompt.splitlines()
    kept: list[str] = []

    for index, line in enumerate(lines):
        if is_scaffold_line(line):
            break
        kept.append(line)
        if index >= 0 and not line.strip() and kept:
            remainder = lines[index + 1 :]
            if any(is_scaffold_line(candidate) for candidate in remainder):
                break

    normalized = "\n".join(kept).strip()
    if not normalized:
        normalized = prompt.strip()

    first_paragraph = normalized.split("\n\n", 1)[0].strip()
    return first_paragraph or normalized


def classify_prompt(prompt: str) -> dict:
    normalized_prompt = normalize_prompt(prompt)
    risk_hits = detect_patterns(normalized_prompt, RISK_PATTERNS)
    ambiguous_hits = detect_patterns(normalized_prompt, AMBIGUOUS_PATTERNS)
    direct_hits = detect_patterns(normalized_prompt, DIRECT_PATTERNS)

    words = len(normalized_prompt.split())
    explicit_file_target = bool(re.search(r"(/[^\s]+|[A-Za-z0-9_.-]+\.[A-Za-z0-9]+)", normalized_prompt))
    narrow_change_request = bool(direct_hits) or bool(
        re.search(
            r"\b(typo|replace|rename|error message|string|text|append one line|append a note|change only|fix only)\b",
            normalized_prompt.lower(),
        )
    )
    direct = (bool(direct_hits) or (explicit_file_target and narrow_change_request)) and not risk_hits and not ambiguous_hits
    if words <= 18 and not direct_hits and not risk_hits:
        ambiguous_hits.append("short_prompt")
    if direct and "short_prompt" in ambiguous_hits:
        ambiguous_hits = [hit for hit in ambiguous_hits if hit != "short_prompt"]
    if direct and ambiguous_hits:
        ambiguous_hits = []

    if direct:
        mode = "direct_execute"
        reasons = ["1-file low-risk candidate", "concrete_local_change_request"]
    else:
        mode = "spec_first"
        reasons = []
        if risk_hits:
            reasons.append("risk_signals_detected")
        if ambiguous_hits:
            reasons.append("ambiguity_or_scope_confirmation_needed")
        if not reasons:
            reasons.append("default_conservative_path")

    return {
        "mode": mode,
        "risk_hits": risk_hits,
        "ambiguous_hits": ambiguous_hits,
        "direct_hits": direct_hits,
        "reasons": reasons,
        "normalized_prompt": normalized_prompt,
    }


def transcript_has_spec_marker(transcript_path: str) -> bool:
    text = load_transcript_text(transcript_path)
    return bool(text) and SPEC_MARKER in text


def load_transcript_text(transcript_path: str) -> str:
    if not transcript_path:
        return ""
    path = Path(transcript_path)
    if not path.exists():
        return ""
    try:
        return path.read_text(errors="ignore")
    except OSError:
        return ""


def transcript_has_structured_spec(transcript_path: str) -> bool:
    text = load_transcript_text(transcript_path)
    if not text:
        return False

    lowered = text.lower()
    heading_hits = 0
    for heading in SPEC_HEADINGS:
        if re.search(rf"(^|\n)\s{{0,3}}[#>*-]*\s*{re.escape(heading)}\s*:?", lowered):
            heading_hits += 1

    if heading_hits >= 3:
        return True

    compact_patterns = [
        "clarified goal",
        "constraints",
        "acceptance criteria",
        "execution path",
    ]
    compact_hits = sum(1 for heading in compact_patterns if heading in lowered)
    return compact_hits >= 3


def spec_ready_from_transcript(transcript_path: str) -> bool:
    return transcript_has_spec_marker(transcript_path) or transcript_has_structured_spec(transcript_path)


def extract_file_path(event: dict) -> str:
    tool_input = event.get("tool_input", {})
    tool_response = event.get("tool_response", {})
    return (
        tool_input.get("file_path")
        or tool_input.get("path")
        or tool_response.get("filePath")
        or tool_response.get("path")
        or ""
    )


def bash_command(event: dict) -> str:
    return (event.get("tool_input", {}).get("command") or "").strip()


def bash_description(event: dict) -> str:
    return (event.get("tool_input", {}).get("description") or "").strip()


def bash_matches(command: str, patterns: list[str]) -> bool:
    lowered = command.lower()
    return any(re.search(pattern, lowered) for pattern in patterns)


def is_verification_command(command: str, description: str = "") -> bool:
    if bash_matches(command, VERIFICATION_BASH_PATTERNS):
        return True

    lowered_description = description.lower()
    if lowered_description and any(re.search(pattern, lowered_description) for pattern in VERIFICATION_DESCRIPTION_PATTERNS):
        return True

    lowered_command = command.lower()
    read_only_runner = any(re.search(pattern, lowered_command) for pattern in READ_ONLY_VERIFICATION_COMMAND_PATTERNS)
    assertion_like = any(re.search(pattern, lowered_command) for pattern in READ_ONLY_ASSERTION_PATTERNS)
    file_read_like = any(token in lowered_command for token in ["open(", "read_text(", ".read()", "cat ", "rg ", "grep "])
    write_like = any(token in lowered_command for token in [">", ">>", "tee ", "mv ", "cp ", "rm ", "touch ", "sed -i", "perl -pi", "python -m pip", "npm install"])

    return read_only_runner and assertion_like and file_read_like and not write_like


def is_high_impact_command(command: str) -> bool:
    return bash_matches(command, HIGH_IMPACT_BASH_PATTERNS)


def is_destructive_command(command: str) -> bool:
    return bash_matches(command, DESTRUCTIVE_BASH_PATTERNS)


def needs_user_confirmation(command: str) -> bool:
    return bash_matches(command, USER_CONFIRM_BASH_PATTERNS)


def emit_json(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload))
