import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
