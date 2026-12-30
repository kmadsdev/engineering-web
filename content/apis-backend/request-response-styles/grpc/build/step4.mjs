// Step 4: many answers, and the last word. Run: python3 run.py step4 | step4 broken
import { form, number, read, text } from './message.mjs';
import { connect, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { now, say, sleep, SLOW, tube } from './clock.mjs';

export const GOALS = [[20, 76, '1:0'], [70, 81, '1:1'], [150, 89, '2:1']];  // when it falls, minute of the match, score
export const sports = () => serve({ '/newspaper.v1.Sports/WatchGoals': timed(async function* (message, context) {
  const start = now();
  for (const [at, minute, score] of GOALS) {
    await sleep(start + at - now(), context.signal);
    yield form(number(1, minute), text(2, score));
  }
  await sleep(start + 170 - now(), context.signal);                        // the final whistle
}) });

if (import.meta.url === `file://${process.argv[1]}`) {
  const server = await sports(), wire = await tube(() => server.address().port), session = connect(wire.port, 'sports.example');
  await sleep(40);
  const start = now(), log = words => say('page', words, start);
  if (process.argv[2] === 'broken') setTimeout(wire.cut, 120 * SLOW);
  let score = '0:0', final = false;
  try {
    for await (const goal of callWithin(session, '/newspaper.v1.Sports/WatchGoals', form(text(1, 'harbor')), within(250))) {
      score = String(read(goal)[2]);
      log(`minute ${read(goal)[1]}, ${score}`);
    }
    final = true;
    log('status 0: that was all');
  } catch (error) { log(`status ${error.code}: ${error.message}`); }
  console.log(final ? `the paper prints: final score ${score}` : `the paper prints: ${score} when we last heard`);
  process.exit();
}
