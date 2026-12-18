#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="453"
SKILL_SLUG="res-second-order-consequences-map"
REPO_URL="https://github.com/vbc-official/res-second-order-consequences-map.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Proposed Decision" "Specific action, policy change, product launch, or resource reallocation under consideration."
  printf '  - %s: %s\n' "Primary Objective" "The intended first-order benefit or metric the decision aims to improve."
  printf '  - %s: %s\n' "Key Stakeholders" "All affected groups: customers, competitors, employees, partners, and regulators."
  printf '  - %s: %s\n' "Time Horizon" "Evaluation window (e.g., 3 months, 12 months, 36 months) relevant to the decision's lifecycle."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Structured 1st-, 2nd-, and 3rd-order consequence tree or matrix."
  printf '%s\n' "2. [ ] Stakeholder incentive and gaming risk assessment."
  printf '%s\n' "3. [ ] Impact, likelihood, and reversibility scoring table."
  printf '%s\n' "4. [ ] Mitigation guardrails and leading indicator dashboard spec."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
