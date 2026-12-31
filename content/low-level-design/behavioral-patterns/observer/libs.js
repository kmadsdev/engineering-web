// The 55 pairs of rules.py against Node's EventEmitter and EventTarget. Started by libs.py.
const { EventEmitter } = require("node:events");
const kinds = {
  EventEmitter: () => { const e = new EventEmitter(); return { on: f => e.on("news", f), off: f => e.off("news", f), fire: () => e.emit("news") }; },
  EventTarget: () => { const t = new EventTarget(); return { on: f => t.addEventListener("news", f), off: f => t.removeEventListener("news", f), fire: () => t.dispatchEvent(new Event("news")) }; },
};
const what = process.argv[2];
if (what === "pairs")
  for (const [name, make] of Object.entries(kinds))
    for (let n = 1; n <= 5; n++) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const s = make(), called = [], calls = [];
      for (let k = 0; k < n; k++) { calls[k] = () => { called.push(k); if (k === i) s.off(calls[j]); }; s.on(calls[k]); }
      s.fire();
      console.log(name, n, i, j, called.join(","), "returns");
    }
if (what === "added")
  for (const [name, make] of Object.entries(kinds))
    for (const who of [0, 2]) {                         // three listeners, and the first or the last one adds a fourth
      const s = make(), called = [];
      for (let k = 0; k < 3; k++) s.on(() => { called.push(k); if (k === who && called.length <= 3) s.on(() => called.push(3)); });
      s.fire();
      console.log(name, who, called.join(","));
    }
if (what === "same") {
  const ice = new EventTarget(), stop = new AbortController();
  let calls = 0;
  ice.addEventListener("news", () => calls++);
  ice.removeEventListener("news", () => calls++);          // looks the same, is another function
  ice.dispatchEvent(new Event("news"));
  console.log("removed with a second arrow function: called", calls, "time");
  calls = 0;
  const other = new EventTarget();
  other.addEventListener("news", () => calls++, { signal: stop.signal });
  stop.abort();                                            // the handle
  other.dispatchEvent(new Event("news"));
  console.log("left through the signal: called", calls, "times");
  const twice = () => calls++, target = new EventTarget(), emitter = new EventEmitter();
  calls = 0; for (let k = 0; k < 2; k++) target.addEventListener("news", twice);
  target.dispatchEvent(new Event("news"));
  console.log("the same function entered twice, EventTarget: called", calls, "time");
  calls = 0; for (let k = 0; k < 2; k++) emitter.on("news", twice);
  emitter.emit("news");
  const both = calls;
  calls = 0; emitter.off("news", twice); emitter.emit("news");
  console.log("the same function entered twice, EventEmitter: called", both, "times, after one off() still", calls);
}
if (what === "warn") {
  process.on("warning", w => console.log(`${w.name}: ${w.message}`));
  const ice = new EventEmitter();
  for (let k = 1; k <= 11; k++) ice.on("news", () => {});   // eleven windows, and nobody left
}
