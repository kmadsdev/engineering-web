// A reader who stops reading: how much the server can send, and what that does to other calls. Run: python3 run.py flow
import { bytes, form, text } from './message.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { sleep, tube } from './clock.mjs';

const PIECE = bytes(2, Buffer.alloc(9_994)), ALBUM = '/newspaper.v1.Archive/GetAlbum', PHOTO = '/newspaper.v1.Archive/GetPhoto';
let given = 0, sent = 0;                           // pieces that the handler gave away, bytes on the line
const server = await serve({
  [ALBUM]: async function* () { for (let i = 0; i < 40; i++) { given++; yield PIECE; } },
  [PHOTO]: timed(async function* () { yield form(text(1, 'The old stadium, 1962')); }),
});
const wire = await tube(() => server.address().port, { see: (way, piece) => { if (way === 'down') sent += piece.length; } });
const line = connect(wire.port), other = connect(wire.port), photo = form(text(1, 'stadium'));
await sleep(50); sent = 0;
const ask = async session => {
  try { await one(callWithin(session, PHOTO, photo, within(100))); return 'status 0'; } catch (error) { return `status ${error.code}`; }
};
console.log(`an album of 40 pieces, ${PIECE.length + 5} bytes each with its prefix`);
const album = call(line, ALBUM, photo);
await album.next(); await sleep(150);              // reads one piece, and then looks out of the window
console.log(`the reader stops after piece 1: ${Math.floor(sent / 1000)} KB came down the line, the handler waits with piece ${given} in its hand`);
console.log('a small photo on the same line:', await ask(line));
console.log('a small photo on another line: ', await ask(other));
const more = [];
while (more.length < 15) { const next = call(line, ALBUM, photo); await next.next(); more.push(next); }
await sleep(150);
console.log('the same line with 16 stopped albums:', await ask(line));
for (const next of more) await next.return();      // never mind
let read = 1; for await (const piece of album) read++;
console.log(`the reader goes on: ${read} pieces read`);
process.exit();
