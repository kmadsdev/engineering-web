// What a stranger can send to the server of steps 2 and 3. The numbers behind each case are typed by hand. Run: python3 run.py strangers
import http2 from 'node:http2';
import { once } from 'node:events';
import { form, number, read, text } from './message.mjs';
import { frame, Status } from './step1.mjs';
import { connect, serve } from './step2.mjs';
import { timed } from './step3.mjs';
import { sleep } from './clock.mjs';

const photos = new Map([['stadium', 'The old stadium, 1962']]), PATH = '/newspaper.v1.Archive/GetPhoto';
const server = await serve({ [PATH]: timed(async function* (message, context) {
  const subject = String(read(message)[1] ?? '');
  await sleep(5, context.signal);
  if (!subject) throw new Status(3, 'line 1, the subject, is empty');
  if (!photos.has(subject)) throw new Status(5, 'no such photo');
  yield form(text(1, photos.get(subject)));
}) });
const good = frame(form(text(1, 'stadium'), number(2, 1962))), huge = Buffer.from('00ffffffff', 'hex');
const CASES = [                                    // name, expected, body, headers that differ
  ['a good call', 'grpc 0', good, {}],
  ['GET in place of POST', 'http 405', '', { ':method': 'GET' }],
  ['JSON', 'http 415', '{"subject":"stadium"}', { 'content-type': 'application/json' }],
  ['a method of nobody', 'grpc 12', good, { ':path': '/constructor' }],
  ['no message', 'grpc 12', '', {}],
  ['two messages', 'grpc 12', Buffer.concat([good, good]), {}],
  ['half a message', 'grpc 13', good.subarray(0, 9), {}],
  ['a length of 4 GB', 'grpc 8', huge, {}],
  ['flag 1, nothing announced', 'grpc 13', Buffer.concat([Buffer.from([1]), good.subarray(1)]), {}],
  ['gzip, announced', 'grpc 12', Buffer.concat([Buffer.from([1]), good.subarray(1)]), { 'grpc-encoding': 'gzip' }],
  ['bytes that are no form', 'grpc 13', frame(Buffer.from('ffffff', 'hex')), {}],
  ['an empty form', 'grpc 3', frame(Buffer.alloc(0)), {}],
  ['subject "constructor"', 'grpc 5', frame(text(1, 'constructor')), {}],
  ['an unknown line 9', 'grpc 0', frame(form(text(1, 'stadium'), number(9, 5))), {}],
  ['grpc-timeout: soon', 'grpc 13', good, { 'grpc-timeout': 'soon' }],
  ['grpc-timeout: -5m', 'grpc 13', good, { 'grpc-timeout': '-5m' }],
  ['grpc-timeout: 0m', 'grpc 4', good, { 'grpc-timeout': '0m' }],
  ['grpc-timeout: 99999999H', 'grpc 0', good, { 'grpc-timeout': '99999999H' }],
];
let wrong = 0;
for (const [name, expected, body, headers] of CASES) {
  const session = connect(server.address().port);
  const stream = session.request({ ':method': 'POST', ':path': PATH, te: 'trailers', 'content-type': 'application/grpc', ...headers }, { endStream: false });
  let first = {}, last;
  stream.on('response', h => first = h).on('trailers', h => last = h).on('error', () => {}).resume();
  stream.end(body);
  await once(stream, 'close');
  const end = last ?? first, got = end['grpc-status'] === undefined ? `http ${first[':status']}` : `grpc ${end['grpc-status']}`;
  if (got !== expected) wrong++;
  console.log(`${name.padEnd(27)}${got.padEnd(10)}${got === expected ? '' : 'EXPECTED ' + expected + ' '}${decodeURIComponent(end['grpc-message'] ?? '')}`);
  session.destroy();
}
console.log(`${CASES.length} cases, ${wrong} surprises`);
process.exit(wrong ? 1 : 0);
