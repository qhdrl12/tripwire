#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
PLUGIN_ROOT="${SKILL_DIR}/plugin/tripwire"
DIST_DIR="${SKILL_DIR}/dist"
BUNDLE_PATH="${DIST_DIR}/tripwire-claude-code-plugin.tar.gz"

"${SCRIPT_DIR}/sync_claude_code_plugin.sh"

install -d "${DIST_DIR}"
rm -f "${BUNDLE_PATH}"
tar \
  -C "$(dirname "${PLUGIN_ROOT}")" \
  -czf "${BUNDLE_PATH}" \
  "$(basename "${PLUGIN_ROOT}")"

echo "Created Claude Code plugin bundle: ${BUNDLE_PATH}"
