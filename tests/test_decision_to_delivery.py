from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

import pytest

from scripts.build_zips import build

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins" / "superstacks" / "skills"
FLOW = ("owner-decisions", "grilling", "writing-plans", "swarm")


def test_handoffs_point_to_the_next_installed_skill() -> None:
    for current, following in zip(FLOW, FLOW[1:]):
        text = (SKILLS / current / "SKILL.md").read_text(encoding="utf-8")
        assert f"`{following}`" in text
        assert (SKILLS / following / "SKILL.md").is_file()


@pytest.mark.parametrize("skill", FLOW)
def test_skill_has_triggers_and_three_distinct_practice_cases(skill: str) -> None:
    triggers = (ROOT / "evals" / "triggers.yaml").read_text(encoding="utf-8").splitlines()
    assert triggers.count(f"  {skill}:") == 1
    assert triggers[triggers.index(f"  {skill}:") + 1].startswith("    - ")
    cases = (ROOT / "evals" / "decision-to-delivery.md").read_text(encoding="utf-8").splitlines()
    rows = [line.split("|") for line in cases if line.startswith(f"| {skill} |")]
    assert sorted(row[2].strip() for row in rows) == ["Competing", "Neutral", "Supportive"]
    assert len({row[3] for row in rows}) == 3
    assert all(row[4].strip() for row in rows)


def test_skill_and_helper_bytes_in_all_upload_formats(tmp_path: Path) -> None:
    build(tmp_path)
    with ZipFile(tmp_path / "superstacks-plugin.zip") as plugin:
        for skill in FLOW:
            files = ["SKILL.md"]
            if skill == "swarm":
                files.append("scripts/check_wave.py")
            with ZipFile(tmp_path / f"{skill}.zip") as nested, ZipFile(tmp_path / "flat" / f"{skill}.zip") as flat:
                for path in files:
                    expected = (SKILLS / skill / path).read_bytes()
                    assert plugin.read(f"superstacks/skills/{skill}/{path}") == expected
                    assert nested.read(f"{skill}/{path}") == expected
                    assert flat.read(path) == expected
