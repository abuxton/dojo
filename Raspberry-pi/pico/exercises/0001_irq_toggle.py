# Lesson 0001 – the Day 3 toggle, but the button calls you (Ctrl+C to stop)
# Wiring: Let it Glow Day 3. Red button -> GP2 (pull-down), red LED -> GP14.
# Run it, from Raspberry-pi/pico:  .venv/bin/mpremote run exercises/0001_irq_toggle.py
from machine import Pin
import time

redbutton = Pin(2, Pin.IN, Pin.PULL_DOWN)
redled = Pin(14, Pin.OUT)

DEBOUNCE_MS = 200   # ignore any edge this soon after the last one counted
presses = 0
last_ms = 0

def pressed(pin):
    # The handler: called by MicroPython on each rising edge, with the Pin that fired.
    # Keep it short. It interrupts whatever the main loop was doing.
    global presses, last_ms
    now = time.ticks_ms()
    if time.ticks_diff(now, last_ms) < DEBOUNCE_MS:
        return                      # a contact bounce, not a new press
    last_ms = now
    redled.toggle()
    presses += 1

redbutton.irq(handler=pressed, trigger=Pin.IRQ_RISING)

try:
    while True:
        # The main loop no longer watches the button at all. It's free for other work.
        print("Presses so far:", presses)
        time.sleep(2)
except KeyboardInterrupt:
    redbutton.irq(handler=None)     # stop listening before we tidy up
    redled.value(0)
    print("Stopped, LED off")
