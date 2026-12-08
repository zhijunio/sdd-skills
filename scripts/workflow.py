#!/usr/bin/env python3
"""Validate and transition lifecycle artifacts without changing their body."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Optional


LIFECYCLE_TYPES = {"product-prd", "product-discovery", "epic", "story", "plan"}
LIFECYCLE_STATES = {"draft", "approved", "in-progress", "done", "blocked"}
ROUTES_PATH = Path(__file__).with_name("workflow_routes.json")
TRANSITIONS = {
    "draft": {"approved", "blocked"},
    "approved": {"draft", "in-progress", "blocked"},
    "in-progress": {"approved", "done", "blocked"},
    "blocked": {"draft", "approved"},
    "done": set(),
}
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)(\r?\n---(?:\r?\n|\Z))", re.S)
FIELD_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*?)\s*$")
STATE_RE = re.compile(r"^state:\s*[^\r\n]*$", re.M)


class WorkflowError(ValueError):
    pass


def parse_document(path: Path) -> tuple[str, dict[str, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise WorkflowError(f"cannot read {path}: {error}") from error
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise WorkflowError("document has no frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        field = FIELD_RE.match(line)
        if not field:
            continue
        key, value = field.groups()
        if key in fields:
            raise WorkflowError(f"duplicate frontmatter field: {key}")
        fields[key] = value.strip().strip('"')
    return text, fields


def validate_fields(fields: dict[str, str]) -> list[str]:
    errors: list[str] = []
    artifact_type = fields.get("type")
    if artifact_type not in LIFECYCLE_TYPES:
        errors.append(f"unsupported lifecycle type: {artifact_type or '<missing>'}")
    state = fields.get("state")
    if state not in LIFECYCLE_STATES:
        errors.append(f"invalid state: {state or '<missing>'}")
    if "status" in fields or "approval" in fields:
        errors.append("status/approval are not allowed; use state")
    return errors


def validate_document(path: Path) -> list[str]:
    try:
        _, fields = parse_document(path)
    except WorkflowError as error:
        return [str(error)]
    return validate_fields(fields)


def replace_state(text: str, state: str) -> str:
    if not STATE_RE.search(text):
        raise WorkflowError("document has no state field")
    return STATE_RE.sub(f"state: {state}", text, count=1)


def atomic_write(path: Path, text: str) -> None:
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, prefix=f".{path.name}.", delete=False
        ) as handle:
            temporary = Path(handle.name)
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except OSError as error:
        try:
            temporary.unlink(missing_ok=True)
        except (UnboundLocalError, OSError):
            pass
        raise WorkflowError(f"cannot write {path}: {error}") from error


def transition(path: Path, target: str) -> dict[str, str]:
    text, fields = parse_document(path)
    errors = validate_fields(fields)
    if errors:
        raise WorkflowError("; ".join(errors))
    current = fields["state"]
    if target not in LIFECYCLE_STATES:
        raise WorkflowError(f"invalid target state: {target}")
    if target not in TRANSITIONS[current]:
        raise WorkflowError(f"invalid transition: {current} -> {target}")
    atomic_write(path, replace_state(text, target))
    return {"path": str(path), "from": current, "state": target}


def next_id(root: Path, prefix: str) -> str:
    if not root.is_dir():
        raise WorkflowError(f"root directory does not exist: {root}")
    if not re.fullmatch(r"[A-Z][A-Z0-9-]*", prefix):
        raise WorkflowError("prefix must contain uppercase letters, digits or hyphens")
    pattern = re.compile(rf"^{re.escape(prefix)}(\d+)(?:-|$)")
    numbers = [
        int(match.group(1))
        for path in root.rglob("*")
        if (match := pattern.match(path.name))
    ]
    width = max([3, *(len(str(number)) for number in numbers)])
    return f"{prefix}{(max(numbers, default=0) + 1):0{width}d}"


def route_cycles(forward: dict[str, list[str]]) -> list[list[str]]:
    cycles: list[list[str]] = []
    visiting: list[str] = []
    finished: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            cycles.append(visiting[visiting.index(node) :] + [node])
            return
        if node in finished:
            return
        visiting.append(node)
        for child in forward.get(node, []):
            visit(child)
        visiting.pop()
        finished.add(node)

    for node in forward:
        visit(node)
    return cycles


def validate_routes(path: Path, skill_names: set[str]) -> tuple[dict[str, object], list[str]]:
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return {}, [f"cannot read route manifest: {error}"]
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return {}, ["route manifest must be an object"]
    main = manifest.get("main")
    methods = manifest.get("methods")
    sidecars = manifest.get("sidecars")
    entrypoints = manifest.get("entrypoints")
    route_table = manifest.get("route_table")
    forward = manifest.get("forward")
    if not isinstance(main, list) or not all(isinstance(item, str) for item in main):
        errors.append("main must be a list of skill names")
        main = []
    if not isinstance(methods, list) or not all(isinstance(item, str) for item in methods):
        errors.append("methods must be a list of skill names")
        methods = []
    if not isinstance(sidecars, dict):
        errors.append("sidecars must be an object")
        sidecars = {}
    if not isinstance(entrypoints, list) or not all(isinstance(item, str) for item in entrypoints):
        errors.append("entrypoints must be a list of skill names")
        entrypoints = []
    if not isinstance(route_table, list) or not all(isinstance(item, str) for item in route_table):
        errors.append("route_table must be a list of skill names")
        route_table = []
    if not isinstance(forward, dict) or not all(
        isinstance(key, str) and isinstance(value, list) and all(isinstance(item, str) for item in value)
        for key, value in (forward.items() if isinstance(forward, dict) else [])
    ):
        errors.append("forward must map skill names to lists of skill names")
        forward = {}
    all_references = set(main) | set(methods) | set(sidecars) | set(entrypoints) | set(route_table) | set(forward)
    for value in forward.values():
        all_references.update(value)
    for value in sidecars.values():
        if isinstance(value, list):
            all_references.update(value)
    unknown = sorted(all_references - skill_names)
    errors.extend(f"unknown skill in route manifest: {name}" for name in unknown)
    if len(main) != len(set(main)):
        errors.append("main contains duplicate skills")
    if set(main) & set(methods):
        errors.append("methods cannot be main lifecycle states")
    if set(main) & set(sidecars):
        errors.append("sidecars cannot be main lifecycle states")
    for index in range(len(main) - 1):
        if main[index + 1] not in forward.get(main[index], []):
            errors.append(f"main transition is missing: {main[index]} -> {main[index + 1]}")
    for cycle in route_cycles(forward):
        errors.append(f"route manifest contains cycle: {' -> '.join(cycle)}")
    return manifest, errors


def emit(payload: dict[str, object]) -> int:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    transition_parser = sub.add_parser("transition", help="atomically change an artifact state")
    transition_parser.add_argument("file", type=Path)
    transition_parser.add_argument("state", choices=sorted(LIFECYCLE_STATES))

    id_parser = sub.add_parser("next-id", help="find the next collision-free numeric id")
    id_parser.add_argument("--root", type=Path, required=True)
    id_parser.add_argument("--prefix", required=True)

    validate_parser = sub.add_parser("validate", help="validate one lifecycle artifact")
    validate_parser.add_argument("file", type=Path)

    routes_parser = sub.add_parser("routes", help="validate the lifecycle route manifest")
    routes_parser.add_argument("--file", type=Path, default=ROUTES_PATH)

    args = parser.parse_args(argv)
    try:
        if args.command == "transition":
            return emit(transition(args.file, args.state))
        if args.command == "next-id":
            return emit({"id": next_id(args.root, args.prefix), "root": str(args.root)})
        if args.command == "routes":
            manifest, errors = validate_routes(args.file, {path.name for path in (Path(__file__).parent.parent / "skills").iterdir() if path.is_dir()})
            if errors:
                print("; ".join(errors), file=sys.stderr)
                return 1
            return emit(manifest)
        errors = validate_document(args.file)
        if errors:
            print("; ".join(errors), file=sys.stderr)
            return 1
        return emit({"ok": True, "path": str(args.file)})
    except (OSError, WorkflowError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
