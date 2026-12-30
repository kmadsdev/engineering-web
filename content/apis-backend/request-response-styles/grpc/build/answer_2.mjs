// Exercise 2: after a broken line, go on where the last goal was. Run: python3 run.py answer_2
import { form, number, read, text } from './message.mjs';
import { connect, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { GOALS } from './step4.mjs';
import { now, say, sleep, SLOW, tube } from './clock.mjs';

const zero = now() + 40;                                                  // 0 ms: one clock for the match and for all calls
const server = await serve({ '/newspaper.v1.Sports/WatchGoals': timed(async function* (message, context) {
  const after = read(message)[2] ?? 0;                                    // new line 2 of the form: goals after this minute
  for (const [at, minute, score] of GOALS) {
    if (minute <= after) continue;
    await sleep(Math.max(0, zero + at - now()), context.signal);
    yield form(number(1, minute), text(2, score));
  }
  await sleep(Math.max(0, zero + 170 - now()), context.signal);
}) });
const wire = await tube(() => server.address().port), evening = within(290);   // one end for all attempts together
await sleep(zero - now()); setTimeout(wire.cut, 120 * SLOW);
let after = 0, score = '0:0', attempt = 0;
for (let done = false; !done;) {
  const session = connect(wire.port); attempt++;
  try {
    for await (const goal of callWithin(session, '/newspaper.v1.Sports/WatchGoals', form(text(1, 'harbor'), number(2, after)), evening)) {
      const lines = read(goal); after = lines[1]; score = String(lines[2]);
      say('page', `attempt ${attempt}: minute ${after}, ${score}`, zero);
    }
    done = true;
  } catch (error) {
    say('page', `attempt ${attempt}: status ${error.code}, ${error.message}`, zero);
    if (error.code !== 14 || attempt === 4) { console.log(`the paper prints: ${score} when we last heard`); process.exit(); }
    await sleep(10 * (0.5 + Math.random() / 2));                         // not all pages at the same moment
  }
}
console.log(`the paper prints: final score ${score}`);
process.exit();
