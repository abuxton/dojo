# Lesson 0003 – lesson 0002's heartbeat and stair light, as asyncio tasks (Ctrl+C to stop)
# Wiring: Let it Glow Day 3. Red button -> GP2 (pull-down), red LED -> GP14. Onboard LED is GPIO 25.
# Run it, from Raspberry-pi/pico:  .venv/bin/mpremote run exercises/0003_asyncio.py
import asyncio
from machine import Pin

onboard = Pin(25, Pin.OUT)
redbutton = Pin(2, Pin.IN, Pin.PULL_DOWN)
redled = Pin(14, Pin.OUT)

LIGHT_MS = 3000

# The bridge from an interrupt into asyncio. The handler may only set() it;
# a task awaits it. wait() clears it again as it returns.
press = asyncio.ThreadSafeFlag()

def on_press(pin):
    press.set()

async def heartbeat():
    while True:
        onboard.toggle()
        await asyncio.sleep_ms(500)    # await: "carry on with other tasks, come back in 500 ms"

async def stair_light():
    while True:
        await press.wait()             # sleeps here, using no time, until the button goes
        redled.value(1)
        await asyncio.sleep_ms(LIGHT_MS)
        redled.value(0)
        press.clear()                  # forget bounces and presses made while it was lit

async def main():
    redbutton.irq(handler=on_press, trigger=Pin.IRQ_RISING)
    asyncio.create_task(heartbeat())   # runs alongside, from now on
    await stair_light()                # main() waits on this one, which never ends

try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("Stopped")
finally:
    redbutton.irq(handler=None)
    onboard.value(0)
    redled.value(0)
    asyncio.new_event_loop()           # clear old tasks, so the next run starts clean
