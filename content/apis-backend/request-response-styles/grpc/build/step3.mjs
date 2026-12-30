// Step 3: an end that travels along, and "never mind". Run: python3 run.py step3 | step3 slow | step3 nevermind
import { form, number, read, text } from './message.mjs';
import { Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { left, now, say, sleep, SLOW, tube } from './clock.mjs';

const UNITS = { H: 3600e3, M: 60e3, S: 1e3, m: 1, u: 1e-3, n: 1e-6 };
export function timeLeft(header) {                 // 'grpc-timeout: 250m' -> 250
  if (header === undefined) return Infinity;       // nobody named an end: the call may take forever
  const parts = /^(\d{1,8})([HMSmun])$/.exec(header);
  if (!parts) throw new Status(13, `grpc-timeout "${header}"`);
  return parts[1] * UNITS[parts[2]];
}
export function within(ms, parent = {}) {          // a context that ends after ms, and never later than its parent
  const end = Math.min(now() + ms, parent.end ?? Infinity), signals = parent.signal ? [parent.signal] : [];
  const wait = Math.max(0, Math.round((end - now()) * SLOW));
  if (wait < 2 ** 31) signals.push(AbortSignal.timeout(wait));     // a longer timer would ring at once: nobody waits 24 days
  return { ...parent, end, signal: signals.length ? AbortSignal.any(signals) : undefined };
}
const why = (error, context) => error instanceof Status || !context.signal?.aborted ? error
  : now() > context.end - 5 ? new Status(4, 'the time is over') : new Status(1, 'canceled');

export async function* callWithin(session, path, message, context) {       // around the client's call
  const rest = context.end - now();
  if (rest <= 0) throw new Status(4, 'no time left before the call');
  const headers = rest === Infinity ? {} : { 'grpc-timeout': `${Math.ceil(rest)}m` };
  try { yield* call(session, path, message, { headers, signal: context.signal }); }
  catch (error) { throw error.code === 1 ? why(new Error(), context) : error; }
}
export const timed = method => async function* (message, context) {        // around the server's method
  const inner = within(timeLeft(context.headers['grpc-timeout']), context);
  try { yield* method(message, inner); } catch (error) { throw why(error, inner); }
};

if (import.meta.url === `file://${process.argv[1]}`) {
  const mode = process.argv[2] ?? 'good', work = mode === 'slow' ? 400 : 80;
  let start = 0;
  const log = (who, words) => say(who, words, start);
  const told = (who, method) => timed(async function* (message, context) {
    log(who, `gets the form, ${left(context.end)} ms left`);
    try { yield* method(message, context); log(who, 'answers'); }
    catch (error) { log(who, `stops: ${why(error, context).message}`); throw error; }
  });
  const darkroom = await serve({ '/newspaper.v1.Darkroom/MakePrint': told('darkroom', async function* (message, context) {
    await sleep(work, context.signal);
    yield form(text(1, 'The old stadium, 1962'));
  }) });
  const toDarkroom = connect((await tube(() => darkroom.address().port)).port);
  const archive = await serve({ '/newspaper.v1.Archive/GetPhoto': told('archive', async function* (message, context) {
    await sleep(20, context.signal);                                       // finds the negative
    const print = await one(callWithin(toDarkroom, '/newspaper.v1.Darkroom/MakePrint', message, context));
    await sleep(10, context.signal);                                       // writes the caption
    yield print;
  }) });
  const toArchive = connect((await tube(() => archive.address().port)).port);
  await sleep(40);                                                         // both connections stand
  start = now();
  const stop = new AbortController(), context = within(250, { signal: stop.signal });
  if (mode === 'nevermind') setTimeout(() => { log('page', 'never mind'); stop.abort(); }, 80 * SLOW);
  log('page', 'asks for the photo, 250 ms left');
  try {
    const photo = await one(callWithin(toArchive, '/newspaper.v1.Archive/GetPhoto', form(text(1, 'stadium'), number(2, 1962)), context));
    log('page', `prints "${read(photo)[1]}"`);
  } catch (error) { log('page', `goes on without the photo: status ${error.code}, ${error.message}`); }
  await sleep(60);                                                         // the others hear it later
  process.exit();
}
