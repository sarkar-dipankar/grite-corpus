# Mining toolkit

The pre-registered failure modes use the [coordination-log schema](../data/SCHEMA.md).
The runner currently calls three detectors. Each counts matching rows by `run_id`.

## Implemented

| Detector | File | Rows counted by `detect()` |
|---|---|---|
| Conflicting edits | [conflicting_edits.py](detectors/conflicting_edits.py) | `kind == "issue_updated"` and `conflict == "1"` |
| Redundant rediscovery | [redundant_rediscovery.py](detectors/redundant_rediscovery.py) | `kind == "state_changed"` and `duplicate == "1"` |
| Lock starvation | [lock_starvation.py](detectors/lock_starvation.py) | Every row with `lock_outcome == "denied"`, with no threshold or per-resource grouping |

## Planned (not yet implemented)

| Detector | Proposed file | Definition |
|---|---|---|
| Abandoned claim | `detectors/abandoned_claim.py` | lease with `lock_outcome=expired` and no later `released`/`state_changed(closed)` on the same issue by that actor |
| Label/dep churn | `detectors/churn.py` | `label_added`/`removed` (or dep add/remove) thrash on the same target by distinct actors within a window |
| Deadlock attempt | `detectors/deadlock_attempt.py` | dependency edge rejected by cycle detection (recorded as a denied dep event) |
| Race-to-close | `detectors/race_to_close.py` | concurrent `state_changed` on one issue where LWW silently drops an actor's intent |

The planned AIDev-style loader (`pr_contrast/aidev_loader.py`) would compare
what can be recovered from PR and commit history with the coordination log.

## Usage

From the repository root, with Matplotlib installed, run:

```bash
python mine/run.py --log data/coordination-log.csv --out figures
```

The command prints counts by arm and writes `figures/mining_prevalence.pdf`
and `figures/mining_table.tex`.
