# grite-corpus

[![License](https://img.shields.io/github/license/sarkar-dipankar/grite-corpus)](LICENSE)

The coordination-log dataset and pre-registered mining toolkit behind
**"Before the Pull Request: Mining Multi-Agent Coordination"**
([arXiv:2606.19616](https://arxiv.org/abs/2606.19616)).

Autonomous coding agents now open millions of pull requests, yet PR-level
telemetry cannot see *how* concurrent agents coordinate before the PR. This
corpus captures that pre-PR process — task claims, locks, edits, dependencies —
recorded as [grite](https://github.com/neul-labs/grite)'s append-only
coordination log, plus the failure-mode detectors that mine it.

## Contents

| Path | What |
|---|---|
| `data/coordination-log.csv` | The coordination-log dataset, tidy one-row-per-event |
| `data/SCHEMA.md` | Canonical schema (the `grite export --format coordination-log` format) |
| `data/DATASHEET.md` | Datasheet (Gebru et al., *Datasheets for Datasets*) |
| `mine/` | Pre-registered failure-mode detectors (lock starvation, redundant rediscovery, conflicting edits, …) + an AIDev-style PR-contrast loader |
| `scripts/` | Analysis + figure regeneration |
| `MANIFEST.toml` | Reproducibility pin: grite commit + seeds + dataset version |

## Status (read this)

The committed `data/coordination-log.csv` is the **synthetic tier-T1 showcase** —
the `coordination_sim` grid (coordination arms × scenarios × agent counts ×
seeds). The frozen **tier-T2** agent-in-the-loop dataset (≥2 LLM-agent vendors on
real OSS repos) is released on paper finalization; see `data/DATASHEET.md`. The
detectors are **identical** across T1 and T2 and are **pre-registered** here
(definitions fixed before measurement) to avoid p-hacking.

## Use

```bash
python mine/run.py --log data/coordination-log.csv --out figures
```

## Tests

From the repository root, run `python -m pytest -q` with pytest installed.
The tests use small hand-written event sequences and the bundled synthetic
CSV. They do not require a network connection or Matplotlib.

## Links

- Paper: [arXiv:2606.19616](https://arxiv.org/abs/2606.19616)
- Tool: [github.com/neul-labs/grite](https://github.com/neul-labs/grite)
- Live demo (runs the real grite): [huggingface.co/spaces/neullabs/grite](https://huggingface.co/spaces/neullabs/grite)

## Releasing

To cut a release:

1. Move the entries under `## [Unreleased]` in [CHANGELOG.md](CHANGELOG.md) into a new `## [X.Y.Z] - YYYY-MM-DD` section and add its compare link.
2. Tag that commit `vX.Y.Z` and push the tag: `git tag vX.Y.Z && git push origin vX.Y.Z`.

The release workflow then creates the GitHub Release with that CHANGELOG section as its notes. It fails if the section is missing.

## License

MIT.
