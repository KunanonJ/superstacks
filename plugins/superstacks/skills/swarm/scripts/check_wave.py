#!/usr/bin/env python3
"""Compare declared writers and exclusive resources in one proposed wave, offline."""

from __future__ import annotations

import json
import sys
import unicodedata
from itertools import combinations
from pathlib import PurePosixPath


def unique_fields(pairs: list[tuple]) -> dict:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate field")
    return fields


def key(value: object) -> str:
    if not isinstance(value, str) or not value or not value.isprintable() or value.strip() != value:
        raise ValueError("expected a nonempty name without surrounding whitespace")
    return unicodedata.normalize("NFC", value.casefold())


def path_key(value: object) -> str:
    path = key(value)
    if any(c in path for c in "\\:*?[]") or any(p in ("", ".", "..") for p in path.split("/")):
        raise ValueError("use literal repository-relative paths with / separators")
    return path


def parse(wave: object) -> dict[str, tuple[set[str], set[str]]]:
    if not isinstance(wave, list) or not wave:
        raise ValueError("expected a nonempty array")
    owners = {}
    for row in wave:
        if not isinstance(row, dict) or set(row) - {"owner", "writes", "exclusive"}:
            raise ValueError("expected an object with owner, writes and optional exclusive")
        owner = key(row.get("owner"))
        if owner in owners:
            raise ValueError("one entry per owner")
        writes, exclusive = row.get("writes"), row.get("exclusive", [])
        if not isinstance(writes, list) or not isinstance(exclusive, list):
            raise ValueError("writes and exclusive must be arrays")
        owners[owner] = ({path_key(p) for p in writes}, {key(r) for r in exclusive})
    return owners


def ancestors(paths: set[str]) -> set[str]:
    return {str(parent) for path in paths for parent in PurePosixPath(path).parents}


def conflicts(owners):
    for (a, (paths_a, resources_a)), (b, (paths_b, resources_b)) in combinations(owners.items(), 2):
        overlap = (paths_a & paths_b) | (paths_a & ancestors(paths_b)) | (paths_b & ancestors(paths_a))
        for path in sorted(overlap):
            yield f"{a} / {b} writes {path}"
        for resource in sorted(resources_a & resources_b):
            yield f"{a} / {b} exclusive {resource}"


def main() -> int:
    try:
        owners = parse(json.load(sys.stdin, object_pairs_hook=unique_fields))
    except (ValueError, RecursionError) as error:
        print(f"invalid wave: {error}", file=sys.stderr)
        return 2
    problems = list(conflicts(owners))
    if problems:
        print(*problems, sep="\n")
        return 1
    print("no declared overlap")
    return 0


if __name__ == "__main__":
    sys.exit(main())
