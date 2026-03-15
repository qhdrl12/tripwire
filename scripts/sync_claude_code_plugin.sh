#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
PLUGIN_ROOT="${SKILL_DIR}/plugin/tripwire"
PLUGIN_SKILL_DIR="${PLUGIN_ROOT}/skills/tripwire"

"${SCRIPT_DIR}/sync_reference_pack.sh"

install -d "${PLUGIN_ROOT}/.claude-plugin"
rm -rf "${PLUGIN_SKILL_DIR}"
install -d "${PLUGIN_SKILL_DIR}"

cp "${SKILL_DIR}/SKILL.md" "${PLUGIN_SKILL_DIR}/SKILL.md"
cp -R "${SKILL_DIR}/references" "${PLUGIN_SKILL_DIR}/"
cp -R "${SKILL_DIR}/assets" "${PLUGIN_SKILL_DIR}/"

echo "Synced plugin skill content to: ${PLUGIN_SKILL_DIR}"
