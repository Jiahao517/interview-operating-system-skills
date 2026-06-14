---
name: script-library-adapter
description: Create, adapt, classify, and reuse interview scripts for scenarios such as short-tenure explanation, resignation reason, city or base preference, salary expectation, portfolio opening, industry transition, background-check concern, follow-up message, HR negotiation, and reverse questions. Use when turning a proven answer or failed answer into a reusable script with effectiveness status.
---

# Script Library Adapter

## Workflow

Turn interview language into reusable, testable scripts.

1. Read `references/schema.md` for script scenarios, status labels, and usage fields.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Identify scenario, audience, risk level, desired tone, and evidence that supports the claim.
4. Draft or refine the script in a low-drama, practical voice.
5. Mark status as `待验证`, `有效`, `有风险`, or `失败`.
6. Add usage notes: where it works, where it should not be used, and how to adapt it.
7. Render a Markdown artifact with `scripts/render_markdown.py <input.json>` when requested.

## Output Rules

- Avoid over-polished corporate language.
- Preserve the user's constraints without over-disclosing.
- Track outcomes so later interviews can reuse learning.
