# Teaching notes

- UK English. Plain, concrete language.
- Build on the Let it Glow circuits and code (`abuxton/pihut-advent`) rather than inventing new wiring: re-use a known circuit, change one idea.
- Lesson code also lives as a runnable file in `./exercises/`, named after the lesson.
- Tooling runs from a Python venv in this folder (`.venv/`, from `requirements.txt`; not committed). Commands in lessons are written as `.venv/bin/mpremote ...`, run from `Raspberry-pi/pico/`. Update older lessons when the setup changes.
- Each course has a landing README (curriculum table, like `typescript/README.md`), `hardware-lessons.html` at the repo root links every lesson in both courses, and `course.json` feeds the Dojo board (`index.html`). Add each new lesson to all three, then run `python3 common/teach/build_board.py` (see the root `AGENTS.md`).
- A sister workspace exists for the Flipper Zero (`../../flipper`). Event-driven code is the common thread (Pico IRQs and `asyncio`, Flipper `event_loop`): interleave the two when it helps.
