// Step 1: five bytes in front of a message, and a reader that finds the ends again. Run: python3 run.py step1
import { form, number, text } from './message.mjs';

export class Status extends Error {
  constructor(code, message = '') { super(message); this.code = code; }
}

export function frame(message) {
  const five = Buffer.alloc(5);                    // byte 0: compressed or not
  five.writeUInt32BE(message.length, 1);           // bytes 1 to 4: the length, big end first
  return Buffer.concat([five, message]);
}

export class Reader {                              // takes pieces of any size, gives back whole messages
  parts = []; have = 0; length = null;
  constructor(limit = 4 * 1024 * 1024) { this.limit = limit; }
  take(n) {
    if (this.parts.length > 1) this.parts = [Buffer.concat(this.parts)];
    const all = this.parts[0] ?? Buffer.alloc(0);
    this.parts = [all.subarray(n)]; this.have -= n;
    return all.subarray(0, n);
  }
  push(piece) {
    const messages = [];
    this.parts.push(piece); this.have += piece.length;
    for (;;) {
      if (this.length === null) {
        if (this.have < 5) return messages;        // not even the five bytes are here
        const five = this.take(5);
        if (five[0] !== 0) throw new Status(13, `flag ${five[0]}, but no compression was announced`);
        this.length = five.readUInt32BE(1);
        if (this.length > this.limit) throw new Status(8, `message of ${this.length} bytes, limit ${this.limit}`);
      }
      if (this.have < this.length) return messages;
      messages.push(this.take(this.length)); this.length = null;
    }
  }
  get inside() { return this.have > 0 || this.length !== null; }   // true: a message has begun and isn't complete
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const photo = form(text(1, 'stadium'), number(2, 1962)), goal = form(number(1, 76), text(2, '1:0'));
  console.log('form   ', photo.toString('hex', 0).replace(/../g, '$& '));
  console.log('framed ', frame(photo).toString('hex').replace(/../g, '$& '));
  const stream = Buffer.concat([frame(photo), frame(goal)]), reader = new Reader();
  for (let at = 0; at < stream.length; at += 9) {
    const got = reader.push(stream.subarray(at, at + 9));
    console.log(`piece of ${Math.min(9, stream.length - at)} bytes: ${got.length} whole message(s)`, got.map(m => m.length + ' bytes').join(', '));
  }
}
