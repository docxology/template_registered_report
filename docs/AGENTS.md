# AGENTS.md — docs/ for template_registered_report

Agent-facing notes for this documentation tree. The nearest authoritative
contract is [`../AGENTS.md`](../AGENTS.md); monorepo-wide rules live in
[monorepo `AGENTS.md`](https://github.com/docxology/template/blob/main/AGENTS.md). Decision-memory and
verifier-hardening rules follow the monorepo's
[decision records guide](https://github.com/docxology/template/blob/main/docs/rules/memory_and_decision_records.md), not a file shipped at this standalone root.

## Layout

- `src/registered_report/` — preregistration schema, protocol validation,
  registered analysis, deviation ledger, and figure-data logic. See
  `src/AGENTS.md` and `src/README.md`.
- `scripts/` — thin orchestrators only; business logic belongs in `src/`.
- `tests/` — zero-mock suite (`test_protocol.py`, `test_demo_study.py`,
  `test_figures.py`, and script tests for both orchestrators).
- [Manuscript](manuscript/README.md) and [its instructions](manuscript/AGENTS.md) govern that tree.
- [API](api/README.md) documents the package exports, script arguments, and
  Template integration.

## Conventions observed in this repo

- Regenerate the primary-outcome statistics and figure evidence with
  `scripts/generate_figures.py`. Regenerate the deviation and review reports
  with `scripts/generate_review_artifacts.py`. Check the prose against the
  corresponding output after running both commands.
- Confirmatory versus exploratory claim boundaries are explicit; deviations
  go through the deviation ledger, never silent prose changes.
- Keep volatile counts generated, not transcribed into prose.
- Never hand-edit `output/`; regenerate through the pipeline.

## How docs here are maintained

- Keep this tree short and factual; one file per concern.
- Measured counts belong in the monorepo's generated
  `docs/_generated/COUNTS.md`, not here.
