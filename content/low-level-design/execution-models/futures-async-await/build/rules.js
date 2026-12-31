// Plays the same small cases with Node's own Promise and with a ticket of ours, and compares what happened in which order.
// node rules.js            all cases with step2.js
// node rules.js differences  two cases in which Node does something else
// node rules.js at-once    the same with one rule of step2.js broken: at-once, last-word, no-takeover
const fs = require("fs");

const BREAK = {
  "at-once": [/queueMicrotask\(call\)/g, "call()"],
  "last-word": [/if \(!used\) \{ used = true; go\(value\); \}/, "go(value);"],
  "no-takeover": [/typeof then !== "function"/, "true"],
};
let { Ticket } = require("./step2.js");
const differences = process.argv[2] === "differences", broken = differences ? undefined : process.argv[2];
if (broken) {
  if (!Object.hasOwn(BREAK, broken)) { console.log("Say one of: differences, " + Object.keys(BREAK).join(", ")); process.exit(1); }
  const source = fs.readFileSync(require.resolve("./step2.js"), "utf8"), changed = source.replace(...BREAK[broken]);
  if (changed === source) throw new Error("the line to break wasn't found");
  const m = { exports: {} };
  new Function("module", "require", changed)(m, { main: null });
  Ticket = m.exports.Ticket;
}
const later = (P, value, ms = 1) => new P(resolve => setTimeout(resolve, ms, value));
const boom = () => { throw new Error("boom"); };
const text = x => (x instanceof Error ? x.constructor.name : String(x));
const CASES = {
  "begins at once": (P, log) => { new P(() => log("inside")); log("after"); },
  "answer comes after the line": (P, log) => { P.resolve(1).then(log); log("line"); },
  "three waiters in order": (P, log) => { const p = later(P, "x"); for (const n of [1, 2, 3]) p.then(v => log(v + n)); },
  "asked again much later": (P, log) => { const p = P.resolve("x"); setTimeout(() => p.then(log), 3); },
  "second word doesn't count": (P, log) => { new P(r => { r(1); r(2); }).then(log); },
  "error after success": (P, log) => { new P((r, f) => { r(1); f(2); }).then(log, log); },
  "success after error": (P, log) => { new P((r, f) => { f("bad"); r(1); }).then(log, e => log("failed " + e)); },
  "throw while beginning": (P, log) => { new P(boom).then(log, log); },
  "throw after success": (P, log) => { new P(r => { r(1); boom(); }).then(log, log); },
  "throw in a then": (P, log) => { P.resolve(1).then(boom).then(log, log); },
  "own handler misses own throw": (P, log) => { P.resolve(1).then(boom, () => log("no")).catch(() => log("next one")); },
  "error skips a then": (P, log) => { P.reject("bad").then(() => log("no")).then(() => log("no"), e => log("caught " + e)); },
  "after a catch all is well": (P, log) => { P.reject("bad").catch(() => "good").then(log); },
  "value skips a catch": (P, log) => { P.resolve(1).catch(() => log("no")).then(log); },
  "no function given": (P, log) => { P.resolve(1).then(null).then("x").then(log); },
  "nothing returned": (P, log) => { P.resolve(1).then(() => {}).then(log); },
  "then gives a new one": (P, log) => { const p = P.resolve(1); log(p.then(x => x) === p); },
  "resolve gives the same": (P, log) => { const p = P.resolve(1); log(P.resolve(p) === p); },
  "ticket for a ticket": (P, log) => { new P(r => r(later(P, "inner"))).then(log); },
  "ticket for a failed ticket": (P, log) => { new P(r => r(P.reject("inner"))).then(log, e => log("failed " + e)); },
  "then returns a ticket": (P, log) => { P.resolve(1).then(() => later(P, "waited")).then(log); },
  "waits for itself": (P, log) => { let r; const p = new P(f => { r = f; }); r(p); p.then(log, log); },
  "locked to a slow one": (P, log) => { new P(r => { r(later(P, "slow")); r("quick"); }).then(log); },
  "failing with a ticket": (P, log) => { new P((r, f) => f(P.resolve(1))).then(log, e => log(e instanceof P)); },
  "foreign thenable": (P, log) => { P.resolve({ then: r => r("foreign") }).then(log); },
  "thenable that says two things": (P, log) => { P.resolve({ then: (r, f) => { r("one"); f("two"); } }).then(log, log); },
  "thenable that throws": (P, log) => { P.resolve({ then: boom }).then(log, log); },
  "then that can't be read": (P, log) => { P.resolve({ get then() { return boom(); } }).then(log, log); },
  "then that's no function": (P, log) => { P.resolve({ then: 5 }).then(v => log(v.then)); },
  "thenable that calls late and twice": (P, log) => { P.resolve({ then: r => queueMicrotask(() => { r("one"); r("two"); }) }).then(log); },
  "thenable that gives a thenable": (P, log) => { P.resolve({ then: r => r({ then: q => q("deep") }) }).then(log); log("line"); },
  "then gives back its own ticket": (P, log) => { const p = P.resolve(1).then(() => p); p.then(log, log); },
  "throw of nothing": (P, log) => { P.resolve().then(() => { throw undefined; }).then(() => log("no"), e => log("failed " + e)); },
  "handler added between two chains": (P, log) => { const p = P.resolve(); p.then(() => { log("a"); p.then(() => log("late")); }).then(() => log("b")); p.then(() => log("c")).then(() => log("d")); },
  "a returned failure costs two turns": (P, log) => { P.resolve().then(() => P.reject("bad")).catch(log); P.resolve().then(() => log(1)).then(() => log(2)).then(() => log(3)).then(() => log(4)); },
  "two chains take turns": (P, log) => { for (const n of ["a", "b"]) P.resolve().then(() => log(n + 1)).then(() => log(n + 2)).then(() => log(n + 3)); },
  "a returned ticket costs two turns": (P, log) => {
    P.resolve().then(() => P.resolve("a")).then(log);
    P.resolve().then(() => log(1)).then(() => log(2)).then(() => log(3)).then(() => log(4));
  },
  "usable with await": (P, log) => { (async () => { log(await later(P, "awaited")); try { await P.reject("bad"); } catch (e) { log("caught " + e); } })(); },
};
const DIFFERENCES = {
  "await beside another chain": (P, log) => { (async () => { await P.resolve(); log("awaited"); })(); P.resolve().then(() => log(1)).then(() => log(2)).then(() => log(3)); },
  "made without a function": (P, log) => { new P(5).then(log, () => log("a failed ticket")); },
};
const play = async (P, body) => {
  const rows = [];
  try { body(P, x => rows.push(text(x))); } catch (error) { rows.push("escaped " + text(error)); }
  await new Promise(done => setTimeout(done, 25));
  return rows.join(" ");
};
process.on("unhandledRejection", () => {});
(async () => {
  const cases = differences ? DIFFERENCES : CASES;
  const results = await Promise.all(Object.entries(cases).map(async ([name, body]) => [name, await play(Promise, body), await play(Ticket, body)]));
  const wrong = results.filter(([, node, ours]) => node !== ours);
  if (broken) for (const [name, node, ours] of wrong) console.log(`${name.padEnd(34)} Node: ${node.padEnd(16)} ours: ${ours || "(nothing)"}`);
  else for (const [name, node, ours] of results) console.log(`${name.padEnd(34)} ${node.padEnd(22)} ${ours.padEnd(22)} ${node === ours ? "equal" : "DIFFERENT"}`);
  console.log(`${results.length - wrong.length} of ${results.length} cases are equal`);
})();
