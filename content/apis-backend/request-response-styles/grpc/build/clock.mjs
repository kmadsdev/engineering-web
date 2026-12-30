// The clock of these programs runs 6 times slower than a real one, so that a busy computer doesn't blur the times.
// All numbers are milliseconds of the page: 250 here are 1,500 on your wall. Below it, a wire that takes 10 ms.
import net from 'node:net';
import { once } from 'node:events';
export const SLOW = 6;
const zero = performance.now();
export const now = () => (performance.now() - zero) / SLOW;
export const sleep = (ms, signal) => new Promise((done, stop) => {
  if (signal?.aborted) return stop(signal.reason);
  const timer = setTimeout(done, ms * SLOW);
  signal?.addEventListener('abort', () => { clearTimeout(timer); stop(signal.reason); }, { once: true });
});
export const near = t => Math.floor(t / 10 + 0.15) * 10;      // timers fire late, never early: 153 is printed as 150
export const left = end => -near(now() - end);                // the same for the time that is left
export const say = (who, words, since = 0) => console.log(`${String(near(now() - since)).padStart(4)} ms  ${who.padEnd(9)} ${words}`);

// A tube between two programs. pick() names the port behind it, for each new connection. see() gets every byte that enters.
export async function tube(pick, { delay = 10, see } = {}) {
  const ends = new Set(), later = delay ? what => setTimeout(what, delay * SLOW) : what => what();
  const server = net.createServer(near => {
    const far = net.connect(pick(), '127.0.0.1');
    for (const [from, to, way] of [[near, far, 'up'], [far, near, 'down']]) {
      ends.add(from); from.setNoDelay();
      from.on('data', piece => { see?.(way, piece); later(() => to.write(piece)); });
      from.on('error', () => {}).on('close', () => { ends.delete(from); later(() => to.destroy()); });
    }
  });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  return { port: server.address().port, cut: () => ends.forEach(end => end.destroy()) };
}
