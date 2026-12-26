# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Standalone `uv lock` / `uv sync --locked` now resolve
  `research-project-template` from the pinned `docxology/template` git tag
  (`v5.3.0`) instead of a checkout-relative `../../..` editable path that
  failed in any standalone clone.
- `TODO.md` documentation links now point at the public `docxology/template`
  repository instead of nonexistent `../../../docs/...` paths.

### Added

- This changelog, recording the intended `0.2.0` work since the published
  `0.1.0` release.

## [0.1.0] - 2026-07-10

### Added

- Initial published release of the registered-report exemplar: frozen
  registration, deviation ledger, protocol validation, demo study,
  figures, and manuscript sources.
