import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

STORES = ["Denver", "Phoenix", "Seattle"]


@pytest.fixture(scope="session", autouse=True)
def seeded_db():
    subprocess.run([sys.executable, str(ROOT / "data" / "seed.py")],
                   check=True, capture_output=True)
