---
name: post-interview-review
description: Convert a post-interview voice note, transcript, or rough written debrief into a structured review with interviewer role, interview type, duration, questions asked, effective answers, failed answers, positive and negative signals, new risks, expected feedback timing, probability changes, and next-round preparation items.
---

# Post Interview Review

## Workflow

Extract decisions and reusable learning from a messy debrief.

1. Read `references/schema.md` for extraction fields and signal language.
2. Require the user to remove sensitive details first: 用户输入必须先脱敏.
3. Separate observed signals from interpretation.
4. Capture questions, answer performance, new risks, interviewer signals, and follow-up timing.
5. Update probability recommendations only with a rationale; do not convert one strong signal directly into Offer probability.
6. Convert lessons into reusable scripts or portfolio notes when relevant.
7. Render a Markdown artifact with `scripts/render_markdown.py <input.json>` when requested.

## Output Rules

- Preserve uncertainty.
- Prioritize next-round preparation and follow-up timing.
- Keep emotional processing secondary to action.
