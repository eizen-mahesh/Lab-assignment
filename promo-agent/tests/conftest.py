import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session", autouse=True)
def seeded_db():
    """Rebuild the database once per session so a test run never depends on
    what a previous exercise left behind."""
    subprocess.run([sys.executable, str(ROOT / "data" / "seed.py")],
                   check=True, capture_output=True)
