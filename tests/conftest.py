from __future__ import annotations

import sys
from pathlib import Path

import pytest

from .manuscript_fixtures import require_manuscript_dir

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC = PROJECT_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


@pytest.fixture(scope="session")
def manuscript_dir() -> Path:
    return require_manuscript_dir(PROJECT_ROOT)
