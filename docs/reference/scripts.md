# scripts - template_registered_report

Thin orchestrators. All computation is imported from `src/registered_report/`;
these scripts only handle seeded layout and file I/O. Use the [rendering guide](../rendering.md) for the shared pipeline.

`generate_figures.py` executes the registered analysis on deterministic
demonstration data. From the [configured standalone checkout](../../README.md#standalone-project-commands),
it writes the four figures and the registry to `output/figures/`, and the
executed analysis to `output/data/demo_analysis.json`:

```bash
MPLBACKEND=Agg .venv/bin/python scripts/generate_figures.py
```

`generate_review_artifacts.py` creates deterministic registered-report review
artifacts from `data/example_registration.json`: frozen registration, review
packet, deviation ledger, sensitivity findings, and adherence report.

```bash
.venv/bin/python scripts/generate_review_artifacts.py
```
