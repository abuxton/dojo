#!/usr/bin/env python3
"""Build and check the Dojo umbrella board.

Every course folder holds a course.json manifest. This script:

  1. finds every course.json in the repo,
  2. checks each one (required keys, every file it names exists),
  3. checks every relative link in course HTML and Markdown, and in the board,
  4. puts the blog's stylesheet, sidebar and breadcrumb into every lesson, reference sheet and
     track, between the "blog theme" comments (common/teach/assets/blog_theme.py makes them),
  5. writes index.html at the repo root: one card per course, grouped by subject, with the
     lesson sites in other repositories ("elsewhere" in board.json) among them. Every heading
     has an id and a # link to itself.

Usage, from anywhere in the repo:

  python3 common/teach/build_board.py          # check, then write the pages
  python3 common/teach/build_board.py --check  # check only; fail if a page is stale

Standard library only. Exit code 1 on any problem.
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"))
import blog_theme  # noqa: E402

KIT = "common/teach/assets"
SKIP_DIRS = {".git", "node_modules", ".venv", "target", "tmp", "__pycache__", "dist"}
COURSE_KEYS = {"title", "subject", "summary", "mission", "mission_status", "started", "lessons"}
ELSEWHERE_KEYS = {"id", "title", "subject", "summary", "url", "repo", "started"}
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
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", course["started"]):
        problems.append(f"{rel}: started must be a year and month, such as 2026-12")
    if course.setdefault("status", "live") not in blog_theme.STATUS:
        problems.append(f"{rel}: status must be one of {', '.join(blog_theme.STATUS)}")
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


# ── The blog's look ────────────────────────────────────────────────────

START, END = "<!-- blog theme: written by build_board.py, do not edit -->", "<!-- end of blog theme -->"
OWN_LOOK = re.compile(r":root|prefers-color-scheme|font-family:(?!\s*var)|system-ui|#[0-9a-fA-F]{3,8}\b(?=[^{}]*[;}])")


def page_titles(board, courses):
    """The breadcrumb for each page: {path from the root: [(words, path or None), ...]}."""
    crumbs = {t["file"]: [(t["title"], None)] for t in board.get("tracks", [])}
    for c in courses:
        home = (c["title"], "index.html#" + anchor(c))
        for page in c["lessons"] + c.get("reference", []):
            crumbs[f'{c["_dir"]}/{page["file"]}'] = [home, (page["title"], None)]
    return crumbs


def anchor(course):
    return course["_dir"].replace("/", "-").lower()


def heading_link(id, words):
    """The # after a heading on the board, to copy a link to it from."""
    return f' <a href="#{html.escape(id)}" aria-label="Link to {html.escape(words)}">#</a>'


def leaves(words):
    """A link that leaves the site opens in a new tab, as the blog menu's links do."""
    return f' target="_blank" rel="noopener" aria-label="{html.escape(words)}, opens in a new tab"'


def check_elsewhere(board, problems):
    """The lesson sites in other repositories. Their addresses aren't fetched."""
    for site in board.get("elsewhere", []):
        name = f"board.json: elsewhere '{site.get('id', '?')}'"
        if missing := ELSEWHERE_KEYS - site.keys():
            problems.append(f"{name}: missing keys {sorted(missing)}")
            continue
        if site["subject"] not in board.get("groups", []):
            problems.append(f"{name}: subject '{site['subject']}' is not in groups")
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", site["started"]):
            problems.append(f"{name}: started must be a year and month, such as 2026-12")
        if site.setdefault("status", "live") not in blog_theme.STATUS:
            problems.append(f"{name}: status must be one of {', '.join(blog_theme.STATUS)}")


def check_ids(page, problems):
    """Two headings with one id would make a link to the second land on the first."""
    ids = re.findall(r'\bid="([^"]+)"', page)
    for twice in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"index.html: two headings have the id '{twice}'")


