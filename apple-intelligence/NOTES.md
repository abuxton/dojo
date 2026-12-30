# Teaching Notes

- Mission: safely inspect local Intelligence Platform data and understand AFM
  boundaries in an app.
- Prefer short, command-line-first lessons with explicit privacy safeguards.
- Treat the 8rank article as third-party, version-specific research.
- This course is on the Dojo board (`../index.html`). It moved here from the repo root (it used to sit in `lessons/apple-intelligence-personal-knowledge-graph/`, with MISSION, NOTES, RESOURCES and assets at the top level). Commands now run from `apple-intelligence/`, not from a hard-coded home-folder path.
- When you add a lesson, add it to `course.json`, the README and `lessons/index.html`, then run `python3 common/teach/build_board.py` from the repo root.
- The course keeps its own `assets/teach.css` and `assets/quiz.js` (two-button retrieval checks). `teach.css` only adds components: the look comes from the shared `common/teach/assets/style.css`.
- Run on the 24th of December 2026, when the course moved, against a synthetic SQLite fixture in `tmp/` (`APPLE_INTELLIGENCE_PLATFORM_DIR`), never a real store: `inventory`, `catalog`, `tables`, `row-count`, `preview`, `profile`, `predicate-summary`, `query`, `walk`, `--dry-run` and `--do-nothing` all worked; a `DELETE` was refused and a table name containing `;` was rejected. `xcrun swiftc … bin/afm-check.swift` compiled and printed `AFM on-device model: available`.
- Known issue (not fixed): `run_sql` reports every SQLite error as "macOS denied this terminal access". A query against a column that doesn't exist (for example `profile` on a store without `relationshipId`) prints that message too, which sends you to Full Disk Access when the real problem is the SQL.
- The retrieval checks are one question with two answers per lesson, lighter than the teach skill's end-of-lesson quiz (three or four questions, three answers each).
