// n async functions wait for one promise. Started by memory.py.
const fs = require("fs");
const n = Number(process.argv[2]);
let open;
const signal = new Promise((resolve) => { open = resolve; });
let done = 0;
async function handler(page) {
  await signal;
  done += page;
}
function report() {
  for (let i = 0; i < 3; i++) global.gc();
  console.log("ready " + process.memoryUsage().heapUsed);
  fs.readSync(0, Buffer.alloc(1));
}
for (let i = 0; i < 500; i++) handler(i);
report();
for (let i = 0; i < n; i++) handler(i);
report();
process.exit(0);
