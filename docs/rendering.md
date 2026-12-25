# Generate evidence and render the manuscript

## Regenerate the evidence

From the standalone project root, prepare the genuine
[`research-project-template==5.3.0` SDK wheel and dev environment](../README.md#standalone-project-commands).
Run the producers with that environment:

```sh
MPLBACKEND=Agg .venv/bin/python scripts/generate_figures.py
.venv/bin/python scripts/generate_review_artifacts.py
```

The figure script executes the seeded permutation analysis, writes
`output/data/demo_analysis.json`, and generates four PNGs under
`output/figures/`. It writes the figure registry there after all declared
figures are available. To intentionally regenerate the committed reference
images, pass `--figures-dir docs/manuscript/figures`.
The review script creates the frozen registration, review packet, deviation
ledger, sensitivity findings, and adherence report in `output/reports/`.
Its `--registration` option selects the plan. The execution record and
deviation inputs come from the demonstration. The
[standalone fork guide](standalone.md) explains how to supply your own
execution evidence.

Runtime test receipts are written under `output/.pipeline/tests/` and are
local, disposable evidence; the published snapshot does not ship a
`test_results.json` or `test_results.md` copy under `output/reports/`.

## Set up the pinned renderer

The manuscript uses the
[docxology/template](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2)
renderer. Install Git, uv, [Pandoc 3.14](https://github.com/jgm/pandoc/releases/tag/3.14),
and XeLaTeX with the TeX Live packages listed in the
[renderer guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/RUN_GUIDE.md).
Install [pandoc-crossref v0.3.26b](https://github.com/lierdakil/pandoc-crossref/releases/tag/v0.3.26b)
built with Pandoc 3.14.

From a committed standalone checkout, create a detached copy inside the
renderer. At the pinned revision, the renderer root provides the required
SDK 5.3.0. The project's locked editable dependency resolves three levels
up from the detached project's path. Regenerate the evidence using the
project's Python 3.15 environment and run Template from its separate Python
3.14 environment. The nesting here qualifies the render setup. The
[standalone acceptance obligation](../README.md#standalone-project-commands)
calls for separate wheel-based evidence from an independent checkout.

```sh
set -eu
project_root="$(pwd -P)"
verification_dir="$(mktemp -d)"
renderer="$verification_dir/template"
selector="working/template_registered_report"
project_copy="$renderer/projects/$selector"

git clone https://github.com/docxology/template.git "$renderer"
git -C "$renderer" checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
mkdir -p "$renderer/projects/working"
git clone --no-hardlinks "$project_root" "$project_copy"
git -C "$project_copy" checkout --detach "$(git -C "$project_root" rev-parse HEAD)"

cd "$project_copy"
uv sync --locked --extra dev
MPLBACKEND=Agg uv run --no-sync python scripts/generate_figures.py
uv run --no-sync python scripts/generate_review_artifacts.py

cd "$renderer"
uv sync --locked --no-dev --python 3.14
uv run --no-sync python scripts/pipeline/stage_03_render.py --project "$selector"
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project "$selector"
```

The renderer resolves the numbered Markdown, `config.yaml`, preamble,
bibliography, and figures under `docs/manuscript/`. If the project already
lives inside the renderer checkout, pass its existing project selector to both
stages. Run Stage 04 with the manuscript sources
in Git's index so the provenance report can include them.

The stages write the combined PDF to `output/pdf/`, combined HTML to
`output/web/index.html`, slide PDFs to `output/slides/`, and validation and
provenance reports to `output/reports/` in the detached project copy. Check
the combined PDF and HTML for the ordered sections, formatted bibliography,
and four figures.

The fresh HTML loads its figures from `../figures/`. Keep `output/figures/`
beside `output/web/` when moving the generated reader.

## Maintain the tracked web snapshot

The [tracked combined HTML](../output/web/index.html) loads figures from
`figures/` and links to `references.bib`, both under `output/web/`. To
update the assets for pages that use this layout, copy the generated plots
and canonical bibliography alongside those pages.

```sh
mkdir -p "$project_copy/output/web/figures"
for plot in hypothesis_map analysis_dag permutation_result deviation_timeline; do
  cp "$project_copy/output/figures/$plot.png" "$project_copy/output/web/figures/"
done
cp "$project_copy/docs/manuscript/references.bib" "$project_copy/output/web/"
```
