# Lesson 0002 – timers: a heartbeat and a stair light, with a main loop that does nothing (Ctrl+C to stop)
# Wiring: Let it Glow Day 3. Red button -> GP2 (pull-down), red LED -> GP14. Onboard LED is GPIO 25.
# Run it, from Raspberry-pi/pico:  .venv/bin/mpremote run exercises/0002_timers.py
from machine import Pin, Timer
import time

onboard = Pin(25, Pin.OUT)
redbutton = Pin(2, Pin.IN, Pin.PULL_DOWN)
redled = Pin(14, Pin.OUT)

LIGHT_MS = 3000     # how long the stair light stays on after a press
DEBOUNCE_MS = 200
last_ms = 0

# A periodic timer: calls its callback every 500 ms, for ever, with the Timer as the argument.
heartbeat = Timer(period=500, mode=Timer.PERIODIC, callback=lambda t: onboard.toggle())

# A one-shot timer, made now and armed later. Each init() starts the countdown again.
offtimer = Timer()

def lights_off(t):
    redled.value(0)

def pressed(pin):
    global last_ms
    now = time.ticks_ms()
    if time.ticks_diff(now, last_ms) < DEBOUNCE_MS:
        return
    last_ms = now
    redled.value(1)
    offtimer.init(period=LIGHT_MS, mode=Timer.ONE_SHOT, callback=lights_off)

redbutton.irq(handler=pressed, trigger=Pin.IRQ_RISING)

try:
    while True:
        time.sleep(1)     # nothing to do: the timers and the interrupt do it all
except KeyboardInterrupt:
    redbutton.irq(handler=None)
    heartbeat.deinit()
    offtimer.deinit()
    onboard.value(0)
    redled.value(0)
    print("Stopped, timers off")
