# AGENTS.md: the Dojo

Instructions for any coding agent working in this repository. They override the global `~/AGENTS.md` where they differ.

The Dojo is a learning repository. Each top-level folder (or `<subject>/<course>/`, such as `Raspberry-pi/pico/`) is a **course**: code written while learning something, wrapped in lessons made with the `teach` skill. All the courses are linked from one umbrella board, [`index.html`](index.html).

## The rules that matter most

1. **Don't change the learning code.** The `.rb`, `.rs`, `.go`, `.ts`, `.clj`, `.py`, `.hcl`, Vagrant and Compose files are the record of what was learned. Lessons link to them and quote them. If code is wrong or out of date, say so in the lesson (a `note` or `warn` box) or in the course's `NOTES.md`. Don't fix it unless the person asks.
2. **Never teach from memory.** Every fact comes from a high-trust source, fetched and read in this session, listed in `RESOURCES.md` and cited in the lesson. Primary docs come first.
3. **Run what you can.** Before a lesson tells someone to run a command, run it yourself if the toolchain is installed, and say in the course's `NOTES.md` what was and wasn't run.
4. **`index.html` is generated**, and so is the part of every lesson between the `blog theme` comments. Never edit either by hand. Run `python3 common/teach/build_board.py`.
5. **Working files go in `./tmp/`** (git-ignored), never in system temp folders.

## How a course is laid out

```
<course>/
├── course.json          # manifest: the board and the checker read it (schema below)
├── README.md            # the course's landing page: prerequisites, quick start, curriculum table
├── MISSION.md           # why this course exists (teach skill MISSION-FORMAT)
├── RESOURCES.md         # trusted sources and communities (teach skill RESOURCES-FORMAT)
├── NOTES.md             # teaching preferences, what was run, known problems in the code
├── lessons/NNNN-slug.html
├── reference/*.html     # printable cheat sheets and a glossary
├── learning-records/NNNN-slug.md
└── … the learning code, where it always was
```

- **Shared components** live in [`common/teach/assets/`](common/teach/assets/): `style.css` (lessons, reference sheets and the board), `blog_theme.py` (the sidebar, breadcrumb and banners) and `quiz.js`. Every page links `style.css`, and the board script adds the link if a page lacks it. A component only one course needs goes in that course's own `assets/`. A component a second course could use goes in `common/teach/assets/`.
- **The look is the blog's** (<https://blog.abcdevelopment.co.uk>): its fonts, colours, sidebar, and light or dark. adam finds the `teach` skill's own styling too generic, so don't bring it back. In a course's own CSS, use the variables at the top of `style.css`, never a colour or font of its own. The checker refuses a course stylesheet that does otherwise.
- **`pihut-advent` and `mc-loom-sim` copy this kit** into `web/theme/`. After changing `style.css`, `blog_theme.py`, the fonts or the avatar, run `python3 web/theme/blog_theme.py update` in each of them and build their pages again. If the blog's menu changes, change `MENU` in `blog_theme.py`.
- **New code that a lesson needs** (an exercise, not the original learning code) goes in the course's `exercises/`, named after the lesson: `exercises/0002_timers.py`.
- **Python tools** run from a venv inside the course (`.venv/`, from `requirements.txt` or `pyproject.toml`, git-ignored). Lessons write commands as `.venv/bin/<tool>`. Never tell anyone to `pip install` globally.
- **Missions:** `mission_status` in `course.json` is `draft` when the mission was inferred by an agent, and `confirmed` once the person has agreed it. The board marks drafts. Confirm with the person before changing a confirmed mission.

### `course.json`

```json
{
  "title": "Ruby the Hard Way",
  "subject": "Languages",
  "summary": "One sentence for the board card.",
  "mission": "One sentence: the real-world reason.",
  "mission_status": "draft",
  "started": "2013-10",
  "status": "live",
  "readme": "README.md",
  "lessons": [
    {"id": "0001", "title": "Printing and strings", "file": "lessons/0001-printing-and-strings.html",
     "summary": "puts, quoting, escapes", "code": ["ex1.rb", "ex2.rb"]}
  ],
  "reference": [{"title": "Ruby cheat sheet", "file": "reference/ruby-basics.html"}]
}
```

