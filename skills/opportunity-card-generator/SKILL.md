---
name: opportunity-card-generator
description: Generate a structured interview opportunity card from a JD, company and role context, channel details, salary range, recruiter notes, screenshots, or HR messages. Use when a candidate needs to decide whether an opportunity deserves time, identify risks, choose a portfolio narrative, set initial probabilities, or define the next action.
---

# Opportunity Card Generator

## Workflow

Create a concise opportunity card that turns raw job information into decision-ready structure.

1. Read `references/schema.md` before drafting fields or using the renderer.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏, including company secrets, personal identifiers, salary specifics, and private recruiter messages.
3. Extract company, role, city/base, channel, recruiter context, salary range, stage, and follow-up timing.
4. Separate evidence from inference. Mark unknowns as `待确认` instead of inventing facts.
5. Produce matching points, hard requirements, risks, suggested portfolio or narrative angles, initial probability estimates, and the next action.
6. If the user wants a file artifact, save the structured result as JSON and run `scripts/render_markdown.py <input.json>`.

## Output Rules

- Keep the result operational, not motivational.
- Use clear probability labels: invite, current round, Offer, self-acceptance, final decision.
- Recommend one primary next action and at most three supporting actions.
- Preserve JD source text only when the user explicitly asks and has removed sensitive details.
