#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SOURCE_DIR="${TRIPWIRE_REFERENCE_SOURCE:-${AGENT_HARNESS_REFERENCE_SOURCE:-${HOME}/.claude/projects/hybrid-agent-harness-design}}"
TARGET_DIR="${SKILL_DIR}/assets/reference/hybrid-agent-harness-design"

if [ ! -d "${SOURCE_DIR}" ]; then
  echo "Canonical reference source not found: ${SOURCE_DIR}" >&2
  exit 1
fi

install -d "$(dirname "${TARGET_DIR}")"
rsync -a --delete --exclude '.git/' "${SOURCE_DIR}/" "${TARGET_DIR}/"

echo "Synced embedded reference pack from: ${SOURCE_DIR}"
echo "Embedded reference pack target: ${TARGET_DIR}"
