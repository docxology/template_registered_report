# Registered report interfaces

This exemplar uses a synthetic, seeded two-group demonstration. It exposes
Python imports and two checkout-local scripts. Follow the
[standalone setup](../../README.md#standalone-project-commands) for the
genuine Template SDK and the [rendering guide](../rendering.md) for the
pinned manuscript pipeline.

## Freeze and review a registration

The [package initializer](../../src/registered_report/__init__.py) exposes
the protocol and demonstration interfaces below. The
[example registration](../../data/example_registration.json) documents a
complete fixture in the current schema.

| Export | Contract |
| --- | --- |
| [`REGISTRATION_SCHEMA_VERSION`, `registration_hash`, `freeze_registration`](../../src/registered_report/protocol.py) | The current draft schema is `template-registered-report/2`. The hash is SHA-256 of the canonical JSON for the supplied payload. For a frozen record, the binding covers the payload excluding its `registration_hash` field. Freezing copies a current draft and adds its hash, or verifies and preserves an already-frozen supported record. |
| [`validate_registration` and `RegistrationFinding`](../../src/registered_report/protocol.py) | Return a tuple of findings with severity, code, and message. Checks cover required sections, hypotheses, outcomes, analysis plan, stage and ethics metadata, and the hash when present. Call validation to check those sections in addition to freezing. |
| [`compare_analysis_to_registration` and `RegistrationReport`](../../src/registered_report/protocol.py) | Compare an execution mapping containing outcomes and primary model to the registration and optional deviations. The report exposes validity, integrity score, registration hash, and findings. |
| [`build_deviation_ledger` and `DeviationLedgerRow`](../../src/registered_report/protocol.py) | Return rows identifying a change, its target, registration/documentation flags, rationale, and severity. |
| [`validate_sensitivity_table`](../../src/registered_report/protocol.py) | Require `name`, `target`, `model`, and `decision`. Check whether the target is a registered outcome or the primary model and whether the decision is supported. The model field is required metadata. The function performs row validation. |
| [`build_review_packet`](../../src/registered_report/protocol.py) | Return separate confirmatory and exploratory outcome lists, deviation rows, sensitivity rows, findings, and validity. When no sensitivity rows are passed, the function uses the registered table if present. |
| [`build_publication_receipt`](../../src/registered_report/protocol.py) | Construct a receipt only when the supplied owner approval fields are complete, the status is approved, and the supplied digest matches the authority receipt. It checks those supplied fields without contacting a publication service. |

The [review generator](../../scripts/generate_review_artifacts.py) uses the
module-level `persist_frozen_registration` helper to retain existing bytes
for a matching valid record. Use a new versioned output directory when
registration intent changes.

## Run the demonstration and render figures

| Export | Contract |
| --- | --- |
| [`DemoDataset`, `generate_demo_dataset`, and `mean`](../../src/registered_report/demo_study.py) | Generate the seeded synthetic control and treatment samples and calculate a sample mean. |
| [`PermutationResult`, `permutation_null_distribution`, `run_permutation_test`](../../src/registered_report/demo_study.py) | Compute the shuffled null distribution or return the two-sided label-permutation result with observed difference, group means, p-value, and extreme-shuffle count. |
| [`run_registered_analysis`](../../src/registered_report/demo_study.py) | Return the first registered outcome, seed, alpha, model label, and executed synthetic statistics as JSON-compatible data. Only `permutation_test` is implemented; any other `analysis_plan.primary_model` raises `ValueError` instead of executing. |
| [`HypothesisOutcomeEdge` and `hypothesis_outcome_map`](../../src/registered_report/demo_study.py) | Describe the hypothesis-to-outcome-to-model links for the hypothesis figure. |
| [`AnalysisStage` and `analysis_plan_stages`](../../src/registered_report/demo_study.py) | Return the ordered analysis-plan stages used in the DAG figure. |
| [`TimelineEvent` and `deviation_timeline`](../../src/registered_report/demo_study.py) | Describe the deviation events used in the timeline figure. |

The [figure submodule](../../src/registered_report/figures.py) exports
`FIGURE_REGISTRY_SCHEMA`, `REGISTERED_REPORT_FIGURE_SPECS`, and the
`RegisteredReportFigureSpec` record for figure identity and accessibility
metadata. `build_accessible_figure_specs` derives descriptions from the
registration and executed summary. `plot_analysis_dag`,
`plot_deviation_timeline`, `plot_hypothesis_map`, and
`plot_permutation_result` each write one PNG. `render_all_figures` returns
the generated paths by figure name.

## Script and Template boundaries

- [`generate_figures.py`](../../scripts/generate_figures.py) accepts
  `--registration`, `--figures-dir`, `--output-figures-dir`, and `--data-dir`.
  It runs the synthetic analysis, publishes a complete figure set and its
  registry through the SDK, and writes `demo_analysis.json`. With no overrides
  it writes PNGs and the registry to `output/figures/` and the summary to
  `output/data/`. An explicit `--figures-dir` selects the initial plot
  destination before publication into the output figure directory.
- [`generate_review_artifacts.py`](../../scripts/generate_review_artifacts.py)
  accepts `--registration` and `--output-dir`. It checks the supplied plan
  against the script's demonstration execution and deviations, generating the
  frozen registration, review packet, deviation ledger, sensitivity findings,
  and adherence report. It returns status 2 for a rejected freeze or invalid
  packet. An invalid packet can still leave diagnostics for review.

The [source map](../reference/implementation.md) assigns logic to the package
and file handling to the scripts. The [Template build](../rendering.md) uses an
isolated source checkout to render and validate the manuscript from generated
evidence.
