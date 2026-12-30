// Step 5: a client that shares its calls among several servers. Run: python3 run.py step5
import { form, read, text } from './message.mjs';
import { Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { tube } from './clock.mjs';

export class Channel {                             // one name, several connections behind it
  lines = new Map(); turn = 0;
  constructor(find, share = true) { this.find = find; this.share = share; this.look(); }
  look() {                                         // ask for the addresses, connect to the new ones
    const ports = this.find();
    for (const port of this.share ? ports : ports.slice(0, 1)) {
      if (this.lines.has(port)) continue;
      const session = connect(port), drop = () => { if (this.lines.get(port) === session) { this.lines.delete(port); if (!this.shut) this.look(); } };
      session.on('goaway', drop).on('close', drop);                // the server says goodbye, or the line is dead
      this.lines.set(port, session);
    }
  }
  call(path, message, options) {                   // the next line for every single call
    const lines = [...this.lines.values()];
    if (!lines.length) throw new Status(14, 'no server');
    return call(lines[this.turn++ % lines.length], path, message, options);
  }
  close() { this.shut = true; for (const session of this.lines.values()) session.close(); }
}

export const PHOTO = '/newspaper.v1.Archive/GetPhoto';
export const archive = async name => {             // a server that counts its calls
  const server = await serve({ [PHOTO]: async function* () { server.calls++; yield form(text(1, name)); } });
  server.calls = 0;
  return server;
};

if (import.meta.url === `file://${process.argv[1]}`) {
  for (const mode of ['one line through a balancer', 'the client shares its calls']) {
    const rooms = await Promise.all(['A', 'B', 'C'].map(archive)), ports = () => rooms.map(room => room.address().port);
    let next = 0;
    const balancer = await tube(() => ports()[next++ % rooms.length], { delay: 0 });      // deals out connections
    const channel = mode.startsWith('one') ? new Channel(() => [balancer.port], false) : new Channel(ports);
    const run = async calls => {
      rooms.forEach(room => room.calls = 0);
      for (let i = 0; i < calls; i++) await one(channel.call(PHOTO, form(text(1, 'stadium'))));
      return rooms.map((room, i) => `${'ABCD'[i]} ${room.calls}`).join(', ');
    };
    console.log(mode);
    console.log('  three rooms:                ', await run(120));
    rooms.push(await archive('D'));
    console.log('  a fourth opens:             ', await run(120));
    channel.look();
    console.log('  the client asks who is there:', await run(120));
    channel.close();
  }
  process.exit();
}
