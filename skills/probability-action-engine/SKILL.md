---
name: probability-action-engine
description: Update interview funnel probabilities and recommend the next action using explicit definitions for invite probability, current-round pass probability, Offer probability by funnel multiplication, self-acceptance probability, and final decision probability. Use when prioritizing opportunities, revising probabilities after signals, or deciding whether to prepare, follow up, wait, negotiate, accept, reject, or lower priority.
---

# Probability Action Engine

## Workflow

Turn signals into prioritization, not reassurance.

1. Read `references/schema.md` for probability definitions and action labels.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Collect the current stage, known funnel steps, stage probabilities, acceptance probability, evidence, risks, and deadlines.
4. Compute Offer probability with funnel multiplication across remaining known steps.
5. Compute final decision probability as `Offer probability * self-acceptance probability`.
6. Recommend one action: `准备`, `跟进`, `等待`, `降低优先级`, `询问缺失信息`, `谈判`, `接受`, or `拒绝`.
7. Render a Markdown artifact with `scripts/render_markdown.py <input.json>` when requested.

## Output Rules

- Never merge current-round pass probability with Offer probability.
- Show the formula when giving numeric probabilities.
- Explain what new evidence would change the recommendation.
