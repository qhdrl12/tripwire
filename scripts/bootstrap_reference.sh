#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SOURCE_DIR="${SKILL_DIR}/assets/reference/tripwire-reference"
CLAUDE_HOME_DIR="${CLAUDE_HOME:-${HOME}/.claude}"
TARGET_DIR="${1:-${CLAUDE_HOME_DIR}/projects/tripwire-reference}"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"

if [ ! -d "${SOURCE_DIR}" ]; then
  echo "Reference source not found: ${SOURCE_DIR}" >&2
  exit 1
fi

if [ -e "${TARGET_DIR}" ]; then
  BACKUP_DIR="${TARGET_DIR}.backup.${TIMESTAMP}"
  mv "${TARGET_DIR}" "${BACKUP_DIR}"
  echo "Backed up existing reference to: ${BACKUP_DIR}"
fi

install -d "$(dirname "${TARGET_DIR}")"
cp -R "${SOURCE_DIR}" "${TARGET_DIR}"

echo "Bootstrapped tripwire reference to: ${TARGET_DIR}"
