// "CAP Theorem" ID-01, ID-02 and CU-13: two offices sell the seats of one ferry, and the line between them breaks.
export type Side = 'harbor' | 'island'
export const SEATS = 40, BEFORE = 37
/** The five people of the page in their order. The line breaks on Thursday at noon. */
export const PEOPLE: { who: string; side: Side; hour: number; when: string }[] = [
  { who: 'the fisherman', side: 'harbor', hour: 2, when: 'Thursday, 2 p.m.' },
  { who: 'Mrs. Olufsen', side: 'island', hour: 5, when: 'Thursday, 5 p.m.' },
  { who: 'the teacher', side: 'harbor', hour: 22, when: 'Friday, 10 a.m.' },
  { who: 'the cyclist', side: 'island', hour: 23, when: 'Friday, 11 a.m.' },
  { who: 'the nurse', side: 'harbor', hour: 27, when: 'Friday, 3 p.m.' },
]
export interface Ticket { who: number; seat: number }
export type Came = { cut: boolean; seat: number } | { cut: boolean; no: 'refused' | 'full' }
export interface Ferry {
  cut: boolean
  /** Does this side go on selling while it can't hear the other one? */
  sells: Record<Side, boolean>
  /** What each list says beyond the 37 seats that both know. */
  lists: Record<Side, Ticket[]>
  came: Came[]
}
export const start = (sells: Ferry['sells'] = { harbor: true, island: true }): Ferry => ({ cut: false, sells, lists: { harbor: [], island: [] }, came: [] })
const other = (s: Side): Side => (s === 'harbor' ? 'island' : 'harbor')
/** Every ticket that somebody holds, whichever list it's on. */
export const tickets = (f: Ferry) => [...f.lists.harbor, ...f.lists.island.filter((t) => !f.lists.harbor.some((h) => h.who === t.who))].sort((a, b) => a.who - b.who)
export const total = (f: Ferry) => BEFORE + tickets(f).length
/** Seats that two people hold. */
export const twice = (f: Ferry) => { const all = tickets(f).map((t) => t.seat); return [...new Set(all.filter((s, i) => all.indexOf(s) !== i))] }

export function next(f: Ferry): Ferry {
  const who = f.came.length, { side } = PEOPLE[who], own = f.lists[side]
  const says = (c: Came): Ferry => ({ ...f, came: [...f.came, c] })
  if (f.cut && !f.sells[side]) return says({ cut: true, no: 'refused' })
  if (BEFORE + own.length >= SEATS) return says({ cut: f.cut, no: 'full' })
  let seat = BEFORE + 1
  while (own.some((t) => t.seat === seat)) seat++
  const list = [...own, { who, seat }]
  return { ...says({ cut: f.cut, seat }), lists: f.cut ? { ...f.lists, [side]: list } : { [side]: list, [other(side)]: list } as Ferry['lists'] }
}
/** Mending the line puts the two lists together. */
export const flip = (f: Ferry): Ferry => { if (!f.cut) return { ...f, cut: true }; const all = tickets(f); return { ...f, cut: false, lists: { harbor: all, island: all } } }
/** All five have come, both sides had a customer during the cut, somebody was refused, and no seat is promised twice. */
export const prevented = (f: Ferry) => f.came.length === PEOPLE.length && !twice(f).length && (['harbor', 'island'] as const).every((s) => f.came.some((c, i) => c.cut && PEOPLE[i].side === s)) && f.came.some((c) => 'no' in c && c.no === 'refused')
