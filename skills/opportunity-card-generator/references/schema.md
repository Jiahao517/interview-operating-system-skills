# Schema

Use this structure for an opportunity card.

- `title`: company and role label after anonymization.
- `metadata`: company, role, city_base, channel, recruiter, salary_range, stage, follow_up_date.
- `summary`: one or two decision-focused sentences.
- `sections`: ordered sections with `heading` and `items`.
- Required sections: `JD 要求拆解`, `核心匹配点`, `硬性要求和风险`, `作品集/叙事角度`, `初始概率`, `下一步行动`.

Probability labels must remain separate: 邀面概率, 本轮通过概率, Offer 概率, 自接受概率, 最终决策概率.
