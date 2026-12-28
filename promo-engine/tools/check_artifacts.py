"""Every AC in the PRD must be claimed by at least one story.

An acceptance criterion nobody built to is a criterion nobody tested.
This is the artifact equivalent of a failing test, and it takes 30 lines.
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRD = ROOT / "docs" / "prd.md"
STORIES = sorted((ROOT / "docs" / "stories").glob("*.md"))

AC = re.compile(r"\bAC-(\d+)\b")


def main() -> int:
    if not PRD.exists():
        print("no docs/prd.md - run /pm first")
        return 1
    in_prd = set(AC.findall(PRD.read_text(encoding="utf-8")))
    claimed: set[str] = set()
    for s in STORIES:
        claimed |= set(AC.findall(s.read_text(encoding="utf-8")))

    print(f"PRD defines   : {sorted(in_prd) or 'none'}")
    print(f"Stories claim : {sorted(claimed) or 'none'}")
    orphan = sorted(in_prd - claimed)
    invented = sorted(claimed - in_prd)
    if orphan:
        print(f"!! in the PRD but in no story : {orphan}")
    if invented:
        print(f"!! in a story but not the PRD : {invented}")
    if not STORIES:
        print("!! no stories found")
        return 1
    return 1 if (orphan or invented) else 0


if __name__ == "__main__":
    sys.exit(main())
