# Flipper Zero JavaScript Resources

## Knowledge

- [Flipper developer docs: JavaScript](https://developer.flipper.net/flipperzero/doxygen/js.html)
  The official index of the JS modules (badusb, event_loop, flipper, gpio, gui, math, notification, serial, storage) and built-ins. Use for: the first stop for any API.
  Note: the older `docs.flipper.net/zero/development/js` pages returned 404 on the 24th of December 2026. Use the `developer.flipper.net` copies.
- [Flipper developer docs: Event loop module](https://developer.flipper.net/flipperzero/doxygen/js_event_loop.html)
  `subscribe`, `run`, `stop`, `timer`, `queue`, and passing state between callbacks without closures. Use for: the structure of every app.
- [Flipper developer docs: About the JS engine](https://developer.flipper.net/flipperzero/doxygen/js_about_js_engine.html)
  The mJS engine and its limits. Use for: when standard JavaScript doesn't work.
- [Flipper developer docs: GPIO module](https://developer.flipper.net/flipperzero/doxygen/js_gpio.html)
  Pin modes, `interrupt()` contracts, analogue reads, PWM. Use for: anything on the header.
- [Flipper developer docs: GUI module](https://developer.flipper.net/flipperzero/doxygen/js_gui.html)
  Views, `viewDispatcher`, and the per-view pages (submenu, text_input, dialog and more). Use for: screens and input.
- [Flipper developer docs: Dialog view](https://developer.flipper.net/flipperzero/doxygen/js_gui__dialog.html)
  Header, text and three buttons; its `input` event gives `"left"`, `"center"` or `"right"`. Use for: simple screens.
- [Flipper developer docs: Built-ins](https://developer.flipper.net/flipperzero/doxygen/js_builtin.html)
  `print`, `console.log`, `delay`, `toString`, `parseInt`, `chr`, SDK checks. Use for: the everyday functions.
- [Flipper docs: GPIO and modules](https://docs.flipper.net/gpio-and-modules)
  The header: 5V on pin 1, 3V3 on pin 9, 3.3 V I/O and its limits. Use for: wiring safely.
- [Flipper developer docs: Serial module](https://developer.flipper.net/flipperzero/doxygen/js_serial.html)
  `setup`, `write`, `readln`, `expect`. Use for: talking to the Pico.
- [mJS on GitHub (Cesanta)](https://github.com/cesanta/mjs)
  The engine's own README lists which JavaScript features it supports. Use for: language-level questions.
- Your own code: [abuxton/pihut-advent, days 13 and 13.5](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow/day13)
  `say.js` and `type.js`, tested on real hardware. Use for: worked examples to refactor.

## Wisdom (Communities)

- [Flipper Zero community forum](https://forum.flipper.net)
  The official forum, with a development section. Use for: JS API questions and app reviews.
- [r/flipperzero](https://www.reddit.com/r/flipperzero/)
  Large and active. Use for: ideas and showing finished apps.

## Gaps

- No stated minimum firmware version for each JS module on the pages read so far. Check the firmware changelog when it matters.
