# Raspberry Pi Pico (MicroPython) Resources

## Knowledge

- [MicroPython docs: Quick reference for the RP2](https://docs.micropython.org/en/latest/rp2/quickref.html)
  The official one-page map of what the RP2040 port supports: pins, timers, PWM, ADC, I2C, PIO, WDT. Use for: the first look at any `machine` feature on the Pico.
- [MicroPython docs: Writing interrupt handlers](https://docs.micropython.org/en/latest/reference/isr_rules.html)
  The rules for ISRs (interrupt service routines): no allocation in hard IRQs, `micropython.schedule`, the emergency exception buffer, race conditions, and `asyncio.ThreadSafeFlag`. Use for: anything with `.irq()` or `Timer` callbacks.
- [MicroPython docs: class Pin](https://docs.micropython.org/en/latest/library/machine.Pin.html)
  `Pin.irq()` signature and trigger constants. Use for: pin interrupts.
- [MicroPython docs: class Timer](https://docs.micropython.org/en/latest/library/machine.Timer.html)
  Periodic and one-shot timers, `init()` and `deinit()`. Use for: anything on a schedule.
- [MicroPython docs: class UART](https://docs.micropython.org/en/latest/library/machine.UART.html)
  Serial ports: `readline`, `any`, `write`. Use for: talking to the Flipper.
- [MicroPython docs: asyncio](https://docs.micropython.org/en/latest/library/asyncio.html)
  The `asyncio` subset MicroPython ships: `run`, `create_task`, `sleep_ms`, `Event`, `ThreadSafeFlag`, `Lock`, `Queue`. Use for: doing several things at once.
- [MicroPython docs: mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html)
  Copying files, running scripts and mounting a folder. Use for: getting code on and off the Pico.
- [Pico pinout](https://pico.pinout.xyz)
  Interactive pin map. Use for: which GP number is which physical pin.
- [Raspberry Pi: Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)
  The board datasheets and the official getting-started material. Use for: hardware facts (power, pin limits).
- Your own code: [abuxton/pihut-advent, `let-it-glow/`](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow)
  Days 1 to 13.5, wiring included. Use for: the circuits lessons build on, and code to refactor.

## Wisdom (Communities)

- [MicroPython GitHub Discussions](https://github.com/orgs/micropython/discussions)
  Where the maintainers answer. Use for: "is this a bug or me?" questions about the rp2 port.
- [Raspberry Pi Forums: MicroPython](https://forums.raspberrypi.com/viewforum.php?f=146)
  Busy, well-moderated board for the Pico. Use for: wiring and project help.

## Gaps

- No good single source yet on structuring a multi-file MicroPython project. Look before the modules lesson.
