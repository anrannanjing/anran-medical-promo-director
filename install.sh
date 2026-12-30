#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="${HOME}/.workbuddy/skills"
EXPERT_DIR="${HOME}/.workbuddy/plugins/marketplaces/my-experts/plugins"

mkdir -p "${SKILLS_DIR}" "${EXPERT_DIR}"

echo "Installing skill: medical-promo-material-builder"
rm -rf "${SKILLS_DIR}/medical-promo-material-builder"
cp -r "${SCRIPT_DIR}/medical-promo-director/skills/medical-promo-material-builder" "${SKILLS_DIR}/"

echo "Installing expert: medical-promo-director"
rm -rf "${EXPERT_DIR}/medical-promo-director"
cp -r "${SCRIPT_DIR}/medical-promo-director" "${EXPERT_DIR}/"

echo "Done. If the expert does not appear in the sidebar, register it with:"
echo "  python3 \"<WorkBuddy>/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/expert-manager/scripts/register_expert.py\" \"${EXPERT_DIR}/medical-promo-director\""
