# References {#sec:references}

The bibliography lives in [`docs/manuscript/references.bib`](references.bib) and
is read by Pandoc during PDF rendering. Every `[@key]` citation in the manuscript
is resolved against that file, so the reference list below is generated from the
cited entries rather than maintained by hand.

The standalone checkout does not install the monorepo's `infrastructure`
package, so it cannot run the citation validator directly. From the
`docxology/template` monorepo root only, validate the bibliography with:

```bash
uv run python -m infrastructure.reference.citation.cli validate \
    projects/templates/template_registered_report/docs/manuscript/references.bib --strict
```
