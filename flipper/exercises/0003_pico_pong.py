# Lesson 0003 (Flipper course) – the Pico's half: answer each "PING n" from the Flipper with "PONG n".
# Runs on the Pico, powered from its USB. Wiring: Pico GP0 (pin 1) -> Flipper 14 (RX),
# GP1 (pin 2) -> Flipper 13 (TX), GND (pin 38) -> Flipper 11 (GND). No power wire between them.
# Run it, from flipper/:  ../Raspberry-pi/pico/.venv/bin/mpremote run exercises/0003_pico_pong.py
import asyncio
from machine import Pin, UART

rx = Pin(1, Pin.IN, Pin.PULL_UP)          # keeps the line quiet if the Flipper is unplugged
uart = UART(0, 115200, tx=Pin(0), rx=rx)
onboard = Pin(25, Pin.OUT)

async def blink():
    onboard.value(1)
    await asyncio.sleep_ms(100)
    onboard.value(0)

async def listen():
    reader = asyncio.StreamReader(uart)
    while True:
        line = (await reader.readline()).strip()   # waits, letting other tasks run, for a whole line
        print("Heard:", line)
        if line.startswith(b"PING"):
            uart.write(b"PONG" + line[4:] + b"\n")   # PING 3 -> PONG 3
            asyncio.create_task(blink())

try:
    asyncio.run(listen())
except KeyboardInterrupt:
    print("Stopped")
finally:
    onboard.value(0)
    asyncio.new_event_loop()
