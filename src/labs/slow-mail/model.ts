// Maré's checkout from "Synchronous vs Asynchronous Communication": Reference checkout, SM-13 and FB-15. The same steps as pool.py.
export const CHECKOUT = { orders: 46, slots: 2560, ordinary: 285, lines: 20, seconds: 600, workers: 160 }
export interface Setting {
  mailMs: number; lines: number; handover: boolean
  /** Lines of room in the order book. Chosen for this lab: the page has a table without a limit. */
  room: number
  /** What happens to an order when the order book is full. */
  whenFull: 'wait' | 'refuse'
}
export interface Second { t: number; held: number; book: number; refused: number }

/** Orders come evenly and take the next free line. When have the waiting ones used up all free slots? */
export function run(s: Setting): { seconds: Second[]; fullAt: number | null; bookFullAt: number | null; sends: number; pile: number; refusedShare: number } {
  const c = CHECKOUT, d = s.mailMs / 1000, sends = s.lines / d, pile = Math.max(0, c.orders - sends)
  const free = c.slots - c.ordinary
  const seconds: Second[] = []
  let fullAt: number | null = null, bookFullAt: number | null = null
  if (!s.handover) {
    const freeAt = Array<number>(s.lines).fill(0), leaving: number[] = []
    let head = 0, n = 0
    for (let t = 0; t <= c.seconds; t++) {
      while (fullAt === null && n / c.orders <= t) {
        const now = n / c.orders
        while (head < leaving.length && leaving[head] <= now) head++
        let k = 0
        for (let i = 1; i < freeAt.length; i++) if (freeAt[i] < freeAt[k]) k = i
        freeAt[k] = Math.max(now, freeAt[k]) + d
        leaving.push(freeAt[k])
        n++
        if (leaving.length - head >= free) fullAt = now
      }
      const full = fullAt !== null && t >= fullAt
      seconds.push({ t, held: full ? free : leaving.length - head, book: 0, refused: full ? 1 - sends / c.orders : 0 })
    }
  } else {
    // Nobody in the shop waits for the mail server. The pile grows in the order book instead.
    if (pile > 0 && s.room / pile <= c.seconds) bookFullAt = s.room / pile
    for (let t = 0; t <= c.seconds; t++) {
      const book = Math.min(s.room, pile * t)
      const late = bookFullAt === null ? 0 : Math.max(0, t - bookFullAt)
      const held = s.whenFull === 'wait' ? Math.min(free, late * pile) : 0
      if (held >= free && fullAt === null) fullAt = t
      seconds.push({ t, held, book, refused: held >= free ? 1 - sends / c.orders : 0 })
    }
  }
  return { seconds, fullAt, bookFullAt, sends, pile, refusedShare: 1 - Math.min(1, sends / c.orders) }
}
/** From which time per mail the lines are too few. */
export const border = (lines: number) => (lines / CHECKOUT.orders) * 1000
/** Seconds until the order book is empty again, once the mail server is fast. */
export const catchUp = (pile: number) => pile / (CHECKOUT.workers - CHECKOUT.orders)
