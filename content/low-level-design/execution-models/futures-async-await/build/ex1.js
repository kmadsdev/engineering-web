// allSettled: waits for every ticket and never fails.
const { Ticket, all, sleep, run, say } = require("./step3.js");

const allSettled = tickets => all(tickets.map(ticket => Ticket.resolve(ticket).then(
  value => ({ state: "done", value }), error => ({ state: "failed", reason: error.message }))));

const papers = sleep(120).then(() => { throw new Error("machine broken"); });
allSettled([sleep(80).then(() => "suit"), papers]).then(notes => say(JSON.stringify(notes)));
allSettled([]).then(notes => say(JSON.stringify(notes)));
run();
