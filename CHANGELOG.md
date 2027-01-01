# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed
- `mine/README.md` lists only implemented detectors, with definitions matching the code (#3).
- `mine/run.py` reports missing CSV columns instead of crashing with KeyError (#4).

### Added
- `data/SCHEMA.md` documents the columns of the shipped T1 coordination log (#2).
- Coordination-log dataset for *Before the Pull Request: Mining Multi-Agent
  Coordination* (arXiv:2606.19616), with a datasheet and `MANIFEST.toml`.
- Pre-registered mining toolkit (`mine/`) with three failure-mode detectors.
  PR-contrast analysis is planned.
- Plotting script and Makefile for the coordination figures (`scripts/`).

[Unreleased]: https://github.com/sarkar-dipankar/grite-corpus/commits/master
