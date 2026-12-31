// Four slow jobs fill Node's hidden thread pool, and a small file has to wait. Run: node pool.js        or: python3 pool.py
const crypto = require("node:crypto");
const fs = require("node:fs");
const { fork } = require("node:child_process");

const hash = () => new Promise((done) => crypto.pbkdf2("secret", "salt", 200000, 32, "sha256", done));
const pause = (ms) => new Promise((done) => setTimeout(done, ms));
const median = (list) => list.sort((a, b) => a - b)[list.length >> 1];

async function measure() {
  const alone = [];
  for (let i = 0; i < 5; i++) {
    const start = performance.now();
    await hash();
    alone.push(performance.now() - start);
  }
  const row = [median(alone)];
  for (const jobs of [0, 3, 4]) {
    const reads = [], timers = [];
    for (let i = 0; i < 5; i++) {
      const running = Array.from({ length: jobs }, hash);
      await pause(2);
      const start = performance.now();
      setTimeout(() => timers.push(performance.now() - start), 5);
      await fs.promises.readFile(__filename);
      reads.push(performance.now() - start);
      await Promise.all(running);
      await pause(10);
    }
    row.push(median(reads), median(timers));
  }
  process.send(row);
}

if (process.send) measure();
else (async () => {
  console.log("median of 5, in ms   one hash alone   read a small file while 0, 3, 4 hashes run   a 5 ms timer beside 4 hashes");
  for (const size of [4, 5]) {
    const child = fork(__filename, { env: { ...process.env, UV_THREADPOOL_SIZE: String(size) } });
    const [alone, none, , three, , four, timer] = await new Promise((done) => child.once("message", done));
    child.disconnect();
    console.log(`pool of ${size} threads${alone.toFixed(0).padStart(19)}${[none, three, four].map((x) => x.toFixed(1).padStart(12)).join("")}${timer.toFixed(1).padStart(32)}`);
  }
})();
