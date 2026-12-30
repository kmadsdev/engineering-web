// Two payloads of Level 3: a typed error in the trailers, and an answer for a browser. Run: python3 run.py payloads
import { bytes, form, number, read, text } from './message.mjs';
import { frame } from './step1.mjs';

const hex = (name, data) => { for (let i = 0; i < data.length; i += 24) console.log(name.padEnd(9) + data.subarray(i, i + 24).toString('hex').replace(/../g, '$& ')); };
const violation = form(text(1, 'year'), text(2, 'The archive begins in 1921'));                 // google.rpc.BadRequest.FieldViolation
const any = form(text(1, 'type.googleapis.com/google.rpc.BadRequest'), bytes(2, bytes(1, violation)));   // google.protobuf.Any
const status = form(number(1, 3), text(2, 'bad year'), bytes(3, any));                                   // google.rpc.Status
const value = status.toString('base64').replace(/=+$/, '');
console.log(`grpc-status: 3\ngrpc-message: bad year\ngrpc-status-details-bin: ${value}`);
console.log(`${status.length} bytes of message, ${value.length} characters in the header`);
const back = read(Buffer.from(value, 'base64')), inner = read(read(read(back[3])[2])[1]);
console.log(`read back: ${read(back[3])[1]}, field "${inner[1]}": ${inner[2]}`);

const answer = frame(form(text(1, 'The old stadium, 1962'))), last = Buffer.from('grpc-status:0\r\n');
const trailers = Buffer.concat([Buffer.from([0x80, 0, 0, 0, last.length]), last]);
console.log('\nthe same answer for a browser, all of it in the body');
hex('message', answer); hex('trailers', trailers);
console.log(`as text (grpc-web-text): ${Buffer.concat([answer, trailers]).toString('base64')}`);
