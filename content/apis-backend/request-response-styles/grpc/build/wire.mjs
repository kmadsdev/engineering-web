// One call on the wire, frame by frame: the goals of step 4. Run: python3 run.py wire
import { form, text } from './message.mjs';
import { connect } from './step2.mjs';
import { callWithin, within } from './step3.mjs';
import { sports } from './step4.mjs';
import { near, now, sleep, tube } from './clock.mjs';

const TYPES = ['DATA', 'HEADERS', '', 'RST_STREAM', 'SETTINGS', '', 'PING', 'GOAWAY', 'WINDOW_UPDATE'];
const rest = { up: Buffer.alloc(0), down: Buffer.alloc(0) }, seen = [], total = { up: 0, down: 0 };
let start = 0, hello = false;
const see = (way, piece) => {
  if (start) total[way] += piece.length;
  let data = Buffer.concat([rest[way], piece]);
  if (way === 'up' && !hello) { console.log('hello, 24 bytes:', JSON.stringify(data.subarray(0, 24).toString())); data = data.subarray(24); hello = true; }
  while (data.length >= 9 && data.length >= 9 + data.readUIntBE(0, 3)) {
    const size = data.readUIntBE(0, 3), type = TYPES[data[3]] ?? data[3], flags = data[4], stream = data.readUInt32BE(5) & 0x7fffffff;
    seen.push({ at: start ? near(now() - start) : null, way, type, flags, stream, body: data.subarray(9, 9 + size), head: data.subarray(0, 9) });
    data = data.subarray(9 + size);
  }
  rest[way] = data;
};
const server = await sports(), wire = await tube(() => server.address().port, { see }), session = connect(wire.port, 'sports.example');
let received; server.on('stream', (stream, headers) => { received = headers; });
await sleep(50);
const before = seen.length;
start = now();
for await (const goal of callWithin(session, '/newspaper.v1.Sports/WatchGoals', form(text(1, 'harbor')), within(250)));
const hex = bytes => bytes.toString('hex').replace(/../g, '$& ').trim();
const flags = f => [f.type === 'DATA' || f.type === 'HEADERS' ? f.flags & 1 && 'END_STREAM' : f.flags & 1 && 'ACK', f.type === 'HEADERS' && f.flags & 4 && 'END_HEADERS'].filter(Boolean).join(' ');
const line = f => `${f.at === null ? '      ' : String(f.at).padStart(3) + ' ms'}  ${f.way === 'up' ? 'page ->' : '<- sports'}`.padEnd(18)
  + `${f.type} ${flags(f)}`.padEnd(31) + `stream ${f.stream}  9 + ${f.body.length}`;
console.log('\nbefore the call'); seen.slice(0, before).forEach(f => console.log(line(f)));
console.log('\nthe call');
for (const f of seen.slice(before)) {
  console.log(line(f));
  if (f.type === 'HEADERS' || f.type === 'DATA') for (let i = 0; i < f.body.length; i += 24) console.log('          ', hex(f.body.subarray(i, i + 24)));
}
console.log('\nheaders that sports got'); for (const [name, value] of Object.entries(received)) console.log(`  ${name}: ${value}`);
console.log(`\nthe call in all: ${total.up} bytes up, ${total.down} down`);
process.exit();
