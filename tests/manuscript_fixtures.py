from __future__ import annotations

from pathlib import Path


def require_manuscript_dir(project_root: Path) -> Path:
    """Find the populated manuscript used by the renderer and prose tests.

    Standalone checkouts ship the manuscript under ``docs/manuscript``;
    bundled monorepo copies may still use a top-level ``manuscript`` directory.
    """
    candidates = (project_root / "docs" / "manuscript", project_root / "manuscript")
    for manuscript_dir in candidates:
        if (manuscript_dir / "00_abstract.md").is_file():
            return manuscript_dir
    raise FileNotFoundError(
        f"Required manuscript fixture 00_abstract.md is missing from "
        f"{candidates[0]} (and {candidates[1]})."
    )
