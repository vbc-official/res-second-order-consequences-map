# Mapping Second- and Third-Order Consequences of Major Decisions (Lập bản đồ hệ quả bậc hai và bậc ba cho các quyết định lớn)

> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-second-order-consequences-map` | **License:** MIT

- **EN:** Systematically traces downstream ripple effects, stakeholder reactions, and delayed feedback loops across first-, second-, and third-order horizons before committing to major decisions.
- **VI:** **Lập bản đồ hệ quả bậc hai và bậc ba cho các quyết định lớn** - Truy vết có hệ thống các hiệu ứng lan tỏa, phản ứng của bên liên quan và vòng lặp phản hồi trễ qua các tầng hệ quả bậc 1, bậc 2 và bậc 3 trước khi chốt quyết định quan trọng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Mapping Second- and Third-Order Consequences of Major Decisions** (**Lập bản đồ hệ quả bậc hai và bậc ba cho các quyết định lớn**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Evaluating high-stakes strategic, pricing, policy, or organizational changes with broad external or internal ripple effects.
- Checking whether a seemingly attractive short-term fix will create worse long-term problems.
- Anticipating how competitors, customers, regulators, or internal teams will adapt their behavior after a change.

**Sample Prompts (EN / VI):**
- *"Use `res-second-order-consequences-map` to execute Mapping Second- and Third-Order Consequences of Major Decisions for my current project."*
- *"Áp dụng skill `res-second-order-consequences-map` (Lập bản đồ hệ quả bậc hai và bậc ba cho các quyết định lớn) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Mapping Second- and Third-Order Consequences of Major Decisions."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Temporal Horizons: Evaluate consequences across immediate (days/weeks), medium-term (months/quarters), and structural (1-3+ years) horizons.
- Incentive Adaptation: Assume rational actors will game, adapt to, or route around any new rule, metric, or pricing change.
- Cross-Domain Spillover: Trace effects beyond the primary team into adjacent functions (support, legal, brand, unit economics, morale).

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Proposed Decision** | Specific action, policy change, product launch, or resource reallocation under consideration. |
| **Primary Objective** | The intended first-order benefit or metric the decision aims to improve. |
| **Key Stakeholders** | All affected groups: customers, competitors, employees, partners, and regulators. |
| **Time Horizon** | Evaluation window (e.g., 3 months, 12 months, 36 months) relevant to the decision's lifecycle. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Proposed Decision": "<Specific action, policy change, product launch, >",
  "Primary Objective": "<The intended first-order benefit or metric the d>",
  "Key Stakeholders": "<All affected groups: customers, competitors, emp>",
  "Time Horizon": "<Evaluation window (e.g., 3 months, 12 months, 36>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define the Decision and First-Order Effects
  - State the proposed action cleanly and list its immediate, intended first-order outcomes.
  - Identify immediate resource costs, operational shifts, and direct stakeholder touchpoints.

### Step 2: Trace Second-Order Reactions
  - For each first-order effect, ask 'And then what happens?' across customer behavior, competitor response, and internal workflows.
  - Identify incentive shifts (Goodhart's Law risks) where people optimize for the new rule in unintended ways.

### Step 3: Project Third-Order Structural Outcomes
  - Follow second-order chains out to systemic equilibria: market structure shifts, talent attrition, technical debt, or brand erosion.
  - Flag irreversible thresholds or tipping points where the system cannot easily revert.

### Step 4: Score Impact, Likelihood, and Reversibility
  - Rate each downstream consequence on likelihood (Low/Med/High), magnitude (Positive/Negative), and reversibility.
  - Highlight high-impact negative third-order risks that outweigh attractive first-order gains.

### Step 5: Design Guardrails and Leading Indicators
  - Add policy guardrails, circuit breakers, or complementary changes to neutralize harmful second-order loops.
  - Define early-warning metrics that detect negative ripple effects before they compound.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 10-10-10 Horizon Check: Explicitly evaluate likely state at 10 weeks, 10 months, and 10 quarters.
- Goodhart's Law Guardrail: Whenever a metric becomes a target, model at least two ways actors could game it without delivering real value.
- Net Expected Utility Rule: Do not approve a decision whose first-order gain is smaller than its probability-weighted second/third-order harm.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Stopping analysis at first-order benefits ('cutting support headcount saves $X') while ignoring second-order churn.
- [!] Assuming competitors or users will remain passive instead of responding strategically.
- [!] Treating all downstream branches as equally probable without weighting likelihood or reversibility.

### Verification Checklist
- [ ] Structured 1st-, 2nd-, and 3rd-order consequence tree or matrix.
- [ ] Stakeholder incentive and gaming risk assessment.
- [ ] Impact, likelihood, and reversibility scoring table.
- [ ] Mitigation guardrails and leading indicator dashboard spec.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/res-second-order-consequences-map.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\res-second-order-consequences-map` (Windows) or `~/.gemini/config/plugins/res-second-order-consequences-map` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/res-second-order-consequences-map/` into `.agents/skills/res-second-order-consequences-map` or `.claude/skills/res-second-order-consequences-map`.

### Repository Layout / Cấu trúc tệp
```text
res-second-order-consequences-map/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/res-second-order-consequences-map/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
