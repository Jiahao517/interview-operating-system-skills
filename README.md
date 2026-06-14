# Interview Operating System Skills

一组面向资深候选人的 Codex skills，用来把 JD、沟通记录、面试复盘、概率判断、Offer 取舍和可复用话术转成可执行的面试策略。

它不是通用求职 CRM，也不是简历生成器。它关注三个问题：

- 这个机会值不值得投入时间？
- 下一步最该做什么？
- 下一场面试应该怎么呈现自己？

## Skills

- `opportunity-card-generator`：从 JD 和沟通上下文生成机会卡。
- `jd-risk-analyzer`：拆解 JD 匹配点、硬性要求、风险和叙事角度。
- `interview-battle-card`：生成面试前 2-3 分钟可读完的作战卡。
- `post-interview-review`：把面试后口述或文字复盘结构化。
- `probability-action-engine`：用漏斗概率更新优先级和下一步行动。
- `offer-decision-planner`：比较薪酬、城市成本、BATNA、风险和阈值。
- `script-library-adapter`：沉淀、改写并评估可复用面试话术。

## Install

复制任意 skill 到本机 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R skills/opportunity-card-generator ~/.codex/skills/
```

或复制全部：

```bash
mkdir -p ~/.codex/skills
cp -R skills/* ~/.codex/skills/
```

## Quick Use

示例调用：

```text
Use $opportunity-card-generator to turn this anonymized JD and recruiter context into a structured opportunity card.
```

```text
Use $probability-action-engine to update funnel probabilities and recommend the next action after this interview review.
```

每个 skill 都包含：

- `SKILL.md`：触发说明和工作流。
- `references/schema.md`：字段、口径和输出结构。
- `scripts/render_markdown.py`：把 JSON 输入渲染成 Markdown。
- `examples/input.json` 和 `examples/expected.md`：脱敏虚构示例。

## Privacy Boundary

公开仓库不包含个人面试材料。使用时请先自行脱敏，不要输入公司机密、个人身份信息、精确薪资、私有沟通原文或其他敏感数据。

渲染脚本只读取你传入的 JSON 文件，不联网、不调用模型、不读取外部目录。

## Validate

```bash
python3 tools/validate_skills.py
```

如需使用官方 skill 校验脚本：

```bash
python3 /path/to/skill-creator/scripts/quick_validate.py skills/opportunity-card-generator
```

## License

MIT
