// "Distributed Locks & Fencing Tokens" LW-12: worker A gets the lock, stands still, and goes on when the lock belongs to B.
// The moments are those of story.py. The reader moves two of them: the end of the lock and the end of the pause.
export const FIRST = { lock: 10, pause: 10, compares: false }
export type Setting = typeof FIRST
export const SLEEPS_AT = 1, ORDER_AT = 5, ORDERS = 118, JOB = 0.5
export type What = 'A gets the lock' | 'A reads' | 'A stands still' | 'order 119' | 'the lock ends' | 'B gets the lock' | 'B reads' | 'B writes' | 'A writes'
export interface Moment { t: number; what: What; file: number; highest: number; refused?: boolean }
export interface Story {
  moments: Moment[]
  /** When A wakes up and writes, and when B gets the lock. */
  wakes: number; b: number
  /** A wrote while the lock wasn't its own any more. */
  late: boolean
  /** Invoices in the file in the end. 119 is right. */
  file: number
  refused: boolean
  /** A's late write came in while B was still working, and B wrote over it. */
  lucky: boolean
}
export function play({ lock, pause, compares }: Setting): Story {
  const wakes = SLEEPS_AT + pause, late = wakes >= lock
  // B wants the lock from the moment when order 119 is there. It gets it when A gives it back, or when it runs out
  const b = Math.max(ORDER_AT, late ? lock : wakes)
  const plan: [number, What][] = [[0, 'A gets the lock'], [0.5, 'A reads'], [SLEEPS_AT, 'A stands still'], [ORDER_AT, 'order 119'], [wakes, 'A writes'], ...(late ? [[lock, 'the lock ends'] as [number, What]] : []), [b, 'B gets the lock'], [b + 0.2, 'B reads'], [b + JOB, 'B writes']]
  const rank = (w: What) => ['order 119', 'the lock ends', 'A writes', 'B gets the lock', 'B reads', 'B writes'].indexOf(w)
  plan.sort((x, y) => x[0] - y[0] || rank(x[1]) - rank(y[1]))
  let file = ORDERS, highest = 33, refused = false
  const moments = plan.map(([t, what]): Moment => {
    let no = false
    if (what === 'B reads') highest = 34 // B shows its number before it reads
    if (what === 'B writes') file = ORDERS + 1
    if (what === 'A writes') { if (compares && highest > 33) no = refused = true; else file = ORDERS }
    return { t, what, file, highest, ...(no ? { refused: true } : {}) }
  })
  return { moments, wakes, b, late, file, refused, lucky: late && !refused && file === ORDERS + 1 }
}
