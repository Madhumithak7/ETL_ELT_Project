"""Checks that every relative link in the Markdown files points to a real file."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_relative_links_exist():
    broken = []
    for md in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", md.read_text(encoding="utf-8")):
            if not (md.parent / target).exists():
                broken.append(f"{md.relative_to(ROOT)} -> {target}")
    assert not broken, "\n".join(broken)
