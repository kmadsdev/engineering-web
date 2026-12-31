// At most `places` calls at the same time. Every begin gets its ticket at once, and an error keeps no place occupied.
const { Ticket, all, clock, sleep, run, say } = require("./step3.js");

const limit = places => {
  const line = [];
  let busy = 0;
  const next = () => {
    if (busy >= places || line.length === 0) return;
    busy += 1;
    const { begin, resolve } = line.shift();
    const job = new Ticket(begun => begun(begin()));   // also catches a begin that throws
    const leave = () => { busy -= 1; next(); };
    job.then(leave, leave);
    resolve(job);
  };
  return begin => new Ticket(resolve => { line.push({ begin, resolve }); next(); });
};
let running = 0, most = 0, failed = 0;
const call = async i => {
  most = Math.max(most, ++running);
  await sleep(20);
  running -= 1;
  if (i % 50 === 0) throw new Error("call " + i);
};
const door = limit(10);
all(Array.from({ length: 200 }, (_, i) => door(() => call(i)).catch(() => { failed += 1; })))
  .then(() => say(`200 calls, at most ${most} at a time, ${failed} failed`));
run();
