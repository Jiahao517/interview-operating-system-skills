---
name: interview-battle-card
description: Create a compact pre-interview battle card for an upcoming interview round, including positioning, 60-90 second intro angle, top portfolio cases, risks to handle, proof points, likely questions, reverse-question hooks, and things not to say. Use when a candidate needs a 2-3 minute final review before an interview.
---

# Interview Battle Card

## Workflow

Create a card that can be read quickly before the call.

1. Read `references/schema.md` for the battle card structure.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Use the opportunity card, JD analysis, interview stage, interviewer role, and portfolio inventory when available.
4. Choose one positioning sentence and one intro angle; avoid multiple competing narratives.
5. Pick exactly three portfolio cases unless the user has fewer available.
6. List the top three risks, proof points, likely questions, reverse-question hooks, and phrases to avoid.
7. Render a file artifact with `scripts/render_markdown.py <input.json>` when requested.

## Output Rules

- Keep it dense and calm.
- Put the most interview-critical content first.
- Avoid broad encouragement and generic interview tips.
