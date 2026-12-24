// Lesson 0002 – one app, three event sources: a timer, a button on the GPIO header, and the Back key.
// Wiring: a Let it Glow tactile button between header pin 7 (PC3) and pin 11 (GND). No power wire.
// Install: drag this into SD Card/apps/Scripts/ in qFlipper, then Apps > Scripts > 0002_three_sources.
checkSdkCompatibility(1, 0);

let eventLoop = require("event_loop");   // first: gpio and gui both depend on it
let gpio = require("gpio");
let gui = require("gui");
let dialogView = require("gui/dialog");

// Pressing joins pin 7 to GND. The pull-up holds it high otherwise, so a press is a falling edge.
let button = gpio.get(7);
button.init({ direction: "in", inMode: "interrupt", edge: "falling", pull: "up" });

// Three callbacks all show the same two numbers, so they share one object (lesson 0001).
let app = {
    ticks: 0,
    presses: 0,
    eventLoop: eventLoop,
    view: dialogView.makeWith({ header: "Three sources", text: "Starting...", center: "Zero" }),
    show: function (app) {
        app.view.set("text", "Seconds: " + app.ticks.toString() + "\nPresses: " + app.presses.toString());
    },
};

// 1. The timer: once a second
eventLoop.subscribe(eventLoop.timer("periodic", 1000), function (_sub, _item, app) {
    app.ticks = app.ticks + 1;
    app.show(app);
}, app);

// 2. The button: each falling edge on pin 7
eventLoop.subscribe(button.interrupt(), function (_sub, _item, app) {
    app.presses = app.presses + 1;
    app.show(app);
}, app);

// The dialog's centre button: zero both counts
eventLoop.subscribe(app.view.input, function (_sub, which, app) {
    if (which === "center") {
        app.ticks = 0;
        app.presses = 0;
        app.show(app);
    }
}, app);

// 3. The Back key: leave
eventLoop.subscribe(gui.viewDispatcher.navigation, function (_sub, _item, app) {
    app.eventLoop.stop();
}, app);

app.show(app);
gui.viewDispatcher.switchTo(app.view);
eventLoop.run();
