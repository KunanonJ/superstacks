from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

SWARM = Path(__file__).resolve().parents[1] / "plugins" / "superstacks" / "skills" / "swarm"
CHECK = SWARM / "scripts" / "check_wave.py"


def check(text: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(CHECK)], input=text, text=True, capture_output=True)


def assignment(owner: str, path: str, *exclusive: str) -> dict:
    return {"owner": owner, "writes": [path], "exclusive": list(exclusive)}


def test_wave_from_the_skill_is_runnable() -> None:
    text = (SWARM / "SKILL.md").read_text(encoding="utf-8")
    wave = text.split("```json\n", 1)[1].split("```", 1)[0]
    result = check(wave)
    assert result.returncode == 0, result.stderr
    assert "no declared overlap" in result.stdout


def test_path_components_and_read_only_review() -> None:
    wave = [assignment("one", "src/list"), assignment("two", "src/listing"), {"owner": "review", "writes": []}]
    assert check(json.dumps(wave)).returncode == 0


@pytest.mark.parametrize("left,right", [("src", "src/a"), ("src/a", "src"), ("src/a", "SRC/A"), ("é", "e\u0301")])
def test_conflicting_writers(left: str, right: str) -> None:
    result = check(json.dumps([assignment("one", left), assignment("two", right)]))
    assert result.returncode == 1
    assert "one" in result.stdout and "two" in result.stdout
    assert "writes" in result.stdout


def test_disjoint_paths_can_still_contend_for_a_resource() -> None:
    result = check(json.dumps([assignment("a", "app", "fixture"), assignment("b", "lib", "fixture")]))
    assert result.returncode == 1
    assert "exclusive" in result.stdout and "fixture" in result.stdout


@pytest.mark.parametrize("path", ["", ".", "../a", "/abs", "src//a", "a/./b", "lib/*", "a\\b", "C:/a"])
def test_reject_ambiguous_paths(path: str) -> None:
    result = check(json.dumps([assignment("a", path)]))
    assert result.returncode == 2 and "invalid" in result.stderr


@pytest.mark.parametrize(
    "text",
    [
        "malformed",
        "[]",
        "{}",
        '[{"owner":"a"}]',
        '[{"owner":"a","writes":[],"writes":["file"]}]',
        '[{"owner":"a","writes":[],"exclusives":[]}]',
        '[{"owner":"a","writes":"file"}]',
        '[{"owner":"a","writes":[],"exclusive":[" "]}]',
        '[{"owner":"a","writes":[]},{"owner":"A","writes":[]}]',
    ],
)
def test_do_not_pass_incomplete_or_ambiguous_briefs(text: str) -> None:
    result = check(text)
    assert result.returncode == 2
    assert "invalid" in result.stderr and not result.stdout
