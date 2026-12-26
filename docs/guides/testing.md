# Testing

The test suite is part of the tracked source and should run offline with real files or deterministic fixtures.

```bash
uv sync --locked --extra dev
uv run --no-sync pytest tests/ -q
```

## Related gates

```bash
MPLBACKEND=Agg uv run python scripts/generate_figures.py
uv run python scripts/generate_review_artifacts.py
```

See [../verification.md](../verification.md) for expected scope and
[../manuscript/README.md](../manuscript/README.md) for manuscript checks.
