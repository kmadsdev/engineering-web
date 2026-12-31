// More questions about the order, each in a fresh turn. Run: node order2.js        or, with the two other loops: python3 order2.py
const later = (ms) => new Promise((done) => setTimeout(done, ms));
const ask = (name) => {
  const seen = [], note = (what) => () => seen.push(what);
  setTimeout(note("setTimeout 0"), 0);
  setImmediate(note("setImmediate"));
  process.nextTick(note("nextTick"));
  Promise.resolve().then(note("promise"));
  seen.push("the code itself");
  setTimeout(() => console.log(`${name}: ${seen.join(" > ")}`), 30);
};

(async () => {
  setTimeout(ask, 1, "Node, in the callback of a timer");
  await later(60);
  ask("Node, after an await");
  await later(60);
  const waits = await Promise.all(Array.from({ length: 300 }, async () => {
    await later(20 * Math.random());         // so that they begin at different moments
    const start = performance.now();
    await later(3);
    return performance.now() - start;
  }));
  console.log("Node, 300 timers of 3 ms: some fire before 3 ms:", waits.some((x) => x < 3), "- before 2 ms:", waits.some((x) => x < 2));
})();
