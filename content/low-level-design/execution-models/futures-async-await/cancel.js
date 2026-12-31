// The rows for JavaScript in cancel.py.
const { setTimeout: sleep } = require("timers/promises");

async function work(called, signal) {
  let steps = 0;
  try {
    while (steps < 10) {
      await sleep(5, undefined, { signal });
      steps += 1;
      if (steps === 3) called();
    }
  } catch (error) { if (error.name !== "AbortError") throw error; }
  return steps;
}
(async () => {
  let job;
  const winner = await Promise.race([new Promise(called => { job = work(() => called("too late")); }), sleep(1000, "never")]);
  if (winner !== "too late") throw new Error(winner);
  console.log("Promise.race, and nobody calls the loser|" + await job);
  const stop = new AbortController();
  console.log("AbortController, and the work gets the signal|" + await work(() => stop.abort(), stop.signal));
  const deaf = new AbortController();
  console.log("AbortController, and the signal isn't passed on|" + await work(() => deaf.abort()));
  process.exit(0);
})();
