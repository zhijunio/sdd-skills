#!/usr/bin/env python3
"""检查技能目录、Agent 元数据和 Markdown 链接。"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.S)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
def heading_slug(text: str) -> str:
    text = re.sub(r"[`*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\u4e00-\u9fff -]", "", text)
    return re.sub(r"[\s-]+", "-", text).strip("-")


def markdown_targets(path: Path, root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for raw in LINK_RE.findall(text):
        target = raw.strip().strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#", "{")):
            continue
        target_path, separator, anchor = target.partition("#")
        resolved = (path.parent / unquote(target_path)).resolve() if target_path else path.resolve()
        try:
            inside_root = resolved.is_relative_to(root.resolve())
        except AttributeError:  # Python 3.9 compatibility
            inside_root = root.resolve() in resolved.parents or resolved == root.resolve()
        if not inside_root:
            errors.append(f"{path}: link escapes repository root {target}")
        elif not resolved.is_file():
            errors.append(f"{path}: missing link target {target}")
        elif separator and anchor:
            target_text = resolved.read_text(encoding="utf-8")
            headings = {
                heading_slug(m.group(1))
                for m in map(HEADING_RE.match, target_text.splitlines())
                if m
            }
            if anchor not in headings:
                errors.append(f"{path}: missing link anchor #{anchor}")


def yaml_section(text: str, name: str) -> str:
    lines = text.splitlines()
    start = next((index for index, line in enumerate(lines) if line == f"{name}:"), None)
    if start is None:
        return ""
    body = []
    for line in lines[start + 1 :]:
        if line and not line[0].isspace() and not line.lstrip().startswith("#"):
            break
        body.append(line)
    return "\n".join(body)


def check(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
    skill_names = {path.name for path in skill_dirs}

    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{skill_dir}: missing SKILL.md")
            continue
        match = FRONTMATTER_RE.match(skill_file.read_text(encoding="utf-8"))
        fields = {}
        if match:
            for line in match.group(1).splitlines():
                key, separator, value = line.partition(":")
                if separator:
                    fields[key.strip()] = value.strip().strip('"')
        if fields.get("name") != skill_dir.name:
            errors.append(f"{skill_file}: frontmatter name must be {skill_dir.name!r}")

        agent_file = skill_dir / "agents" / "openai.yaml"
        if not agent_file.is_file():
            errors.append(f"{skill_dir}: missing agents/openai.yaml")
            continue
        agent_text = agent_file.read_text(encoding="utf-8")
        sections = {name: yaml_section(agent_text, name) for name in ("interface", "policy")}
        for section, fields in (
            ("interface", ("display_name", "short_description", "default_prompt")),
            ("policy", ("allow_implicit_invocation",)),
        ):
            if not sections[section]:
                errors.append(f"{agent_file}: missing {section} section")
            for field in fields:
                match = re.search(rf"^  {re.escape(field)}:\s*(.+?)\s*$", sections[section], re.M)
                if not match or not match.group(1).strip().strip('"'):
                    errors.append(f"{agent_file}: missing {section}.{field}")
        implicit = re.search(r"^  allow_implicit_invocation:\s*(true|false)\s*$", sections["policy"], re.M)
        if not implicit:
            errors.append(f"{agent_file}: policy.allow_implicit_invocation must be true or false")
        for reference in re.findall(r"\$([a-z][a-z0-9-]*)", agent_text):
            if reference not in skill_names:
                errors.append(f"{agent_file}: references unknown skill ${reference}")

    for markdown in root.rglob("*.md"):
        if ".git" not in markdown.parts:
            markdown_targets(markdown, root, errors)
    return errors


def main() -> int:
    errors = check()
    print(json.dumps({"ok": not errors, "errors": errors}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
