// Thirty moves of 1 ms, and a bell that should ring after 5 ms. Run: node basti.js        or: python3 basti.py
const move = () => { const end = performance.now() + 1; while (performance.now() < end); };
const ways = {
  "one function with 30 moves": () => { for (let i = 0; i < 30; i++) move(); },
  "30 promises in a chain": async () => { for (let i = 0; i < 30; i++) { move(); await null; } },
  "30 x nextTick": (left = 30) => { move(); if (left > 1) process.nextTick(ways["30 x nextTick"], left - 1); },
  "30 x setImmediate": (left = 30) => { move(); if (left > 1) setImmediate(ways["30 x setImmediate"], left - 1); },
};
const bell = (way) => new Promise((done) => {
  const start = performance.now();
  setTimeout(() => done(performance.now() - start), 5);
  way();
});
(async () => {
  const rang = Object.fromEntries(Object.keys(ways).map((name) => [name, []]));
  for (let round = 0; round < 15; round++) {
    for (const name in ways) {
      rang[name].push(await bell(ways[name]));
      await new Promise((done) => setTimeout(done, 40));      // let the rest of the moves end
    }
  }
  console.log("30 moves of 1 ms as         the bell for 5 ms rings after (median of 15)");
  for (const name in rang) {
    console.log(name.padEnd(28) + rang[name].sort((a, b) => a - b)[7].toFixed(1).padStart(5) + " ms");
  }
})();
