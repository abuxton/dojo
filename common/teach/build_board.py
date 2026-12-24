#!/usr/bin/env python3
"""Build and check the Dojo umbrella board.

Every course folder holds a course.json manifest. This script:

  1. finds every course.json in the repo,
  2. checks each one (required keys, every file it names exists),
  3. checks every relative link in course HTML and Markdown, and in the board,
  4. writes index.html at the repo root: one card per course, grouped by subject.

Usage, from anywhere in the repo:

  python3 common/teach/build_board.py          # check, then write index.html
  python3 common/teach/build_board.py --check  # check only; fail if index.html is stale

Standard library only. Exit code 1 on any problem.
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {".git", "node_modules", ".venv", "target", "tmp", "__pycache__", "dist"}
COURSE_KEYS = {"title", "subject", "summary", "mission", "mission_status", "lessons"}
LESSON_KEYS = {"id", "title", "file", "summary"}
LINK_RE = {
    ".html": re.compile(r'(?:href|src)="([^"]+)"'),
    ".md": re.compile(r"\]\(([^)\s]+)\)"),
}


def repo_root():
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit("Run this inside the dojo git repository.")
    return out.stdout.strip()


def find_manifests(root):
    found = []
    for here, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        if "course.json" in files and here != root:
            found.append(os.path.join(here, "course.json"))
    return found


def load_course(path, root, problems):
    rel = os.path.relpath(path, root)
    try:
        with open(path) as f:
            course = json.load(f)
    except json.JSONDecodeError as err:
        problems.append(f"{rel}: not valid JSON ({err})")
        return None
    missing = COURSE_KEYS - course.keys()
    if missing:
        problems.append(f"{rel}: missing keys {sorted(missing)}")
        return None
    if course["mission_status"] not in ("draft", "confirmed"):
        problems.append(f"{rel}: mission_status must be 'draft' or 'confirmed'")
    folder = os.path.dirname(path)
    course["_dir"] = os.path.relpath(folder, root)

    def must_exist(p, what):
        if not os.path.exists(os.path.join(folder, p)):
            problems.append(f"{rel}: {what} '{p}' does not exist")

    must_exist(course.get("readme", "README.md"), "readme")
    for name in ("MISSION.md", "RESOURCES.md", "NOTES.md"):
        must_exist(name, "teach file")
    ids = []
    for lesson in course["lessons"]:
        lmiss = LESSON_KEYS - lesson.keys()
        if lmiss:
            problems.append(f"{rel}: lesson {lesson.get('id', '?')} missing keys {sorted(lmiss)}")
            continue
        ids.append(lesson["id"])
        must_exist(lesson["file"], f"lesson {lesson['id']} file")
        for code in lesson.get("code", []):
            must_exist(code, f"lesson {lesson['id']} code")
    if ids != sorted(ids) or len(set(ids)) != len(ids):
        problems.append(f"{rel}: lesson ids must be unique and in order, got {ids}")
    for ref in course.get("reference", []):
        must_exist(ref["file"], "reference")
    return course


def check_links(files, root, problems):
    for path in files:
        ext = os.path.splitext(path)[1]
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for target in LINK_RE[ext].findall(text):
            if re.match(r"^(https?:|mailto:|#|data:)", target):
                continue
            target = target.split("#")[0].split("?")[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                problems.append(f"{os.path.relpath(path, root)}: broken link '{target}'")


def course_files(course, root):
    base = os.path.join(root, course["_dir"])
    out = []
    for here, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        rel = os.path.relpath(here, base)
        top = rel.split(os.sep)[0]
        for name in files:
            ext = os.path.splitext(name)[1]
            # Only the teach files: lessons, reference, records, and the top-level docs
            if ext == ".html" and top in ("lessons", "reference"):
                out.append(os.path.join(here, name))
            elif ext == ".md" and (rel == "." or top == "learning-records"):
                out.append(os.path.join(here, name))
    return out


def render(board, courses):
    e = html.escape
    by_group = {}
    for c in courses:
        by_group.setdefault(c["subject"], []).append(c)
    order = board.get("groups", []) + sorted(g for g in by_group if g not in board.get("groups", []))
    total = sum(len(c["lessons"]) for c in courses)
    parts = [f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(board['title'])}</title>
<link rel="stylesheet" href="common/teach/assets/style.css">
</head>
<body class="board">
<main>
<!-- Generated by common/teach/build_board.py from each course's course.json. Do not edit by hand. -->
<header class="lesson">
  <div class="kicker">Dojo · {len(courses)} courses · {total} lessons</div>
  <h1>{e(board['title'])}</h1>
  <p class="lede">{e(board['lede'])}</p>
</header>
"""]
    if board.get("tracks"):
        parts.append("<h2>Tracks</h2>\n<ul>\n")
        for t in board["tracks"]:
            parts.append(f'  <li><a href="{e(t["file"])}">{e(t["title"])}</a>: {e(t["summary"])}</li>\n')
        parts.append("</ul>\n")
    for group in order:
        if group not in by_group:
            continue
        parts.append(f'<section class="board-group">\n<h2>{e(group)}</h2>\n<div class="cards">\n')
        for c in sorted(by_group[group], key=lambda c: c["title"].lower()):
            d = c["_dir"]
            readme = f'{d}/{c.get("readme", "README.md")}'
            parts.append(f'<article class="card">\n  <h3><a href="{e(readme)}">{e(c["title"])}</a></h3>\n')
            parts.append(f'  <p class="summary">{e(c["summary"])}</p>\n  <ol>\n')
            for l in c["lessons"]:
                parts.append(f'    <li><a href="{e(d + "/" + l["file"])}">{e(l["title"])}</a></li>\n')
            parts.append("  </ol>\n  <div class=\"meta\">")
            parts.append(f'<a href="{e(d)}/MISSION.md">Mission</a>')
            if c["mission_status"] == "draft":
                parts.append('<span class="badge draft">mission draft</span>')
            for r in c.get("reference", []):
                parts.append(f'<a href="{e(d + "/" + r["file"])}">{e(r["title"])}</a>')
            parts.append(f'<span>{len(c["lessons"])} lessons</span></div>\n</article>\n')
        parts.append("</div>\n</section>\n")
    parts.append(f"""
<div class="ask"><strong>Learning here?</strong> Open a course folder with your agent and run <code>/teach</code>. Tell it how a lesson went: it writes a learning record and pitches the next lesson. How the board and courses fit together: <a href="AGENTS.md">AGENTS.md</a>.</div>
</main>
</body>
</html>
""")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="check only; fail if index.html is out of date")
    args = ap.parse_args()

    root = repo_root()
    with open(os.path.join(root, "common/teach/board.json")) as f:
        board = json.load(f)
    problems = []
    courses = [c for c in (load_course(p, root, problems) for p in find_manifests(root)) if c]
    for c in courses:
        if c["subject"] not in board.get("groups", []):
            problems.append(f"{c['_dir']}/course.json: subject '{c['subject']}' is not in board.json groups")

    files = [f for c in courses for f in course_files(c, root)]
    files += [os.path.join(root, t["file"]) for t in board.get("tracks", [])]
    check_links(files, root, problems)

    page = render(board, courses)
    index = os.path.join(root, "index.html")
    if args.check:
        current = open(index).read() if os.path.exists(index) else ""
        if current != page:
            problems.append("index.html is out of date: run python3 common/teach/build_board.py")
    if not problems and not args.check:
        with open(index, "w") as f:
            f.write(page)
    check_links([index], root, problems) if os.path.exists(index) else None

    lessons = sum(len(c["lessons"]) for c in courses)
    if problems:
        print(f"✗ {len(problems)} problem(s):", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        sys.exit(1)
    print(f"✓ {len(courses)} courses, {lessons} lessons, {len(files)} files checked" + ("" if args.check else ", index.html written"))


if __name__ == "__main__":
    main()
