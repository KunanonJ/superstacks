from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

from scripts.build_zips import build

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins" / "superstacks" / "skills" / "learn"
HELPER = SKILL / "scripts" / "recall.py"


def event(ref="D1", kind="decision", **changes):
    item = dict(
        project="demo",
        topic="export",
        scope="staff",
        id=ref,
        date="2026-06-01",
        kind=kind,
        summary="Private reasoning stays here.",
    )
    if kind == "decision":
        item["choice"] = "matches"
    return item | changes


def run(notes):
    return subprocess.run(
        [sys.executable, "-I", str(HELPER), "demo", "export", "staff"],
        text=True,
        input=notes,
        capture_output=True,
        check=False,
    )


def recall(*items):
    proc = run("\n".join(json.dumps(item) for item in items))
    assert proc.returncode == 0, proc.stderr
    assert "Private reasoning" not in proc.stdout + proc.stderr
    result = json.loads(proc.stdout)
    assert result["advisory_only"] is True
    return result


def test_evidence_of_a_result_cannot_create_a_preference():
    assert recall()["signal"] == "none"
    result = recall(event("T1", "outcome"), event("T2", "lesson"), event("T3", "fact"))
    assert result["signal"] == "none" and result["choice"] is None
    assert set(result["evidence"]) == {"T1", "T2", "T3"}


def test_repeated_mentions_count_once_and_the_result_is_project_specific():
    result = recall(
        event(), event(), event("D2", project="other"), event("D3", topic="search"), event("D4", scope="external")
    )
    assert result["signal"] == "single" and result["evidence"] == ["D1"]
    assert result["choice"] == "matches"


def test_more_examples_do_not_outvote_a_counterexample():
    assert recall(event(), event("D2"))["signal"] == "repeated"
    result = recall(event(), event("D2"), event("D3", choice="all"))
    assert result["signal"] == "mixed" and result["choice"] is None
    assert len(result["evidence"]) == 3


def test_correction_changes_the_next_recommendation_in_either_read_order():
    updated = event("D2", date="2026-06-02", choice="all", supersedes="D1")
    assert recall(event(), updated) == recall(updated, event())
    result = recall(updated, event())
    assert result["choice"] == "all" and result["signal"] == "single"
    assert result["evidence"] == ["D2"] and result["retired"] == ["D1"]


def test_hold_survives_later_success_and_unrelated_decision():
    hold = event("H1", "hold")
    result = recall(event(), hold, event("T1", "outcome"), event("D2"))
    assert result["signal"] == "held" and result["choice"] is None
    assert "H1" in result["evidence"]
    lifted = event("D3", supersedes="H1", date="2026-06-02")
    assert recall(hold, lifted)["signal"] == "single"


@pytest.mark.parametrize(
    "extra",
    [
        event(choice="all"),
        event("D2", supersedes="missing"),
        event("D2", supersedes="D2"),
        event("D2", "outcome", supersedes="D1"),
        event("D2", "lesson", choice="matches"),
        event("D2", supersedes="D1", scope="external"),
        event("D2", supersedes="D1", date="2026-05-31"),
        event("D2", date="2026-02-31"),
        event("D2", summary=""),
        event("D2", "prediction"),
    ],
)
def test_reject_incomplete_or_misleading_records_without_echoing_them(extra):
    result = run(json.dumps(event()) + "\n" + json.dumps(extra))
    assert result.returncode == 2 and not result.stdout
    assert "invalid" in result.stderr and "Private reasoning" not in result.stderr


def test_chained_correction_preserves_history_and_is_order_independent():
    first = event()
    pause = event("H1", "hold", supersedes="D1")
    change = event("D2", choice="page", supersedes="H1")
    result = recall(change, pause, first)
    assert result == recall(pause, first, change) == recall(first, pause, change)
    assert result["retired"] == ["D1", "H1"]
    assert result["choice"] == "page"


def test_conflicting_corrections_need_resolution():
    result = run(
        "\n".join(json.dumps(row) for row in [event(), event("D2", supersedes="D1"), event("D3", supersedes="D1")])
    )
    assert result.returncode == 2 and not result.stdout


def test_reject_cycle_and_malformed_input_without_echo():
    for text in [
        "\n".join(json.dumps(event(a, supersedes=b)) for a, b in [("D1", "D2"), ("D2", "D1")]),
        "Private reasoning",
        json.dumps(event()).replace('"D1"', '"D1", "id":"D2"'),
    ]:
        result = run(text)
        assert result.returncode == 2 and "invalid" in result.stderr and not result.stdout
        assert "Private reasoning" not in result.stderr


def test_learning_scenario_and_packaged_bytes(tmp_path):
    sample = (SKILL / "examples" / "export.jsonl").read_text(encoding="utf-8").splitlines()
    assert json.loads(run("\n".join(sample[:2])).stdout)["signal"] == "repeated"
    assert json.loads(run("\n".join(sample)).stdout)["signal"] == "held"
    guide = (SKILL / "references" / "history.md").read_text(encoding="utf-8")
    update = guide.split("```json\n", 1)[1].split("```", 1)[0]
    report = json.loads(run("\n".join([*sample, update])).stdout)
    assert report["signal"] == "mixed" and report["retired"] == ["H1"]
    build(tmp_path)
    for archive, prefix in [
        ("learn.zip", "learn/"),
        ("flat/learn.zip", ""),
        ("superstacks-plugin.zip", "superstacks/skills/learn/"),
    ]:
        with ZipFile(tmp_path / archive) as bundle:
            for name in ["SKILL.md", "scripts/recall.py", "examples/export.jsonl", "references/history.md"]:
                assert bundle.read(prefix + name) == (SKILL / name).read_bytes()


def test_learn_is_discoverable_from_the_two_decision_routes():
    for route in ("ama", "owner-decisions"):
        assert "`learn`" in (SKILL.parent / route / "SKILL.md").read_text(encoding="utf-8")
    assert "\n  learn:\n" in (ROOT / "evals" / "triggers.yaml").read_text(encoding="utf-8")
    cases = (ROOT / "evals" / "decision-to-delivery.md").read_text(encoding="utf-8")
    for pressure in ("Supportive", "Neutral", "Competing", "Correction", "Privacy"):
        assert f"| learn | {pressure} |" in cases
