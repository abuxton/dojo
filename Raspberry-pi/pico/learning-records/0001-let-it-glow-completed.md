# Prior knowledge: Let it Glow completed

All 12 days of The Pi Hut's Let it Glow calendar, plus bonus days 12.5, 13 and 13.5, are done on a Pico H in MicroPython. That covers `Pin` in and out, PWM, ADC, NeoPixels, I2C (DHT20, 16×2 LCD), UART to a Flipper Zero, `mpremote`, and `main.py` autostart. Lessons start beyond these.

**Evidence:** the code and READMEs in [abuxton/pihut-advent](https://github.com/abuxton/pihut-advent/tree/main/let-it-glow). Some of it was written with AI help, so depth is checked by retrieval questions in the lessons, not assumed.

**Implications:** every Let it Glow script polls (`while True` with `time.sleep`, and `pause()` checking BOOTSEL every 10 ms). Moving from polling to events is the first gap: interrupts, then `asyncio`.
