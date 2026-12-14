#!/usr/bin/env python3
"""Summarize a private project history on stdin. No file writes or external calls."""

from __future__ import annotations

import json
import re
import sys
from datetime import date

NAME = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}")
FIELDS = {"project", "topic", "scope", "id", "date", "kind", "summary"}
OWNER = {"decision", "hold"}


def unique(pairs: list[tuple]) -> dict:
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError
    return row


def read_row(line: str) -> dict:
    row = json.loads(line, object_pairs_hook=unique)
    if not isinstance(row, dict) or not FIELDS <= row.keys() <= FIELDS | {"choice", "supersedes"}:
        raise ValueError
    if not all(isinstance(value, str) and value.strip() for value in row.values()):
        raise ValueError
    if any(not NAME.fullmatch(row[key]) for key in row.keys() - {"summary"}):
        raise ValueError
    if date.fromisoformat(row["date"]).isoformat() != row["date"]:
        raise ValueError
    if row["kind"] not in OWNER | {"fact", "lesson", "outcome"}:
        raise ValueError
    if ("choice" in row) != (row["kind"] == "decision"):
        raise ValueError
    return row


def context(row: dict) -> tuple[str, str, str]:
    return row["project"], row["topic"], row["scope"]


def retired_ids(rows: dict[str, dict]) -> set[str]:
    """Corrections replace one earlier source. Reject cycles and conflicting successors."""
    retired = set()
    checked = set()
    for start in rows:
        chain = set()
        current = start
        while current not in checked:
            if current in chain:
                raise ValueError
            chain.add(current)
            new = rows[current]
            if "supersedes" not in new:
                break
            current = new["supersedes"]
            old = rows.get(current)
            if not old or current in retired or context(old) != context(new) or old["date"] > new["date"]:
                raise ValueError
            if old["kind"] != new["kind"] and not {old["kind"], new["kind"]} <= OWNER:
                raise ValueError
            retired.add(current)
        checked.update(chain)
    return retired


def recall(lines, query: tuple[str, str, str]) -> dict:
    rows = {}
    for line in lines:
        if not line.strip():
            continue
        row = read_row(line)
        if row["project"] != query[0]:
            continue
        if rows.setdefault(row["id"], row) != row:
            raise ValueError

    retired = retired_ids(rows)
    active = [row for key, row in rows.items() if context(row) == query and key not in retired]
    active.sort(key=lambda row: (row["date"], row["id"]), reverse=True)
    choices = [row["choice"] for row in active if row["kind"] == "decision"]
    if any(row["kind"] == "hold" for row in active):
        signal = "held"
    elif not choices:
        signal = "none"
    elif len(set(choices)) > 1:
        signal = "mixed"
    else:
        signal = "single" if len(choices) == 1 else "repeated"
    return {
        "advisory_only": True,
        "signal": signal,
        "choice": choices[0] if signal in {"single", "repeated"} else None,
        "evidence": [row["id"] for row in active],
        "retired": sorted(key for key in retired if context(rows[key]) == query),
    }


def main() -> int:
    if len(sys.argv) != 4 or not all(map(NAME.fullmatch, sys.argv[1:])):
        print("usage: recall.py PROJECT TOPIC SCOPE < private-history.jsonl", file=sys.stderr)
        return 2
    try:
        report = recall(sys.stdin, tuple(sys.argv[1:]))
    except (ValueError, RecursionError):
        print("invalid history or correction link; check the private source", file=sys.stderr)
        return 2
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