def themed(text, rel, crumbs):
    """A page with the stylesheet in its head, and the sidebar and breadcrumb after <body>."""
    up = os.path.relpath(".", os.path.dirname(rel) or ".")
    up = "" if up == "." else up + "/"
    for link in (f'<link rel="stylesheet" href="{up}{KIT}/style.css">', blog_theme.ICON):
        if link not in text:
            # Before any stylesheet of the course's own, so that can build on it.
            at = re.search(r'[ \t]*<link rel="stylesheet"|[ \t]*<style|</head>', text)
            text = text[: at.start()] + link + "\n" + text[at.start() :]
    frame = blog_theme.frame("Dojo", up + "index.html", up + KIT, [(words, up + url if url else None) for words, url in crumbs])
    text = re.sub(re.escape(START) + ".*?" + re.escape(END) + "\n?", "", text, flags=re.S)
    return re.sub(r"(<body[^>]*>)\n?", lambda m: f"{m[1]}\n{START}\n{frame}\n{END}\n", text, count=1)


def themed_pages(files, root, titles, problems):
    """{path: text} for each hand-written page, with the blog's look put in."""
    out = {}
    for path in files:
        if not path.endswith(".html"):
            continue
        rel = os.path.relpath(path, root)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if not re.search(r"<body[^>]*>", text) or "</head>" not in text:
            problems.append(f"{rel}: needs a <head> and a <body>")
            continue
        crumbs = titles.get(rel)
        if crumbs is None:      # a page that course.json doesn't list, such as lessons/index.html
            title = re.search(r"<title>(.*?)</title>", text, re.S)
            crumbs = [(html.unescape(title[1].strip()) if title else os.path.basename(rel), None)]
        out[path] = themed(text, rel, crumbs)
    return out


def check_look(courses, root, problems):
    """A course's own stylesheet may add components, but not a look of its own."""
    for c in courses:
        folder = os.path.join(root, c["_dir"], "assets")
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if name.endswith(".css"):
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    if m := OWN_LOOK.search(f.read()):
                        problems.append(f"{c['_dir']}/assets/{name}: '{m[0]}' is a look of its own. Use the variables in {KIT}/style.css")


def render(board, courses):
    e = html.escape
    by_group = {}
    for c in courses:
        by_group.setdefault(c["subject"], []).append(c)
    for site in board.get("elsewhere", []):
        by_group.setdefault(site["subject"], []).append(site)
    order = board.get("groups", []) + sorted(g for g in by_group if g not in board.get("groups", []))
    cards = {anchor(c) for c in courses}
    total = sum(len(c["lessons"]) for c in courses)
    parts = [f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(board['title'])} | Opinions of a Shadow Engineer!</title>
<link rel="stylesheet" href="{KIT}/style.css">
{blog_theme.ICON}
</head>
<body class="board">
{blog_theme.frame("Dojo", "index.html", KIT)}
<main>
<!-- Generated by common/teach/build_board.py from each course's course.json. Do not edit by hand. -->
<header class="lesson">
  <div class="kicker">Dojo · {len(courses)} courses · {total} lessons</div>
  <h1>{e(board['title'])}</h1>
  <p class="lede">{e(board['lede'])}</p>
