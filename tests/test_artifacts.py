"""The method has a guardrail too: the artifacts must agree."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_every_acceptance_criterion_is_claimed_by_a_story():
    r = subprocess.run([sys.executable, str(ROOT / "tools" /
                                            "check_artifacts.py")],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
