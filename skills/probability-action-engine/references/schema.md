# Schema

Use this structure for probability and action updates.

- `title`: anonymized opportunity label.
- `metadata`: current_stage, deadline, confidence, updated_at.
- `probabilities`: invite_probability, current_round_pass_probability, offer_probability, self_accept_probability, final_decision_probability.
- `sections`: include `计算口径`, `证据`, `风险`, `推荐行动`, `会改变判断的信息`.

Offer probability must use funnel multiplication. Final decision probability must equal Offer probability multiplied by self-acceptance probability.
