---
name: dojo-course
description: Add a lesson to a Dojo course, turn a folder of learning code into a teach course, or rebuild and check the Dojo board (index.html). Use in the dojo repo whenever the person asks for a new lesson, a new course, to "teach" an existing folder, or to update the board.
argument-hint: "<course folder> [lesson topic]"
---

The repository's own instructions are the source of truth: read [AGENTS.md](../../../AGENTS.md) at the repo root in full before doing anything, and follow it. This skill only gives the order of work.

The `teach` skill (`~/.agents/skills/teach/SKILL.md` and its `*-FORMAT.md` files) defines how to teach. In this repo, a course folder is its workspace, and shared components live in `common/teach/assets/` rather than each course's `assets/`.

## A new lesson in an existing course

1. Read the course's `course.json`, `MISSION.md`, `NOTES.md`, `learning-records/` and its latest lesson.
2. If `mission_status` is `draft`, ask the person to confirm or correct the mission first (one question), then set it to `confirmed`.
3. Fetch the sources the lesson will cite. Add new ones to `RESOURCES.md`.
4. Copy `common/teach/templates/lesson.html` to `lessons/NNNN-slug.html` and fill it in. Run any code it tells the learner to run.
5. Update the reference sheet, `course.json`, the README curriculum table, and the previous lesson's "Next" link.
6. Run `python3 common/teach/build_board.py` until it prints `✓`. Render the lesson headless into `./tmp/` and look at it.

## A folder of learning code becomes a course

Follow "Adding a course" in AGENTS.md. The learning code is never changed. Cover every learning-code file with a lesson (list them in each lesson's `code` in `course.json`). Mark an inferred mission `draft`.

For several folders at once, build or check the shared kit (`common/teach/`) first, then give each course to its own subagent with the same brief: read AGENTS.md and the teach skill, write only inside that folder, run `build_board.py --check` (and ignore only the stale-index message), and report back the lessons, what ran, known issues in the code, and anything unverified. The lead then runs `build_board.py`, reviews every course and fixes inconsistencies.

## When the person reports back on a lesson

Write a learning record in that course's `learning-records/` (teach skill LEARNING-RECORD-FORMAT), and use it to pick the next lesson.
