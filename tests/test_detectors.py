"""Regression checks for the three pre-registered coordination signals."""
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mine.detectors import conflicting_edits, lock_starvation, redundant_rediscovery


def test_flags_only_count_on_their_own_event_kind():
    rows = [
        {"run_id": "a", "kind": "issue_updated", "conflict": "1", "duplicate": "0", "lock_outcome": "none"},
        {"run_id": "a", "kind": "issue_updated", "conflict": "1", "duplicate": "1", "lock_outcome": "none"},
        {"run_id": "a", "kind": "state_changed", "conflict": "1", "duplicate": "0", "lock_outcome": "none"},
        {"run_id": "b", "kind": "state_changed", "conflict": "0", "duplicate": "1", "lock_outcome": "none"},
        {"run_id": "b", "kind": "issue_updated", "conflict": "0", "duplicate": "0", "lock_outcome": "none"},
        {"run_id": "b", "kind": "lock", "lock_outcome": "denied"},
        {"run_id": "a", "kind": "lock", "lock_outcome": "denied"},
        {"run_id": "b", "kind": "lock", "lock_outcome": "acquired"},
        {"run_id": "b", "kind": "lock", "lock_outcome": "denied"},
    ]
    assert conflicting_edits.detect(rows) == {"a": 2}
    assert redundant_rediscovery.detect(rows) == {"b": 1}
    assert lock_starvation.detect(rows) == {"a": 1, "b": 2}


def test_denial_streaks_are_per_actor_and_run_and_reset_on_acquisition():
    events = [
        ("a", "one", "denied"),
        ("a", "two", "denied"),
        ("a", "one", "denied"),
        ("b", "one", "denied"),
        ("a", "one", "acquired"),
        ("a", "one", "denied"),
    ]
    rows = [{"run_id": arm, "actor": actor, "lock_outcome": outcome}
            for arm, actor, outcome in events]
    assert lock_starvation.max_consecutive_denials(rows) == {"a": 2, "b": 1}


def test_shipped_coordination_log():
    with (ROOT / "data" / "coordination-log.csv").open(newline="", encoding="utf-8") as log:
        rows = list(csv.DictReader(log))
    assert conflicting_edits.detect(rows) == {
        "no-coord": 104, "locks-only": 192, "locks-plus-state": 12,
    }
    assert redundant_rediscovery.detect(rows) == {"no-coord": 36, "locks-only": 180}
    assert lock_starvation.detect(rows) == {"locks-only": 128, "locks-plus-state": 12}
