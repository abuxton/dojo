"""Count what ECC ships, and how much of it Claude has to read before you ask anything.

Run from ecc/, after exercises/sandbox.sh has downloaded the package:
    python3 exercises/0001_surfaces.py
"""
import re
import sys
from pathlib import Path

ECC = Path(__file__).resolve().parents[1] / "tmp/npm/node_modules/ecc-universal"
SURFACES = {
    "skills": "skills/*/SKILL.md",
    "agents": "agents/*.md",
    "commands": "commands/*.md",
    "rules": "rules/*/*.md",
}


def description(text):
    """The description in the front matter at the top of the file."""
    front = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    found = front and re.search(r"^description:\s*(.*?)(?=^\S|\Z)", front[1], re.S | re.M)
    return found[1].strip() if found else ""


if not ECC.is_dir():
    sys.exit("Run exercises/sandbox.sh ecc --help first, to download the package.")

print(f"{'surface':<10}{'files':>6}{'descriptions':>14}{'everything':>12}   (characters)")
for name, pattern in SURFACES.items():
    texts = [p.read_text(encoding="utf-8") for p in sorted(ECC.glob(pattern))]
    short = sum(len(description(t)) for t in texts)
    print(f"{name:<10}{len(texts):>6}{short:>14,}{sum(map(len, texts)):>12,}")
