#!/usr/bin/env python3
"""Python runner and input validator for res-second-order-consequences-map."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "453",
  "slug": "res-second-order-consequences-map",
  "title": "Mapping Second- and Third-Order Consequences of Major Decisions",
  "description": "Systematically traces downstream ripple effects, stakeholder reactions, and delayed feedback loops across first-, second-, and third-order horizons before committing to major decisions.",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Proposed Decision",
      "detail": "Specific action, policy change, product launch, or resource reallocation under consideration."
    },
    {
      "field": "Primary Objective",
      "detail": "The intended first-order benefit or metric the decision aims to improve."
    },
    {
      "field": "Key Stakeholders",
      "detail": "All affected groups: customers, competitors, employees, partners, and regulators."
    },
    {
      "field": "Time Horizon",
      "detail": "Evaluation window (e.g., 3 months, 12 months, 36 months) relevant to the decision's lifecycle."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define the Decision and First-Order Effects",
      "actions": [
        "State the proposed action cleanly and list its immediate, intended first-order outcomes.",
        "Identify immediate resource costs, operational shifts, and direct stakeholder touchpoints."
      ]
    },
    {
      "stepTitle": "Trace Second-Order Reactions",
      "actions": [
        "For each first-order effect, ask 'And then what happens?' across customer behavior, competitor response, and internal workflows.",
        "Identify incentive shifts (Goodhart's Law risks) where people optimize for the new rule in unintended ways."
      ]
    },
    {
      "stepTitle": "Project Third-Order Structural Outcomes",
      "actions": [
        "Follow second-order chains out to systemic equilibria: market structure shifts, talent attrition, technical debt, or brand erosion.",
        "Flag irreversible thresholds or tipping points where the system cannot easily revert."
      ]
    },
    {
      "stepTitle": "Score Impact, Likelihood, and Reversibility",
      "actions": [
        "Rate each downstream consequence on likelihood (Low/Med/High), magnitude (Positive/Negative), and reversibility.",
        "Highlight high-impact negative third-order risks that outweigh attractive first-order gains."
      ]
    },
    {
      "stepTitle": "Design Guardrails and Leading Indicators",
      "actions": [
        "Add policy guardrails, circuit breakers, or complementary changes to neutralize harmful second-order loops.",
        "Define early-warning metrics that detect negative ripple effects before they compound."
      ]
    }
  ],
  "rules": [
    "10-10-10 Horizon Check: Explicitly evaluate likely state at 10 weeks, 10 months, and 10 quarters.",
    "Goodhart's Law Guardrail: Whenever a metric becomes a target, model at least two ways actors could game it without delivering real value.",
    "Net Expected Utility Rule: Do not approve a decision whose first-order gain is smaller than its probability-weighted second/third-order harm."
  ],
  "pitfalls": [
    "Stopping analysis at first-order benefits ('cutting support headcount saves $X') while ignoring second-order churn.",
    "Assuming competitors or users will remain passive instead of responding strategically.",
    "Treating all downstream branches as equally probable without weighting likelihood or reversibility."
  ],
  "checklist": [
    "Structured 1st-, 2nd-, and 3rd-order consequence tree or matrix.",
    "Stakeholder incentive and gaming risk assessment.",
    "Impact, likelihood, and reversibility scoring table.",
    "Mitigation guardrails and leading indicator dashboard spec."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
