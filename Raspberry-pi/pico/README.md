# Pico Dojo: deeper MicroPython 🥋

A hands-on course that carries on where [Let it Glow](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow) stopped. Every Let it Glow script polled in a `while True` loop; this course moves to code driven by events: interrupts, timers, then `asyncio`. Why it exists: [MISSION.md](MISSION.md).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/), each with a runnable file in [`exercises/`](exercises/). The landing page for both hardware courses (Pico and [Flipper](../../flipper/)) is [`hardware-lessons.html`](../../hardware-lessons.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Raspberry Pi Pico H** with MicroPython | Flashed in Let it Glow [Day 1](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow/day01) |
| **The Let it Glow kit** | Lessons reuse its circuits (Day 3's button and LED to start) |
| **Python 3** | For the venv that holds `mpremote` |

---

## Quick start

Everything runs from this folder, with the course's own Python venv (`.venv/`, not committed):

```bash
cd Raspberry-pi/pico/
python3 -m venv .venv                         # once
.venv/bin/pip install -r requirements.txt     # once: installs mpremote
.venv/bin/mpremote run exercises/0001_irq_toggle.py
open lessons/0001-let-the-button-call-you.html
```

`mpremote run` runs a file from the Pico's RAM and shows its output until it ends. Press Ctrl+C to stop it. To keep a script on the Pico, copy it as `main.py`: `.venv/bin/mpremote cp exercises/<file>.py :main.py + reset`.

---

## Curriculum

| Lesson | Topic | Exercise | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-let-the-button-call-you.html) | Interrupts: let the button call you | [`0001_irq_toggle.py`](exercises/0001_irq_toggle.py) | `.venv/bin/mpremote run exercises/0001_irq_toggle.py` |
| [0002](lessons/0002-timers-do-the-waiting.html) | Timers do the waiting | [`0002_timers.py`](exercises/0002_timers.py) | `.venv/bin/mpremote run exercises/0002_timers.py` |
| [0003](lessons/0003-asyncio-several-jobs.html) | asyncio: several jobs, one loop | [`0003_asyncio.py`](exercises/0003_asyncio.py) | `.venv/bin/mpremote run exercises/0003_asyncio.py` |

Next up: splitting a project into modules on the Pico.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheets: [MicroPython events](reference/micropython-events.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching preferences |
| [`../../common/teach/assets/`](../../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [MicroPython RP2 quick reference](https://docs.micropython.org/en/latest/rp2/quickref.html)
- [Writing interrupt handlers](https://docs.micropython.org/en/latest/reference/isr_rules.html)
- [MicroPython asyncio](https://docs.micropython.org/en/latest/library/asyncio.html)
- [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html)
- [Pico pinout](https://pico.pinout.xyz)
