// The bytes inside a message: lines with numbers, as on the page Field Numbers & the Wire Format.
const varint = n => n < 128 ? [n] : [n % 128 + 128, ...varint(Math.floor(n / 128))];
export const number = (line, n) => Buffer.from([line * 8, ...varint(n)]);
export const bytes = (line, b) => Buffer.concat([Buffer.from([line * 8 + 2, ...varint(b.length)]), b]);
export const text = (line, s) => bytes(line, Buffer.from(s));
export class Malformed extends Error {}
export const form = (...lines) => Buffer.concat(lines);

export function read(message) {                    // {1: ..., 2: ...}: numbers as numbers, the rest as bytes
  const lines = {}; let at = 0;
  const int = () => {
    let n = 0, step = 1, byte;
    do {
      if (at >= message.length) throw new Malformed('the message ends inside a number');
      byte = message[at++]; n += (byte & 127) * step; step *= 128;
    } while (byte > 127);
    return n;
  };
  while (at < message.length) {
    const tag = int(), line = Math.floor(tag / 8), kind = tag % 8;
    if (line === 0) throw new Malformed('no form has a line 0');
    if (kind === 0) lines[line] = int();
    else if (kind === 2) { const n = int(); lines[line] = message.subarray(at, at += n); }
    else throw new Malformed(`this small reader doesn't know kind ${kind}`);
    if (at > message.length) throw new Malformed('the message ends inside a line');
  }
  return lines;
}
