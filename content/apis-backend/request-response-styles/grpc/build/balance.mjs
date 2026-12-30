// Ten page servers, three archive servers, and a fourth one after 10 minutes. Real calls over real connections, only the minutes are counted
// in rounds: one round is 30 s, and every page server makes 12 calls in it. Run: python3 run.py balance
import { form, text } from './message.mjs';
import { one } from './step2.mjs';
import { archive, Channel, PHOTO } from './step5.mjs';
import { tube } from './clock.mjs';

const ROUNDS = 60, NEW_AT = 20, AGE = 10, ask = form(text(1, 'stadium'));
async function run(name, share, aged) {
  const rooms = [], born = new Map(); let round = 0, turn = 0, count = 0;
  const open = async () => {
    const room = await archive('photo');
    room.on('session', session => {                // its life: 10 rounds, plus or minus 10 % (gRPC adds that itself)
      born.set(session, round + AGE * (0.9 + 0.2 * ((count++ * 0.618) % 1)));
      session.on('close', () => born.delete(session));
    });
    rooms.push(room);
  };
  for (let i = 0; i < 3; i++) await open();
  const balancer = await tube(() => rooms[turn++ % rooms.length].address().port, { delay: 0 });
  const find = share ? () => rooms.map(room => room.address().port) : () => [balancer.port];
  const pages = [], newest = [];
  for (; round < ROUNDS; round++) {
    if (pages.length < 10) pages.push(new Channel(find, share));       // the page servers start one after the other
    if (round === NEW_AT) await open();
    if (aged) for (const [session, end] of born) if (round >= end) { born.delete(session); session.close(); }   // GOAWAY: finish, then come again
    await new Promise(done => setTimeout(done, 5));
    rooms.forEach(room => room.calls = 0);
    for (const page of pages) for (let i = 0; i < 12; i++) await one(page.call(PHOTO, ask));
    if (round >= NEW_AT) newest.push(rooms[3].calls);
    if (round === ROUNDS - 1) var last = rooms.map(room => room.calls);
  }
  const all = last.reduce((a, b) => a + b);
  console.log(name);
  console.log('  calls of the fourth server per round:', newest.join(' '));
  console.log(`  last round: ${last.join(', ')} of ${all}`);
  for (const page of pages) page.close();
}
await run('balancer for connections', false, false);
await run('balancer for connections, and connections end after 5 minutes', false, true);
await run('client shares its calls', true, false);
await run('client shares its calls, and connections end after 5 minutes', true, true);
process.exit();
