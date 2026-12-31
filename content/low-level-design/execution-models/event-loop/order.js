// Which callback runs first? Run: node order.js, or ten times: python3 order.py
const fs = require("node:fs");
const seen = [];
const note = (name) => seen.push(name);

setTimeout(() => note("setTimeout 0"), 0);
setImmediate(() => note("setImmediate"));
Promise.resolve().then(() => note("promise"));
process.nextTick(() => note("nextTick"));
note("the script itself");

fs.readFile(__filename, () => {
  const inside = [];
  setTimeout(() => { inside.push("setTimeout 0"); console.log(JSON.stringify([seen, inside])); }, 0);
  setImmediate(() => inside.push("setImmediate"));
  Promise.resolve().then(() => inside.push("promise"));
  process.nextTick(() => inside.push("nextTick"));
  inside.push("the callback itself");
});
