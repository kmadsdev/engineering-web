// Two async functions take turns. Started by switch.py
let steps = 0;
async function player(n) { for (let i = 0; i < n; i++) { steps++; await undefined; } }
async function main() {
  let best = 1e9;
  for (let r = 0; r < 12; r++) {
    const t0 = process.hrtime.bigint();
    await Promise.all([player(200000), player(200000)]);
    best = Math.min(best, Number(process.hrtime.bigint() - t0) / 400000);
  }
  console.log("Node, await|" + best.toFixed(1));
}
main();
