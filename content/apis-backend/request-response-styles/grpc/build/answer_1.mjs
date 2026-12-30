// Exercise 1: the call for the match "river", by hand and by program. Run: python3 run.py answer_1
import { text } from './message.mjs';
import { frame, Reader } from './step1.mjs';
const byHand = Buffer.from('00 00 00 00 07 0a 05 72 69 76 65 72'.replaceAll(' ', ''), 'hex');
console.log('by program', frame(text(1, 'river')).toString('hex').replace(/../g, '$& '));
console.log('the same:', byHand.equals(frame(text(1, 'river'))), '| an empty message:', frame(Buffer.alloc(0)).toString('hex').replace(/../g, '$& '),
  '| whole messages in it:', new Reader().push(Buffer.alloc(5)).length);
