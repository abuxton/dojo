"""Count the lessons in each Dojo course, from the course.json files."""

import json
from pathlib import Path


def dojo_root():
    """Walk up from this file to the folder that holds the Dojo's board."""
    for folder in Path(__file__).resolve().parents:
        if (folder / "common/teach/board.json").exists():
            return folder
    raise FileNotFoundError("Run this from a copy inside the dojo repository.")


def load_courses():
    """Every course.json, as a list of dictionaries."""
    root = dojo_root()
    files = [*root.glob("*/course.json"), *root.glob("*/*/course.json")]
    return [json.loads(file.read_text(encoding="utf-8")) for file in files]


def lessons_per_course(courses):
    """(title, number of lessons) pairs, in alphabetical order."""
    counts = [(course["title"], len(course["lessons"])) for course in courses]
    return sorted(counts)
