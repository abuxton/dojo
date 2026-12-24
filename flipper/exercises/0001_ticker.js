// Lesson 0001 – carry state through the event loop, no closures and no app object.
// Install: drag this into SD Card/apps/Scripts/ in qFlipper, then Apps > Scripts > 0001_ticker.
// A timer fires once a second, the LED blinks, the count goes up, and it stops itself at 10.
checkSdkCompatibility(1, 0);

let eventLoop = require("event_loop");
let notify = require("notification");

let ticker = eventLoop.timer("periodic", 1000);

// subscribe(contract, callback, ...extra arguments)
// The callback gets: the subscription, the event item (undefined for a timer),
// then the extras: here count, notify and eventLoop, in that order.
eventLoop.subscribe(ticker, function (_sub, _item, count, notify, eventLoop) {
    count = count + 1;
    print("Tick", count);
    notify.blink("green", "short");
    if (count >= 10) {
        eventLoop.stop();
    }
    // Return the extras for next time, the same number and in the same order.
    return [count, notify, eventLoop];
}, 0, notify, eventLoop);

eventLoop.run();
print("Done");
