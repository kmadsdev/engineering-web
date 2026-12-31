// Every way in which up to three parts can end, and what all, allSettled, race and any make of it. The leftmost part ends first.
// node outcomes.js          nine of the 40 rows        node outcomes.js 40      every row
const make = (how, i) => new Promise((resolve, reject) => {
  if (how === "done") setTimeout(resolve, 5 * (i + 1), i + 1);
  if (how === "failed") setTimeout(reject, 5 * (i + 1), new Error(i + 1));
});
const show = x => (x instanceof AggregateError ? `${x.errors.length} errors` : x instanceof Error ? `error ${x.message}`
  : Array.isArray(x) ? (typeof x[0] === "object" ? `${x.length} notes` : `values [${x}]`) : `value ${x}`);
const ends = async p => {
  let alarm;
  const never = new Promise(done => { alarm = setTimeout(done, 60, "never"); });
  const result = await Promise.race([p.then(show, show), never]);
  clearTimeout(alarm);
  return result;
};
// The rules, written by hand from the manual, against which each of the 160 answers is held.
const first = (parts, how) => parts.indexOf(how) + 1;
const RULES = {
  all: p => (first(p, "failed") ? `error ${first(p, "failed")}` : p.includes("never") ? "never" : `values [${p.map((_, i) => i + 1)}]`),
  allSettled: p => (p.includes("never") ? "never" : p.length ? `${p.length} notes` : "values []"),
  race: p => { const i = p.findIndex(x => x !== "never"); return i < 0 ? "never" : `${p[i] === "done" ? "value" : "error"} ${i + 1}`; },
  any: p => (first(p, "done") ? `value ${first(p, "done")}` : p.includes("never") ? "never" : `${p.length} errors`),
};
const rows = [[]];
for (const n of [1, 2, 3]) rows.push(...rows.filter(r => r.length === n - 1).flatMap(r => ["done", "failed", "never"].map(x => [...r, x])));
const CHOSEN = ["", "done done done", "done failed done", "failed done done", "failed failed failed", "done done never", "failed done never", "never done done", "never never never"];
(async () => {
  const table = await Promise.all(rows.map(async parts => {
    const answers = await Promise.all(Object.keys(RULES).map(name => ends(Promise[name](parts.map(make)))));
    Object.values(RULES).forEach((rule, i) => { if (rule(parts) !== answers[i]) throw new Error([parts, answers[i], rule(parts)].join(" | ")); });
    return [parts.join(" ") || "(no part at all)", ...answers];
  }));
  const line = cells => cells.map((c, i) => c.padEnd([23, 16, 13, 9, 9][i])).join(" ").trimEnd();
  console.log(line(["three parts", ...Object.keys(RULES)]));
  for (const row of table) if (process.argv[2] === "40" || CHOSEN.includes(row[0].replace("(no part at all)", ""))) console.log(line(row));
  console.log(`${table.length} rows, ${table.length * 4} answers as the rules say`);
})();
