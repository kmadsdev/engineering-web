// Four programs in a row, and the last one never finishes in time: who gives up when? Run: python3 run.py deadline
import { form, text } from './message.mjs';
import { Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { left, near, now, sleep, SLOW, tube } from './clock.mjs';

const NAMES = ['page', 'archive', 'darkroom', 'negatives'], WORK = 20, SEARCH = 400;
async function run(mode) {
  const seen = NAMES.map(() => ({})), ask = form(text(1, 'stadium')), path = '/newspaper.v1.Archive/GetPhoto';
  let start = 0, said = '', next = null;
  const stamp = (i, what, value = near(now() - start)) => { seen[i][what] ??= value; };
  const go = (session, context) => one(mode === 'new' ? call(session, path, ask, { signal: AbortSignal.timeout(250 * SLOW) }) : callWithin(session, path, ask, context));
  for (let i = NAMES.length - 1; i > 0; i--) {
    const below = next;
    const method = async function* (message, given) {
      stamp(i, 'got');
      let context = given;
      if (mode === 'reserve') context = within(given.end - now() - 30, given);          // 20 for the way there and back, 10 to say something
      if (mode !== 'new') stamp(i, 'left', left(context.end));
      try {
        await sleep(below ? WORK : SEARCH, mode === 'new' ? undefined : context.signal);
        if (below) { stamp(i, 'asks'); await go(below, context); }
        yield ask;
      } catch (error) {
        throw error instanceof Status && mode === 'reserve' ? error : new Status(4, `${NAMES[i]} had no more time`);
      } finally { stamp(i, 'stop'); }
    };
    const server = await serve({ [path]: mode === 'new' ? method : timed(method) });
    next = connect((await tube(() => server.address().port)).port);
  }
  await sleep(60);
  start = now(); stamp(0, 'got'); stamp(0, 'asks'); stamp(0, 'left', 250);
  await go(next, within(250)).catch(error => { said = `${error.code} ${error.message}`; });
  stamp(0, 'stop');
  while (seen.some(s => s.stop === undefined)) await sleep(5);
  console.log({ new: 'a new 250 ms at every station, and no word to the others', passed: 'the time that is left travels along',
    reserve: 'the same, and every station keeps 30 ms for its answer' }[mode]);
  const limit = (s, i) => mode !== 'new' ? `may use ${String(s.left).padStart(3)}` : i === 3 ? 'has no limit' : `gives the next one 250 from ${String(s.asks).padStart(2)} on`;
  seen.forEach((s, i) => console.log(`  ${NAMES[i].padEnd(10)} starts at ${String(s.got).padStart(3)}, ${limit(s, i)}, stops at ${String(s.stop).padStart(3)}`));
  console.log(`  work after 250 ms, all stations together: ${seen.reduce((sum, s) => sum + Math.max(0, s.stop - 250), 0)} ms. The page heard: ${mode === 'new' ? 'nothing' : said}`);
}
for (const mode of ['new', 'passed', 'reserve']) await run(mode);
process.exit();
