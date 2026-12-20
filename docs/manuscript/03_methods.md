# Methods and analysis plan {#sec:methods}

[@fig:analysis_dag] shows the intended order for a registered report. The
figure command freezes the supplied registration and runs the synthetic
analysis. A separate review command validates the registration as part of its
comparison with the demonstration execution record.

![Registered-report analysis workflow, rendered from `analysis_plan_stages()` in `src/registered_report/demo_study.py`. The four blue stages — freeze registration, validate completeness, collect/simulate data, and execute the registered analysis — lock before results are revealed (dashed boundary). The two purple stages — compare to plan and build the deviation ledger, then interpret confirmatory claims — run only afterwards. The `locks_before_results` flag controls grouping in this diagram.](figures/analysis_dag.png){#fig:analysis_dag}

## Frozen registration

`freeze_registration` requires the declared current schema for a new draft,
deep-copies its content, and stamps a canonical SHA-256 hash over the sorted-key
JSON encoding. An already frozen record retains its original schema, content
and hash after verification. `persist_frozen_registration` creates a new record
exclusively, preserves an identical existing record, and refuses replacement
of changed frozen intent or writes through symlinked paths.
`validate_registration` then checks that `title`, `version`, `hypotheses`,
`outcomes`, `exclusion_rules`, and `analysis_plan` are present; that each
hypothesis has a unique `id` and a `claim`; that each outcome supplies `name`,
`measure`, and `analysis`; and that `analysis_plan.primary_model` is set. A missing
`seed`, stage, or ethics-review record produces a warning. Validation of the
demonstration registration returns no findings.

## Registered analysis plan

The analysis plan is fixed before execution:

- **Primary model** — a two-sided label-permutation test on the group mean
  difference.
- **Significance threshold** — `alpha = 0.05`.
- **Seed** — `20260709`, used for both data synthesis and the permutation
  schedule so the result is reproducible.
- **Permutations** — the demonstration runner defaults to `2000` label shuffles. The two-sided p-value uses the
  add-one correction `(k + 1) / (permutations + 1)` and is therefore strictly
  positive.

## Deterministic demonstration data

Because this is a template, the “data collection” stage is a seeded synthetic
generator (`generate_demo_dataset`), **not** a real study. It draws `n = 24`
control observations from `Normal(0, 1)` and `n = 24` treatment observations
from `Normal(0.8, 1)` using a single seeded generator, so the entire dataset is
a pure function of the plan seed. `run_registered_analysis` reads the seed and
`alpha` from the supplied registration. It executes the demonstration
permutation test and records the model label from that registration. The runner
uses its keyword arguments for sample size, effect, and shuffle count.
`output/data/demo_analysis.json` records the executed primary-outcome statistics
reported in [Section @sec:results].

For an observed-data study, supply a study-specific runner that implements its
registered model, exclusions, and parameters. Keep the frozen plan and pass
the actual execution record to the review comparison before interpretation.
