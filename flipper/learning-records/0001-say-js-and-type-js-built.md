# Prior knowledge: say.js and type.js built and tested

Two Flipper JS apps already run on real hardware: `say.js` (serial to the Pico, Day 13) and `type.js` (BadUSB keyboard, Day 13.5). They use `event_loop`, `gui` with submenu, text_input and dialog views, `serial`, `badusb` and `notification`. They also hit the "no closures" limit and worked round it with one shared `app` object passed into every function.

**Evidence:** [abuxton/pihut-advent, days 13 and 13.5](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow/day13), written with AI help, so depth is checked by retrieval questions.

**Implications:** the official docs also offer another way to carry state: a callback's extra arguments, updated by returning an array. That's the first gap to fill, because the choice between the two shapes every app's structure.
