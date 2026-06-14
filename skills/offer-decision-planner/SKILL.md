---
name: offer-decision-planner
description: Compare an interview offer or likely offer against compensation structure, city and relocation cost, commute or remote cost, probation risk, resume value, company and team risk, BATNA, and accept, negotiate, or reject thresholds. Use during HR rounds, offer negotiation, final decision planning, or trade-off comparison across opportunities.
---

# Offer Decision Planner

## Workflow

Build an offer decision brief with thresholds.

1. Read `references/schema.md` for compensation, risk, and threshold fields.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Normalize compensation into comparable components: base, months, bonus, LTI/options, sign-on, benefits, and location cost.
4. Compare the offer with BATNA and minimum acceptable thresholds.
5. Score role value, team/company risk, probation risk, location friction, and negotiation room.
6. Recommend `接受`, `谈判`, `等待`, or `拒绝`, with a negotiation script when useful.
7. Render a Markdown artifact with `scripts/render_markdown.py <input.json>` when requested.

## Output Rules

- Do not optimize only for headline compensation.
- Make thresholds explicit.
- Separate facts, assumptions, and negotiation posture.
