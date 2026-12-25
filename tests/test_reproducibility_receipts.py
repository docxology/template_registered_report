"""Checks that committed receipts describe the current repository contents."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT_DIR = PROJECT_ROOT / "docs" / "manuscript"
REPORTS_DIR = PROJECT_ROOT / "output" / "reports"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_artifact_manifest_hashes_match_current_files() -> None:
    manifest = _load_json(REPORTS_DIR / "artifact_manifest.json")
    entries = manifest["entries"]
    assert entries
    for entry in entries:
        path = PROJECT_ROOT / entry["path"]
        data = path.read_bytes()
        assert entry["sha256"] == hashlib.sha256(data).hexdigest(), entry["path"]
        assert entry["size_bytes"] == len(data), entry["path"]


def test_manuscript_provenance_matches_current_sources_and_render() -> None:
    expected_sections = sorted(path for path in MANUSCRIPT_DIR.glob("[0-9][0-9]_*.md"))
    assert len(expected_sections) == 8
    expected_hashes = {path: _sha256(path) for path in expected_sections}

    for receipt_name in ("rendered_provenance.json", "manuscript_composition.json"):
        receipt = _load_json(REPORTS_DIR / receipt_name)
        consumed = receipt.get("consumed_manuscript", receipt.get("ordered_inputs"))
        assert consumed
        assert len(consumed) == len(expected_sections)
        for entry in consumed:
            source_path = entry["source_path"] if "source_path" in entry else entry["path"]
            expected_prefix = "docs/manuscript/"
            assert source_path.startswith(expected_prefix), receipt_name
            path = PROJECT_ROOT / source_path
            recorded_hash = entry.get("sha256", entry.get("source_sha256"))
            assert recorded_hash == expected_hashes[path], f"{receipt_name}: {source_path}"

    composition = _load_json(REPORTS_DIR / "manuscript_composition.json")
    combined_path = PROJECT_ROOT / composition["combined_path"]
    assert composition["combined_sha256"] == _sha256(combined_path)
    assert composition["combined_size_bytes"] == combined_path.stat().st_size
    combined = combined_path.read_text(encoding="utf-8")
    for section in expected_sections:
        assert section.read_text(encoding="utf-8").strip() in combined, section.name

    provenance = _load_json(REPORTS_DIR / "rendered_provenance.json")
    for evidence in provenance["evidence_files"].values():
        path = PROJECT_ROOT / evidence["path"]
        assert evidence["sha256"] == _sha256(path), evidence["path"]
        assert evidence["size_bytes"] == path.stat().st_size, evidence["path"]


def test_validation_report_counts_match_current_output_tree() -> None:
    statistics = _load_json(REPORTS_DIR / "output_statistics.json")
    report = _load_json(REPORTS_DIR / "validation_report.json")

    reported_statistics = report["output_statistics"]["detailed_validation"]["file_counts"]
    for directory in ("pdf", "web", "slides", "figures", "data"):
        actual_count = sum(
            path.is_file() for path in (PROJECT_ROOT / "output" / directory).rglob("*")
        )
        assert statistics["directories"][directory]["file_count"] == actual_count, directory
        assert reported_statistics[directory] == actual_count, directory
    assert reported_statistics["reports"] == statistics["directories"]["reports"]["file_count"]


def test_disposable_test_results_are_not_shipped() -> None:
    assert not (REPORTS_DIR / "test_results.json").exists()
    assert not (REPORTS_DIR / "test_results.md").exists()


@pytest.mark.parametrize(
    ("rendered_file", "required_text"),
    [
        ("output/web/_combined_manuscript.md", ("not output from", "linear_model")),
        ("output/web/index.html", ("not output from", "linear_model")),
        ("output/web/manuscript__05_deviations.html", ("not output from", "linear_model")),
        ("output/web/manuscript__06_discussion.html", ("raises", "ValueError")),
        ("output/web/manuscript__99_references.html", ("docs/manuscript/references.bib",)),
    ],
)
def test_rendered_snapshot_contains_current_claims_and_standalone_paths(
    rendered_file: str, required_text: tuple[str, ...]
) -> None:
    text = (PROJECT_ROOT / rendered_file).read_text(encoding="utf-8")
    assert "projects/templates/template_registered_report/manuscript/" not in text
    for snippet in required_text:
        assert snippet in text, (rendered_file, snippet)
