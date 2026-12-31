// What to do with several tickets, and a clock that's only a number.
const { Ticket } = require("./step2.js");

const all = tickets => new Ticket((resolve, reject) => {
  const values = [];
  let missing = tickets.length;
  if (missing === 0) resolve(values);
  tickets.forEach((ticket, i) => Ticket.resolve(ticket).then(value => {
    values[i] = value;                                 // the place in the list, not the order of arrival
    if (--missing === 0) resolve(values);
  }, reject));
});
const race = tickets => new Ticket((resolve, reject) => {
  for (const ticket of tickets) Ticket.resolve(ticket).then(resolve, reject);
});

const clock = { now: 0, alarms: [] };
const sleep = (ms, signal) => new Ticket((resolve, reject) => {
  if (signal?.aborted) return reject(signal.reason);
  const alarm = { at: clock.now + ms, ring: resolve };
  clock.alarms.push(alarm);
  signal?.addEventListener("abort", () => {
    clock.alarms = clock.alarms.filter(other => other !== alarm);
    reject(signal.reason);
  }, { once: true });
});
const run = () => setImmediate(() => {                 // everybody who could go on has done so
  if (clock.alarms.length === 0) return;
  clock.alarms.sort((a, b) => a.at - b.at);
  const next = clock.alarms.shift();
  clock.now = next.at;
  next.ring();
  run();
});
const say = words => console.log(String(clock.now).padStart(4) + " ms  " + words);
module.exports = { Ticket, all, race, clock, sleep, run, say };

if (require.main === module) {
  const suit = () => sleep(80).then(() => "suit"), papers = () => sleep(120).then(() => "papers");
  const shoes = () => sleep(240).then(() => "shoes");
  all([shoes(), suit(), papers()]).then(things => say("all: " + things));
  race([shoes(), suit(), papers()]).then(first => say("race: " + first));
  run();
}
