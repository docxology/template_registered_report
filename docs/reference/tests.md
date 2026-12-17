# tests - template_registered_report

Real-data, no-mock tests cover the following:

- `test_protocol.py` — registration freezing, section validation, deviation
  classification, sensitivity-table checks, review packets, and analysis-plan
  drift; plus prose-binding tests for the manuscript's sensitivity row and
  deviation ledger, and a test that the committed review artifacts under
  `output/reports/` equal a fresh deterministic regeneration.
- `test_demo_study.py` — the deterministic demonstration study, grouped into
  `TestDemoDataset`, `TestPermutationTest`, `TestRegisteredAnalysis`, and
  `TestDiagramData`. These pin the seeded statistics the manuscript quotes and
  assert the executed summary matches the committed
  `output/data/demo_analysis.json` artifact when present.
- `test_figures.py` — deterministic figure rendering: each plot writes a real,
  non-empty PNG, and `render_all_figures` is byte-stable across runs.
- `test_generate_figures_script.py` — script-level integration: asset
  generation writes a validator-compatible registry, an incomplete render set
  cannot publish a registry, and the validator rejects a deleted registered
  figure.

- `test_generate_review_artifacts_script.py` — verifies the command-line
  entry point, checks parity with direct library computation, and exercises a
  missing-registration failure.

See [standalone setup and tests](../../README.md#standalone-project-commands) for the coverage command.

The suite uses the SDK to resolve the tracked manuscript in both repository
layouts. Figure integration tests retain the resolved path in their temporary
project copies. The resolver tests cover root layout precedence, the exported
layout, and failure when the required manuscript is absent.
