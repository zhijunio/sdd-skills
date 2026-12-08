#!/usr/bin/env python3
"""检查技能目录、Agent 元数据、生命周期 frontmatter 和 Markdown 链接。

生命周期字段和转换规则由同目录的 workflow.py 统一实现。
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote

from workflow import validate_document, validate_routes


ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.S)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
LIFECYCLE_TYPES = {"product-prd", "product-discovery", "epic", "story", "plan"}
LIFECYCLE_STATES = {"draft", "approved", "in-progress", "done", "blocked"}


def frontmatter(path: Path) -> dict[str, str]:
    match = FRONTMATTER_RE.match(path.read_text(encoding="utf-8"))
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"')
    return fields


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


def lifecycle_templates(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for block in re.findall(r"```(?:yaml|markdown)?\s*\n(---\n.*?\n---)\s*```", text, re.S):
        type_match = re.search(r"^type:\s*([^\s]+)\s*$", block, re.M)
        if not type_match or type_match.group(1) not in LIFECYCLE_TYPES:
            continue
        state_match = re.search(r"^state:\s*([^\s]+)\s*$", block, re.M)
        if not state_match:
            errors.append(f"{path}: {type_match.group(1)} template must define state")
        elif state_match.group(1) not in LIFECYCLE_STATES:
            errors.append(f"{path}: {type_match.group(1)} template has invalid state {state_match.group(1)!r}")
        if re.search(r"^(?:status|approval):", block, re.M):
            errors.append(f"{path}: {type_match.group(1)} template must not define status/approval")


def lifecycle_artifact(path: Path, errors: list[str]) -> None:
    fields = frontmatter(path)
    if fields.get("type") in LIFECYCLE_TYPES:
        errors.extend(f"{path}: {error}" for error in validate_document(path))


def route_table_entries(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"<!-- workflow-routes:start -->\s*(.*?)\s*<!-- workflow-routes:end -->", text, re.S)
    if not match:
        return []
    # Read only the second cell; inline code later in the row is explanatory
    # text, not another route.
    return re.findall(r"^\|[^|\n]+\|\s*`([a-z][a-z0-9-]*)`", match.group(1), re.M)


def check(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
    skill_names = {path.name for path in skill_dirs}

    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{skill_dir}: missing SKILL.md")
            continue
        fields = frontmatter(skill_file)
        if fields.get("name") != skill_dir.name:
            errors.append(f"{skill_file}: frontmatter name must be {skill_dir.name!r}")

        agent_file = skill_dir / "agents" / "openai.yaml"
        if not agent_file.is_file():
            errors.append(f"{skill_dir}: missing agents/openai.yaml")
            continue
        agent_text = agent_file.read_text(encoding="utf-8")
        for section in ("interface", "policy"):
            if not re.search(rf"^{re.escape(section)}:\s*$", agent_text, re.M):
                errors.append(f"{agent_file}: missing {section} section")
        for field in ("display_name", "short_description", "default_prompt", "allow_implicit_invocation"):
            match = re.search(rf"^\s+{re.escape(field)}:\s*(.+?)\s*$", agent_text, re.M)
            if not match or not match.group(1).strip().strip('"'):
                errors.append(f"{agent_file}: missing {field}")
        implicit = re.search(r"^\s+allow_implicit_invocation:\s*(true|false)\s*$", agent_text, re.M)
        if not implicit:
            errors.append(f"{agent_file}: allow_implicit_invocation must be true or false")
        for reference in re.findall(r"\$([a-z][a-z0-9-]*)", agent_text):
            if reference not in skill_names:
                errors.append(f"{agent_file}: references unknown skill ${reference}")

    for markdown in root.rglob("*.md"):
        if ".git" not in markdown.parts:
            markdown_targets(markdown, root, errors)
            lifecycle_templates(markdown, errors)
            lifecycle_artifact(markdown, errors)
    route_manifest = root / "scripts" / "workflow_routes.json"
    if route_manifest.is_file():
        manifest, route_errors = validate_routes(route_manifest, skill_names)
        errors.extend(f"{route_manifest}: {error}" for error in route_errors)
        clarify_file = root / "skills" / "sdd-route" / "SKILL.md"
        if clarify_file.is_file() and isinstance(manifest.get("route_table"), list):
            actual = route_table_entries(clarify_file)
            expected = manifest["route_table"]
            if actual != expected:
                errors.append(
                    f"{clarify_file}: route table differs from {route_manifest}"
                )
    return errors


def main() -> int:
    errors = check()
    print(json.dumps({"ok": not errors, "errors": errors}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
