#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
DIST_DIR="${SKILL_DIR}/dist"
BUNDLE_PATH="${DIST_DIR}/tripwire-claude-code-skill.tar.gz"

"${SCRIPT_DIR}/sync_reference_pack.sh"

install -d "${DIST_DIR}"
rm -f "${BUNDLE_PATH}"
tar \
  --exclude="$(basename "${SKILL_DIR}")/dist" \
  --exclude="$(basename "${SKILL_DIR}")/dist/*" \
  -C "$(dirname "${SKILL_DIR}")" \
  -czf "${BUNDLE_PATH}" \
  "$(basename "${SKILL_DIR}")"

echo "Created bundle: ${BUNDLE_PATH}"
