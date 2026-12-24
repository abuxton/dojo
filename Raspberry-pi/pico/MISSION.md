# Mission: Deeper MicroPython on the Raspberry Pi Pico

## Why
Let it Glow got me through 12 guided days (and three bonus ones) on a Pico H. Next I want to build my own projects without a guide to lean on: code that reacts to the world as it happens, does several things at once, and is tidy enough to come back to.

## Success looks like
- A button or sensor triggers code through an interrupt, not a polling loop, and I can say why the handler must stay short.
- Several jobs run at once with `asyncio` (a strand animating while a keypad is read and the LCD updates) with no `time.sleep` blocking the rest.
- A project split into modules on the Pico (`main.py` plus a small library), copied over with `mpremote`.
- I can read the MicroPython docs for a `machine` class I haven't used and get it working myself.

## Constraints
- Hardware: the Let it Glow kit (Pico H, LEDs, buttons, slider, RGB ring and strand, DHT20, keypad, 16×2 I2C LCD).
- Tooling: `mpremote` from a Python venv, as in Let it Glow Day 1.
- Short sessions: one lesson, one win.

## Out of scope
- C/C++ and the Pico SDK.
- Wi-Fi and networking (no Pico W yet).
- Flipper Zero work: that has its own workspace in `../../flipper`.
