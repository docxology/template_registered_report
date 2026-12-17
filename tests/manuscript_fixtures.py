from __future__ import annotations

from pathlib import Path

from infrastructure.core.project_paths import resolve_source_manuscript_dir


def require_manuscript_dir(project_root: Path) -> Path:
    """Find the populated manuscript used by the renderer and prose tests."""
    manuscript_dir = resolve_source_manuscript_dir(project_root)
    if not (manuscript_dir / "00_abstract.md").is_file():
        raise FileNotFoundError(
            f"Required manuscript fixture 00_abstract.md is missing from {manuscript_dir}. "
            f"Looked for a manuscript in {project_root / 'manuscript'} and "
            f"{project_root / 'docs' / 'manuscript'}."
        )
    return manuscript_dir
