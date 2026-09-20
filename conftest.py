"""Make the repository root importable when pytest collects the test suite.

Tests import from the top-level ``src`` package (e.g.
``from src.eval_runner import ...``). pytest does not add the repo root to
``sys.path`` on its own, which broke collection in CI
(``ModuleNotFoundError: No module named 'src'``). This conftest inserts the
repo root explicitly so the suite collects regardless of how pytest is
invoked.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
