// Keeps the first letters of 200 long texts. Run: node keep.js
require("v8").setFlagsFromString("--expose_gc");
const gc = require("vm").runInNewContext("gc");       // lets the program ask for a clean-up of memory
const used = () => { gc(); gc(); return process.memoryUsage().heapUsed + process.memoryUsage().external; };
function keep(letters, copy) {
  const kept = [], start = used();
  for (let i = 0; i < 200; i++) {
    const whole = Buffer.alloc(1_000_000, 120 + i % 3).toString("latin1");
    const piece = whole.slice(0, letters);
    kept.push(copy ? Buffer.from(piece).toString() : piece);
  }
  const mb = Math.round((used() - start) / 1e6);
  console.log(`${letters} letters, ${copy ? "copied" : "slice "}: ${String(mb).padStart(4)} MB stay for ${kept.length} pieces`);
}
keep(20, false);
keep(12, false);
keep(20, true);
