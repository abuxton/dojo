# Teaching notes

- UK English. Plain, concrete language.
- Build on `say.js` and `type.js` (`abuxton/pihut-advent`, days 13 and 13.5): refactor known code rather than invent new apps from nothing.
- Lesson code also lives as a runnable file in `./exercises/`. Install it by dragging it into `SD Card/apps/Scripts/` in qFlipper, then run it from Apps > Scripts.
- Anything Python (such as the Pico half of a lesson) uses the Pico course's venv: `../Raspberry-pi/pico/.venv/bin/mpremote`.
- Each course has a landing README (curriculum table, like `typescript/README.md`), `hardware-lessons.html` at the repo root links every lesson in both courses, and `course.json` feeds the Dojo board (`index.html`). Add each new lesson to all three, then run `python3 common/teach/build_board.py` (see the root `AGENTS.md`).
- mJS gotchas met so far: no closures; only `===` and `!==`; numbers need `n.toString()` to join strings. Avoid an early bare `return;` until it's been checked on the device.
- Sister workspace: the Pico (`../Raspberry-pi/pico`). Event-driven code is the common thread (Flipper `event_loop`, Pico IRQs and `asyncio`): interleave the two when it helps.
