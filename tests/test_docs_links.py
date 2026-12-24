"""Local Markdown link integrity for standalone documentation."""

from __future__ import annotations

import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
DOC_FILES = (
    PROJECT_ROOT / "README.md",
    PROJECT_ROOT / "STANDALONE.md",
    PROJECT_ROOT / "AGENTS.md",
    *sorted((PROJECT_ROOT / "docs").rglob("*.md")),
)


def _local_link_targets(path: Path) -> list[str]:
    text = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
    targets: list[str] = []
    for raw in LINK_RE.findall(text):
        target = raw.split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#", "<")):
            continue
        targets.append(target)
    return targets


def test_standalone_documentation_has_no_unresolved_local_links() -> None:
    missing: list[str] = []
    for path in DOC_FILES:
        for target in _local_link_targets(path):
            if not (path.parent / target).resolve().exists():
                missing.append(f"{path.relative_to(PROJECT_ROOT)} -> {target}")

    assert missing == []
