// "Idempotency" CR-23 and CO-05: one order, seven moments at which it can break, and what a second try does.
// The five moments A to E are those of crash_lab.py. The first and the last one are a dead line instead of a dead server.
export type Moment = 'way' | 'A' | 'B' | 'C' | 'D' | 'E' | 'back'
export const MOMENTS: { id: Moment; short: string; says: string }[] = [
  { id: 'way', short: 'The call gets lost', says: 'The line goes dead while Ben is still speaking. The bakery never hears him.' },
  { id: 'A', short: 'Before the book', says: 'The bakery’s computer has the order and dies before it writes a word.' },
  { id: 'B', short: 'Before the bank', says: 'The book says “started”. The computer dies before it asks the bank.' },
  { id: 'C', short: 'While the bank works', says: 'The computer has asked the bank and dies. The bank doesn’t notice, and goes on.' },
  { id: 'D', short: 'The bank has paid', says: 'The bank has moved the money. The computer dies before it can write that down.' },
  { id: 'E', short: 'Before the answer', says: 'The book says “done”. The computer dies before it tells Ben.' },
  { id: 'back', short: 'The answer gets lost', says: 'The bakery says “paid”, and the line goes dead. Ben never hears it.' },
]
export const PRICE = 129.9
/** `word`: Ben says the same word with every call. `bank`: the bank recognizes that word too. */
export interface Rules { word: boolean; bank: boolean }
export type Note = 'nothing' | 'started' | 'done'
export interface Outcome {
  /** The bakery's book after the break. */
  book: Note
  /** Payments at the bank once it has finished what it was asked. */
  paidFirst: number
  /** What Ben hears when he calls at once, and again later. */
  atOnce: 'paid' | 'repeated' | 'call later'
  later: 'paid' | 'repeated'
  /** Payments in the end. */
  paid: number
}
export function outcome(m: Moment, r: Rules): Outcome {
  const at = MOMENTS.findIndex((x) => x.id === m)
  const book: Note = at < 2 ? 'nothing' : at < 5 ? 'started' : 'done'
  const paidFirst = at < 3 ? 0 : 1
  // Without the word, every call is a new order
  if (!r.word) return { book, paidFirst, atOnce: 'paid', later: 'paid', paid: paidFirst + 1 }
  if (book === 'nothing') return { book, paidFirst, atOnce: 'paid', later: 'repeated', paid: 1 }
  if (book === 'done') return { book, paidFirst, atOnce: 'repeated', later: 'repeated', paid: 1 }
  // “started”: somebody may still be working on it. Later the next one takes over and asks the bank again
  return { book, paidFirst, atOnce: 'call later', later: 'paid', paid: r.bank ? 1 : paidFirst + 1 }
}
export const doubles = (r: Rules) => MOMENTS.filter((m) => outcome(m.id, r).paid > 1).length