`started` is the month the course's code was first committed, wherever that was. `status` is the banner on the course's card: `draft`, `live` (the default) or `archived`.

`subject` must be one of the `groups` in [`common/teach/board.json`](common/teach/board.json): Languages, Puzzles, Hardware, Infrastructure or AI. Add a group there first if a new course needs one. `code` lists the learning-code files a lesson wraps, relative to the course folder. Together, the lessons should cover every learning-code file in the course.

### Lesson sites in other repositories

`elsewhere` in [`common/teach/board.json`](common/teach/board.json) lists lesson sites that live in their own repository, such as `mc-loom-sim` and `pihut-advent`. Each gets a card in its `subject`, linked to the site's root index (`url`), and isn't counted in the board's courses and lessons. The checker doesn't fetch those addresses, so open them yourself. `id` is the card's anchor, as in `index.html#mc-loom-sim`.

## How a lesson is written

Start from [`common/teach/templates/lesson.html`](common/teach/templates/lesson.html). The `teach` skill (`~/.agents/skills/teach/SKILL.md`) is the authority. In short:

- **One tightly scoped skill, one tangible win**, completable in about 15 minutes. Tied to the mission in its first paragraph.
- **Wrap the real code.** A "The code you wrote" section links the file and quotes a short excerpt verbatim. "Do it" runs the real code with the exact command and folder. "Your turn" changes a scratch copy, never the original.
- **Retrieval practice.** From lesson 0002 on, open with a short warm-up recalled from earlier lessons. End with a quiz: three or four questions, three answers each, **every answer in a question the same number of words**, and the right answer in varying positions.
- **Cite everything.** Inline `<sup class="cite">` links to sources in `RESOURCES.md`, and one recommended **primary source**.
- **An "ask your agent" box**, because the agent is the learner's teacher.
- **Navigation:** previous lesson, "All courses" (the board, `index.html`), next lesson.
- **Look at it.** Render the page (headless Chrome into `./tmp/`) and read the screenshot. Fix code blocks that run off the right edge.
- **Voice:** UK English, plain and concrete, second person to the learner. No marketing tone.

Special cases:

- **Advent of Code (`aoc25/`):** don't copy puzzle text or inputs into lessons. Link to `https://adventofcode.com/2025/day/N`, and teach the language and algorithm ideas the solution uses.
- **Infrastructure courses** (Docker, Vagrant, Nomad): say plainly what has to be installed, and what the agent could not run here.

## Adding a lesson to an existing course

1. Read the course's `MISSION.md`, `NOTES.md`, `learning-records/` and its last lesson, to find the zone of proximal development.
2. Write `lessons/NNNN-slug.html` from the template. Use the next number.
3. Update the course's `reference/` sheet and glossary with anything new.
4. Add the lesson to `course.json` and to the README's curriculum table. Link the previous lesson's "Next" to it.
5. Run `python3 common/teach/build_board.py`. It must print `✓`. It also puts the blog's sidebar and breadcrumb into the new page.
6. When the person reports back on a lesson, write a learning record (teach skill LEARNING-RECORD-FORMAT).

## Adding a course

1. Make the folder, or use an existing folder of learning code.
2. Write `MISSION.md`: ask the person why they're learning it. If you have to infer it, mark it `mission_status: "draft"`.
3. Write `RESOURCES.md` from fetched, high-trust sources, `NOTES.md`, and `learning-records/0001-…` for what the existing code shows they already know.
4. Write the lessons, a reference sheet, `course.json` and a README landing page (see `typescript/README.md` or `Raspberry-pi/pico/README.md`).
5. Run `python3 common/teach/build_board.py`, and check the board in a browser.

## Checking

```bash
python3 common/teach/build_board.py --check   # manifests, files, every relative link, and that index.html and the blog's look are current
```

Run it before every commit that touches a course.

## In Claude Code

The project skill [`.claude/skills/dojo-course/`](.claude/skills/dojo-course/SKILL.md) (`/dojo-course <folder> [topic]`) runs the workflows above in order. Other agents can follow this file directly.

## Other tools in this repo

- [`common/`](common/): the shared Makefile (`common/mk/core.mk`, symlinked into tracks) and `common/teach/`, the teaching kit.
- [`hardware-lessons.html`](hardware-lessons.html): a hand-written track through the Pico and Flipper courses, listed as a track on the board.
