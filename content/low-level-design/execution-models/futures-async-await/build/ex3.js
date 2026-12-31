// A cobbler who never leaves a shoe open: he looks at the signal only between two steps.
const { sleep, run, say } = require("./step3.js");
const { within } = require("./step4.js");

const cobbler = careful => async signal => {
  let steps = 0, open = false;
  try {
    while (steps < 10 && !signal.aborted) {
      open = true;
      await sleep(60, careful ? undefined : signal);   // cuts the old seam
      await sleep(30, careful ? undefined : signal);   // sews the new one
      open = false;
      steps += 1;
    }
  } finally { say(`${careful ? "careful" : "at once"}: stops after ${steps} steps, the shoe is ${open ? "OPEN" : "closed"}`); }
};
within(300, cobbler(false), "sneakers");
within(300, cobbler(true), "sneakers");
run();
