# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Detect outdated manuscript renders after changes to the configuration or bibliography.
- Compare the unrounded permutation p-value with the preregistered alpha in
  both the analysis and figure replay. Keep six decimal places in the summary.

## [0.2.0] - 2026-12-26

### Fixed

- Standalone `uv lock` / `uv sync --locked` now resolve
  `research-project-template` from the pinned `docxology/template` git tag
  (`v5.3.0`) instead of a checkout-relative `../../..` editable path that
  failed in any standalone clone.
- `TODO.md` documentation links now point at the public `docxology/template`
  repository instead of nonexistent `../../../docs/...` paths.

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment at `0.2.0`.

## [0.1.0] - 2026-07-10

### Added

- Initial published release of the registered-report exemplar: frozen
  registration, deviation ledger, protocol validation, demo study,
  figures, and manuscript sources.
