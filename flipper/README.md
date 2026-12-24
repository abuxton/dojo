# Flipper Dojo: better JavaScript apps 🥋

A hands-on course that carries on from `say.js` and `type.js` in [Let it Glow days 13 and 13.5](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow/day13). Every Flipper JS app is a set of callbacks on one event loop; this course is about getting good at that. Why it exists: [MISSION.md](MISSION.md).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/), each with a runnable file in [`exercises/`](exercises/). The landing page for both hardware courses ([Pico](../Raspberry-pi/pico/) and Flipper) is [`hardware-lessons.html`](../hardware-lessons.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Flipper Zero** with an SD card | Stock firmware (Day 13 used 1.5.1) |
| **qFlipper** | To copy scripts to `SD Card/apps/Scripts/` |
| **The Let it Glow kit** | A tactile button and jumpers; the Pico for lesson 0003 |
| **The Pico course's venv** | Lesson 0003 runs a script on the Pico with its `mpremote` (see the [Pico quick start](../Raspberry-pi/pico/README.md#quick-start)) |

---

## Quick start

1. In qFlipper's File manager, drag a file from [`exercises/`](exercises/) into `SD Card/apps/Scripts/`.
2. On the Flipper: Apps > Scripts > the file's name.
3. Open the lesson: `open flipper/lessons/0001-state-without-closures.html`

---

## Curriculum

| Lesson | Topic | Exercise | Hardware |
|---|---|---|---|
| [0001](lessons/0001-state-without-closures.html) | State without closures | [`0001_ticker.js`](exercises/0001_ticker.js) | Flipper only |
| [0002](lessons/0002-three-event-sources.html) | Three event sources, one loop | [`0002_three_sources.js`](exercises/0002_three_sources.js) | a button on pins 7 and 11 |
| [0003](lessons/0003-talk-to-the-pico.html) | Talk to the Pico, both ways | [`0003_ping.js`](exercises/0003_ping.js) + [`0003_pico_pong.py`](exercises/0003_pico_pong.py) | the Pico, 3 jumpers |

Lesson 0003's Pico half, from this folder: `../Raspberry-pi/pico/.venv/bin/mpremote run exercises/0003_pico_pong.py`

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet: [Flipper JS event loop](reference/flipper-js-event-loop.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching preferences |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [Flipper JavaScript docs](https://developer.flipper.net/flipperzero/doxygen/js.html)
- [Event loop module](https://developer.flipper.net/flipperzero/doxygen/js_event_loop.html)
- [GPIO module](https://developer.flipper.net/flipperzero/doxygen/js_gpio.html) · [Serial module](https://developer.flipper.net/flipperzero/doxygen/js_serial.html) · [GUI module](https://developer.flipper.net/flipperzero/doxygen/js_gui.html)
- [Flipper GPIO and modules](https://docs.flipper.net/gpio-and-modules)
