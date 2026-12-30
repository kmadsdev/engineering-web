// Loads settings from four layers, checks them all before it starts, and shows half a change. Run: node config_lab.mjs
const schema = {                                                      // name: [parse, default]
  DB_HOST:        [s => s || fail('is empty'), undefined],
  DB_TIMEOUT:     [duration, '5s'],
  DB_POOL:        [s => int(s, 1, 200), '20'],
  REFUNDS_PAUSED: [s => ({ true: true, false: false })[s] ?? fail('want true or false'), 'false'],
};
function fail(why) { throw new Error(why); }
function int(s, lo, hi) { return /^\d+$/.test(s) && +s >= lo && +s <= hi ? +s : fail(`want a whole number from ${lo} to ${hi}`); }
function duration(s) { const m = /^(\d+)(ms|s|m)$/.exec(s) ?? fail('needs a unit: 5ms, 5s or 5m'); return m[1] * { ms: 1, s: 1e3, m: 6e4 }[m[2]]; }
function load(layers) {                                               // later layers win
  const cfg = {}, origin = {}, errors = [];
  for (const [layer, values] of Object.entries(layers)) for (const k of Object.keys(values))
    if (!(k in schema)) errors.push(`${k} from ${layer}: unknown name`);
  for (const [k, [parse, preset]] of Object.entries(schema)) {
    let raw = preset, from = 'default';
    for (const [layer, values] of Object.entries(layers)) if (k in values) { raw = values[k]; from = layer; }
    if (raw === undefined) { errors.push(`${k}: missing, and it has no default`); continue; }
    try { cfg[k] = parse(raw); origin[k] = from; } catch (e) { errors.push(`${k}="${raw}" from ${from}: ${e.message}`); }
  }
  return { cfg: Object.freeze(cfg), origin, errors };
}
const file = { DB_HOST: 'db-1.eu', DB_TIMEOUT: '5s', DB_POOL: '40' };
console.log('good start');
const a = load({ 'orders.conf': file, environment: { DB_POOL: '60' }, 'command line': { DB_TIMEOUT: '800ms' } });
for (const k in a.cfg) console.log(`  ${k.padEnd(15)} ${String(a.cfg[k]).padEnd(8)} ${a.origin[k]}`);
console.log('bad start');
const b = load({ 'orders.conf': { DB_TIMEOUT: '5', DB_POOL: '0' }, environment: { REFUNDS_PAUSED: 'no', DB_POOOL: '60' } });
for (const e of b.errors) console.log('  ' + e);
console.log('  the usual shortcut: Boolean("false") =', Boolean('false'), ' Number("") =', Number(''), ' parseInt("5s") =', parseInt('5s'));
// ---------------------------------------------------------------- 1,000 requests while host and password change
const tick = () => new Promise(k => setImmediate(k)), A = { host: 'db-1', pass: 'one' }, B = { host: 'db-2', pass: 'two' };
async function run(change, request) {
  const live = { now: { ...A } }, seen = {};
  const work = Array.from({ length: 1000 }, async (_, i) => { for (let n = i % 100; n > 0; n--) await tick();
    const got = await request(live); seen[got] = (seen[got] ?? 0) + 1; });
  for (let n = 0; n < 50; n++) await tick();
  await change(live); await Promise.all(work); return JSON.stringify(seen).replace(/"/g, '');
}
const inPlace = async l => { l.now.host = B.host; await tick(); await tick(); l.now.pass = B.pass; }, swap = async l => { l.now = Object.freeze({ ...B }); };
const twice = async l => { const h = l.now.host; await tick(); return h + '/' + l.now.pass; };
const once = async l => { const c = l.now, h = c.host; await tick(); return h + '/' + c.pass; };
console.log('change field by field, request reads twice :', await run(inPlace, twice));
console.log('pointer swap,          request reads twice :', await run(swap, twice));
console.log('pointer swap,          request reads once  :', await run(swap, once));
