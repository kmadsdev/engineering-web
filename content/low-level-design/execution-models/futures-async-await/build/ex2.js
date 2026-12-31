// Trying again: takes a function that begins the work, not a ticket.
const { sleep, run, say } = require("./step3.js");

async function retry(begin, tries) {
  for (let n = 1; ; n += 1) {
    try { return await begin(); } catch (error) {
      if (n >= tries) throw error;
      say(`try ${n}: ${error.message}`);
      await sleep(50 * n);
    }
  }
}
let calls = 0;
const print = async () => {
  await sleep(20);
  calls += 1;
  if (calls < 3) throw new Error("paper jam");
  return "100 pages";
};
(async () => {
  say("with a function: " + await retry(print, 3) + `, begun ${calls} times`);
  calls = 0;
  const ticket = print();
  await retry(() => ticket, 3).catch(error => say(`with a ticket: ${error.message}, begun ${calls} time`));
})();
run();
