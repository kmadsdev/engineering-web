// What an await costs in JavaScript when there's nothing to wait for. Started by cost.py.
const N = 20000, ROUNDS = 40;
const plain = x => x + 1;
const easy = async x => x + 1;
const ready = Promise.resolve(1);
const rows = {
  "a call": async () => { let s = 0; for (let i = 0; i < N; i += 1) s = plain(s); return s; },
  "await a number": async () => { let s = 0; for (let i = 0; i < N; i += 1) s += await 1; return s; },
  "await a promise that's done": async () => { let s = 0; for (let i = 0; i < N; i += 1) s += await ready; return s; },
  "await an async function": async () => { let s = 0; for (let i = 0; i < N; i += 1) s = await easy(s); return s; },
};
(async () => {
  const best = {};
  for (let r = 0; r < ROUNDS; r += 1) {
    for (const [name, run] of Object.entries(rows)) {
      const from = process.hrtime.bigint();
      if (await run() !== N) throw new Error(name);
      const took = Number(process.hrtime.bigint() - from) / N;
      best[name] = Math.min(best[name] ?? Infinity, took);
    }
  }
  for (const [name, ns] of Object.entries(best)) console.log(`Node ${process.versions.node.split(".")[0]}|${name}|${ns.toFixed(1)}`);
})();
