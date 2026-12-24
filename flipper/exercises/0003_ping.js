// Lesson 0003 – ping the Pico over serial and show its answer.
// The Pico runs 0003_pico_pong.py, powered from its own USB. Wiring (no power wire!):
//   Flipper 13 (TX) -> Pico GP1 (pin 2)    Flipper 14 (RX) -> Pico GP0 (pin 1)    Flipper 11 (GND) -> Pico GND (pin 38)
// Install: drag this into SD Card/apps/Scripts/ in qFlipper, then Apps > Scripts > 0003_ping.
checkSdkCompatibility(1, 0);

let eventLoop = require("event_loop");
let gui = require("gui");
let dialogView = require("gui/dialog");
let serial = require("serial");

let app = {
    eventLoop: eventLoop,
    serial: serial,
    sent: 0,
    view: dialogView.makeWith({ header: "Ping the Pico", text: "Press Ping", center: "Ping" }),
};

eventLoop.subscribe(app.view.input, function (_sub, button, app) {
    if (button === "center") {
        app.sent = app.sent + 1;
        app.serial.readAny(10);                                  // throw away anything old
        app.serial.write("PING " + app.sent.toString() + "\n");
        let reply = app.serial.readln(1000);                     // undefined if nothing in 1 s
        if (reply === undefined) {
            app.view.set("text", "Sent " + app.sent.toString() + "\nNo answer");
        } else {
            app.view.set("text", "Sent " + app.sent.toString() + "\nPico: " + reply);
        }
    }
}, app);

eventLoop.subscribe(gui.viewDispatcher.navigation, function (_sub, _item, app) {
    app.eventLoop.stop();
}, app);

serial.setup("usart", 115200);   // pins 13 (TX) and 14 (RX), as in say.js
gui.viewDispatcher.switchTo(app.view);
eventLoop.run();
serial.end();
