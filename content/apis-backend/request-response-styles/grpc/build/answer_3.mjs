// Exercise 3: repeat what may be repeated, inside one end. Run: python3 run.py answer_3
import { form, text } from './message.mjs';
import { Status } from './step1.mjs';
import { connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { near, now, sleep } from './clock.mjs';

export async function retry(attempt, context, { most = 3, first = 10, codes = [14] } = {}) {
  for (let n = 1; ; n++) {
    try { return [await attempt(), n]; }
    catch (error) {
      const wait = first * 2 ** (n - 1) * (0.8 + 0.4 * Math.random());    // the same spread as gRPC's own retry
      if (!codes.includes(error.code) || n === most || now() + wait >= context.end) throw Object.assign(error, { n });
      await sleep(wait, context.signal);
    }
  }
}
let calls = 0;
const server = await serve({
  '/a/BusyTwice': timed(async function* () { if (++calls <= 2) throw new Status(14, 'starting up'); yield form(text(1, 'photo')); }),
  '/a/NotThere': timed(async function* () { throw new Status(5, 'no such photo'); }),
  '/a/Slow': timed(async function* (message, context) { await sleep(400, context.signal); yield message; }),
});
const session = connect(server.address().port);
for (const path of ['/a/BusyTwice', '/a/NotThere', '/a/Slow']) {
  const context = within(250), start = now(), about = () => `${now() - start < 100 ? 'under 100' : near(now() - start)} ms`;
  try {
    const [, n] = await retry(() => one(callWithin(session, path, form(text(1, 'stadium')), context)), context);
    console.log(`${path.padEnd(13)} status 0 at attempt ${n}, ${about()}`);
  } catch (error) { console.log(`${path.padEnd(13)} status ${error.code} at attempt ${error.n}, ${about()}`); }
}
process.exit();
