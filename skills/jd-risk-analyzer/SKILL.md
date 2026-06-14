---
name: jd-risk-analyzer
description: Analyze a job description for requirements, fit, hard constraints, hidden risks, missing information, likely interview focus, and candidate narrative angles. Use when comparing a JD against a candidate background, portfolio cases, city/base constraints, seniority signals, or role ambiguity before deciding whether and how to proceed.
---

# JD Risk Analyzer

## Workflow

Turn a JD into a risk and fit map.

1. Read `references/schema.md` for field definitions and rating language.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Extract required capabilities, preferred capabilities, business context, success signals, and ambiguity.
4. Classify each item as `强匹配`, `可补证据`, `需澄清`, or `高风险`.
5. Identify hard constraints separately from softer concerns.
6. Recommend portfolio ordering and narrative emphasis by role type.
7. If a Markdown artifact is needed, render JSON with `scripts/render_markdown.py <input.json>`.

## Output Rules

- Do not treat JD prestige or enthusiasm as evidence of fit.
- Call out missing information explicitly.
- Prefer practical interview preparation advice over generic career advice.
