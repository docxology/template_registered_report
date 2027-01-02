"""Verify the offline manuscript render uses the current inputs."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_manuscript.py"


@pytest.mark.parametrize(
    ("changed_input", "check_name"),
    [("config.yaml", "config"), ("references.bib", "bibliography")],
)
def test_check_render_rejects_changes_to_recorded_inputs(
    tmp_path: Path, changed_input: str, check_name: str
) -> None:
    manuscript = tmp_path / "docs" / "manuscript"
    manuscript.mkdir(parents=True)
    (manuscript / "figures").mkdir()
    config = (
        "paper: {title: Fixture, version: '1.0'}\n"
        "authors: [{name: Test Author}]\n"
        "publication: {status: draft}\n"
        "files: [a.md, b.md]\n"
    )
    bibliography = "@misc{fixture, title={Synthetic reference}}\n"
    (manuscript / "config.yaml").write_text(config, encoding="utf-8")
    (manuscript / "references.bib").write_text(bibliography, encoding="utf-8")
    (manuscript / "README.md").write_text("# Fixture\n", encoding="utf-8")
    (manuscript / "a.md").write_text("# Section A\n\nFirst section.\n", encoding="utf-8")
    (manuscript / "b.md").write_text("# Section B\n\nSecond section.\n", encoding="utf-8")
    output = tmp_path / "rendered"

    def run(option: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(tmp_path), "--output-dir", str(output), option],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )

    rendered = run("--render")
    assert rendered.returncode == 0, rendered.stderr
    fresh = run("--check-render")
    assert fresh.returncode == 0, fresh.stdout

    changed = (
        config.replace("files: [a.md, b.md]", "files: [b.md, a.md]")
        if changed_input == "config.yaml"
        else bibliography.replace("Synthetic reference", "Revised reference")
    )
    (manuscript / changed_input).write_text(changed, encoding="utf-8")
    stale = run("--check-render")
    assert stale.returncode == 1, stale.stdout
    assert f"[FAIL] manuscript.render.{check_name}: {changed_input}" in stale.stdout

    rerendered = run("--render")
    assert rerendered.returncode == 0, rerendered.stderr
    current = run("--check-render")
    assert current.returncode == 0, current.stdout
    if changed_input == "config.yaml":
        combined = (output / "_combined_manuscript.md").read_text(encoding="utf-8")
        assert combined.index("# Section B") < combined.index("# Section A")
