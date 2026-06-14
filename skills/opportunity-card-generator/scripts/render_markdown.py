#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def as_lines(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [f"- {item}" for item in value]
    if isinstance(value, dict):
        return [f"- {key}: {item}" for key, item in value.items()]
    return [str(value)]


def render(data):
    lines = [f"# {data['title']}", ""]
    metadata = data.get("metadata", {})
    if metadata:
        lines += ["## 基本信息"]
        lines += [f"- {key}: {value}" for key, value in metadata.items()]
        lines.append("")
    summary = data.get("summary")
    if summary:
        lines += ["## 判断摘要", summary, ""]
    probabilities = data.get("probabilities")
    if probabilities:
        lines += ["## 概率"]
        lines += [f"- {key}: {value}" for key, value in probabilities.items()]
        lines.append("")
    for section in data.get("sections", []):
        lines += [f"## {section['heading']}"]
        lines += as_lines(section.get("items", section.get("body")))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: render_markdown.py <input.json>")
    input_path = Path(sys.argv[1])
    data = json.loads(input_path.read_text(encoding="utf-8"))
    output_path = input_path.with_suffix(".md")
    output_path.write_text(render(data), encoding="utf-8")
    print(output_path)


if __name__ == "__main__":
    main()
