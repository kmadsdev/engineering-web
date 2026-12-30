// Exercise 4: 250 calls at once over a connection that allows 100. Run: python3 run.py answer_4
import { form, text } from './message.mjs';
import { connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { near, now, sleep } from './clock.mjs';

let inside = 0, most = 0;
const server = await serve({ '/a/Slow': timed(async function* (message, context) {
  most = Math.max(most, ++inside);
  try { await sleep(60, context.signal); yield message; } finally { inside--; }
}) }, { settings: { maxConcurrentStreams: 100 } });
for (const [name, end, connections] of [['one connection, no end', Infinity, 1], ['one connection, 100 ms', 100, 1], ['three connections, 100 ms', 100, 3]]) {
  const lines = Array.from({ length: connections }, () => connect(server.address().port));
  await sleep(30); most = 0;
  const start = now(), context = within(end), result = {};
  await Promise.all(Array.from({ length: 250 }, async (_, i) => {
    let key;
    try { await one(callWithin(lines[i % connections], '/a/Slow', form(text(1, 'stadium')), context)); key = `answered after about ${Math.round((now() - start) / 60) * 60} ms`; }
    catch (error) { key = `status ${error.code}`; }
    result[key] = (result[key] ?? 0) + 1;
  }));
  console.log(`${name.padEnd(26)} at most ${most} inside the server`);
  for (const [key, n] of Object.entries(result)) console.log(`  ${String(n).padStart(3)} calls: ${key}`);
}
process.exit();
