// JSON-RPC over the pipe of a child process: ids, a log line on stdout, a large id, a call that nobody answers.
// Run: node pipe_lab.mjs
import { spawn } from 'node:child_process'; import { createInterface } from 'node:readline';
const send = (out, m) => out.write(JSON.stringify(m) + '\n');
if (process.argv[2] === 'server') {
  if (process.argv[3] === 'noisy') console.log('order service ready');           // the classic mistake
  createInterface(process.stdin).on('line', async line => {
    const { id, method, params } = JSON.parse(line);
    if (method === 'order.hang') return;                                         // a bug: no answer
    if (method === 'order.get') await new Promise(k => setTimeout(k, params.id === 'ord_7Q2M9KX4' ? 60 : 5));
    if (id === undefined) return;                                                // notification: never answer
    send(process.stdout, method === 'order.get' ? { jsonrpc: '2.0', id, result: { id: params.id, status: 'paid' } }
      : { jsonrpc: '2.0', id, error: { code: -32601, message: 'Method not found' } });
  }).on('close', () => process.exit());
} else {
  const connect = noisy => {
    const child = spawn(process.execPath, [process.argv[1], 'server', noisy]), waiting = new Map();
    createInterface(child.stdout).on('line', line => {
      let m; try { m = JSON.parse(line); } catch (e) { return console.log('  not a message:', e.message); }
      const done = waiting.get(m.id);
      console.log(`  <- ${line.slice(0, 92)}${done ? '' : '   NOBODY WAITS FOR ' + m.id}`);
      waiting.delete(m.id); done?.();
    });
    const call = (id, method, params, raw) => new Promise(k => { waiting.set(id, k);
      const line = JSON.stringify({ jsonrpc: '2.0', id, method, params }).replace(`"id":"${raw}"`, `"id":${raw}`);
      console.log('  -> ' + line); child.stdin.write(line + '\n'); });
    return { child, waiting, call };
  };
  const { child, waiting, call } = connect('quiet'), pause = ms => new Promise(k => setTimeout(k, ms));
  console.log('1. the slow question first');
  await Promise.all([call(7, 'order.get', { id: 'ord_7Q2M9KX4' }), call(8, 'order.get', { id: 'ord_2B8N5RZ1' })]);
  console.log('2. a misspelled method, as a call and as a notification');
  await call(9, 'order.gett', {}); send(child.stdin, { jsonrpc: '2.0', method: 'order.gett' }); await pause(50);
  console.log('3. an id of 2^53 + 1, written by a client with 64-bit integers');
  call('9007199254740993', 'order.get', { id: 'ord_2B8N5RZ1' }, '9007199254740993'); await pause(80);
  for (let i = 10; i < 13; i++) call(i, 'order.hang', {});
  await pause(50); console.log('4. still waiting:', [...waiting.keys()].join(', ')); child.stdin.end();
  console.log('5. a server that logs to stdout'); const n = connect('noisy');
  await n.call(1, 'order.get', { id: 'ord_2B8N5RZ1' }); n.child.stdin.end();
}
