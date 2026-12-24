# Mission: Better JavaScript apps on the Flipper Zero

## Why
`say.js` and `type.js` (Let it Glow days 13 and 13.5) worked, but I built them by leaning on one big `app` object and the docs one page at a time. I want to write Flipper JS apps of my own, more ambitious than those, and understand the event loop they all run on.

## Success looks like
- I can explain how state moves between event-loop callbacks without closures, and choose between the return-array pattern and a shared object on purpose.
- An app that reacts to several event sources at once: a timer, a GPIO pin interrupt, the Back key and a GUI view.
- An app that talks to the Pico over serial both ways, built from scratch.
- I can find, read and use a module from the official JS docs that I haven't used before.

## Constraints
- Stock Flipper firmware (1.5.1 at the time of Day 13), JS apps from `SD Card/apps/Scripts/`, installed with qFlipper or the USB CLI.
- Hardware to hand: the Let it Glow Pico kit, for anything on the GPIO header.
- Short sessions: one lesson, one win.

## Out of scope
- Native C apps (FAP files and ufbt).
- Radio: Sub-GHz, NFC, RFID, IR.
- Custom firmware.
