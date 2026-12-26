# Getting started

A public exemplar for registered reports, preregistration, replication, and robustness-audit workflows that keeps plans, frozen hypotheses, deviations, and post-run claims auditable.

## Setup

```bash
uv sync --locked --extra dev
```

## First checks

```bash
uv run --no-sync pytest tests/ -q
```

Read [../verification.md](../verification.md) for every gate and what it proves, [../repository-standard.md](../repository-standard.md) for the repository contract, and the [documentation index](../documentation-index.md) for all documents.
