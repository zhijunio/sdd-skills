#!/usr/bin/env python3
"""Append-only memory for a party-mode room.

Commands print one JSON line:
  recall   --dir DIR --party ID
  remember --dir DIR --party ID --text TEXT [--type TYPE] [--by ROLE]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


class PartyMemoryError(Exception):
    pass


def memory_path(directory: str, party: str) -> Path:
    if not party or Path(party).name != party or party in {".", ".."}:
        raise PartyMemoryError(f"--party must be a plain name, got {party!r}")
    return Path(directory) / party / "memory.md"


def count(path: Path) -> int:
    try:
        return sum(line.startswith("- ") for line in path.read_text(encoding="utf-8").splitlines())
    except (OSError, UnicodeDecodeError) as exc:
        raise PartyMemoryError(f"cannot read {path}: {exc}") from exc


def report(path: Path) -> int:
    exists = path.is_file()
    print(json.dumps({"ok": True, "path": path.as_posix(), "exists": exists, "entries": count(path) if exists else 0}, ensure_ascii=False))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    recall = sub.add_parser("recall")
    recall.add_argument("--dir", required=True)
    recall.add_argument("--party", required=True)

    remember = sub.add_parser("remember")
    remember.add_argument("--dir", required=True)
    remember.add_argument("--party", required=True)
    remember.add_argument("--text", required=True)
    remember.add_argument("--type")
    remember.add_argument("--by")

    args = parser.parse_args(argv)
    try:
        path = memory_path(args.dir, args.party)
        if args.command == "recall":
            return report(path)

        tag = " ".join(part for part in (args.type or "", f"by {args.by}" if args.by else "") if part)
        entry = (f"- ({tag}) " if tag else "- ") + " ".join(args.text.split())
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            needs_newline = path.is_file() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
            with open(path, "ab") as handle:
                handle.write(("\n" if needs_newline else "").encode() + f"{entry}\n".encode())
        except OSError as exc:
            raise PartyMemoryError(f"cannot write {path}: {exc}") from exc
        return report(path)
    except PartyMemoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="strict")
    raise SystemExit(main())