</header>
"""]
    if board.get("tracks"):
        parts.append(f'<h2 id="tracks">Tracks{heading_link("tracks", "Tracks")}</h2>\n<ul>\n')
        for t in board["tracks"]:
            parts.append(f'  <li><a href="{e(t["file"])}">{e(t["title"])}</a>: {e(t["summary"])}</li>\n')
        parts.append("</ul>\n")
    for group in order:
        if group not in by_group:
            continue
        slug = group.lower().replace(" ", "-")
        if slug in cards:       # the AI group and the ai/ course: the course's link was there first
            slug += "-courses"
        parts.append(f'<section class="board-group">\n<h2 id="{e(slug)}">{e(group)}{heading_link(slug, group)}</h2>\n<div class="cards">\n')
        for c in sorted(by_group[group], key=lambda c: c["title"].lower()):
            if "url" in c:      # a lesson site in another repository
                parts.append(f'<article class="card" id="{e(c["id"])}">\n  <h3><a href="{e(c["url"])}"{leaves(c["title"])}>{e(c["title"])}</a>{heading_link(c["id"], c["title"])}</h3>\n')
                parts.append(f'  <p class="summary">{e(c["summary"])}</p>\n  <div class="meta">{blog_theme.month(c["started"])}')
                parts.append(f'<a href="{e(c["repo"])}"{leaves("Code on GitHub")}>Code on GitHub</a></div>\n  {blog_theme.banner(c["status"])}\n</article>\n')
                continue
            d = c["_dir"]
            readme = f'{d}/{c.get("readme", "README.md")}'
            parts.append(f'<article class="card" id="{anchor(c)}">\n  <h3><a href="{e(readme)}">{e(c["title"])}</a>{heading_link(anchor(c), c["title"])}</h3>\n')
            parts.append(f'  <p class="summary">{e(c["summary"])}</p>\n  <ol>\n')
            for l in c["lessons"]:
                parts.append(f'    <li><a href="{e(d + "/" + l["file"])}">{e(l["title"])}</a></li>\n')
            parts.append("  </ol>\n  <div class=\"meta\">")
            parts.append(blog_theme.month(c["started"]))
            parts.append(f'<a href="{e(d)}/MISSION.md">Mission</a>')
            if c["mission_status"] == "draft":
                parts.append('<span class="badge draft">mission draft</span>')
            for r in c.get("reference", []):
                parts.append(f'<a href="{e(d + "/" + r["file"])}">{e(r["title"])}</a>')
            parts.append(f'<span>{len(c["lessons"])} lessons</span></div>\n  {blog_theme.banner(c["status"])}\n</article>\n')
        parts.append("</div>\n</section>\n")
    parts.append(f"""
<div class="ask"><strong>Learning here?</strong> Open a course folder with your agent and run <code>/teach</code>. Tell it how a lesson went: it writes a learning record and pitches the next lesson. How the board and courses fit together: <a href="AGENTS.md">AGENTS.md</a>.</div>
</main>
</body>
</html>
""")
    return "".join(parts)


def report(problems):
    print(f"✗ {len(problems)} problem(s):", file=sys.stderr)
    for p in problems:
        print(f"  - {p}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="check only; fail if a page is out of date")
    args = ap.parse_args()

    root = repo_root()
    with open(os.path.join(root, "common/teach/board.json")) as f:
        board = json.load(f)
    problems = []
    courses = [c for c in (load_course(p, root, problems) for p in find_manifests(root)) if c]
    for c in courses:
        if c["subject"] not in board.get("groups", []):
            problems.append(f"{c['_dir']}/course.json: subject '{c['subject']}' is not in board.json groups")

    check_elsewhere(board, problems)
    if problems:
        report(problems)

    files = [f for c in courses for f in course_files(c, root)]
    files += [os.path.join(root, t["file"]) for t in board.get("tracks", [])]
    check_links(files, root, problems)
    check_look(courses, root, problems)

    index = os.path.join(root, "index.html")
    pages = themed_pages(files, root, page_titles(board, courses), problems)
    pages[index] = render(board, courses)
    check_ids(pages[index], problems)
    written = 0
    for path, text in pages.items():
        current = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if current == text:
            continue
        if args.check:
            problems.append(f"{os.path.relpath(path, root)} is out of date: run python3 common/teach/build_board.py")
        elif not problems:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            written += 1
    check_links([index], root, problems) if os.path.exists(index) else None

    lessons = sum(len(c["lessons"]) for c in courses)
    if problems:
        report(problems)
    print(f"✓ {len(courses)} courses, {lessons} lessons, {len(files)} files checked" + ("" if args.check else f", {written} pages written"))


if __name__ == "__main__":
    main()
