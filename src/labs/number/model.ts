// "DNS Resolution" ID-01, ID-02, CA-11 and WA-14: a night porter with one telephone number in his head and a notebook.
// Times are seconds after 8 p.m.
export const H = 3600
export const clock = (t: number) => { const m = Math.floor(t / 60) + 20 * 60, h = Math.floor(m / 60) % 24; return `${h % 12 || 12}:${String(m % 60).padStart(2, '0')} ${h < 12 ? 'a.m.' : 'p.m.'}` }
export type Office = 'capital' | 'Lipa' | 'Oldtown'
/** How long each office takes, and its number. */
export const OFFICES: Record<Office, { number: string; secs: number }> = { capital: { number: '1', secs: 10 }, Lipa: { number: '2', secs: 30 }, Oldtown: { number: '53', secs: 200 } }
export const GOOD_FOR = 2 * H, DAY = 24 * H, MOVES = 3 * H
export const GUESTS = [
  { who: 'Asta', at: 2 * H - 240 },
  { who: 'Tobiah', at: 2 * H + 600 },
  { who: 'A man with a wet hat', at: 3 * H + 1800 },
  { who: 'A woman with a violin case', at: 4 * H + 600 },
] as const
/** Where Zoran really lives. */
export const truth = (t: number) => (t < MOVES ? 12 : 30)
export interface Note { about: 'Lipa' | 'Oldtown' | 'Zoran'; says: string; until: number }
export interface Served { house: number; calls: number; at: number; book: boolean }
export interface Desk {
  now: number
  notes: Note[]
  /** The last answer on the telephone. `written` says that it's in the notebook. */
  heard?: Note & { from: Office; written: boolean }
  /** An office that he wanted to call and has no number of. */
  lacks?: Office
  calls: number
  served: Served[]
}
export const start = (): Desk => ({ now: GUESTS[0].at, notes: [], calls: 0, served: [] })
export const good = (d: Desk, about: Note['about']) => d.notes.find((n) => n.about === about && n.until > d.now)
/** Does he have the number of this office: by heart, in the notebook, or still in his ear? */
export const knows = (d: Desk, o: Office) => o === 'capital' || !!good(d, o) || d.heard?.about === o
export function call(d: Desk, o: Office): Desk {
  if (!knows(d, o)) return { ...d, lacks: o }
  const now = d.now + OFFICES[o].secs
  const about = o === 'capital' ? 'Lipa' : o === 'Lipa' ? 'Oldtown' : 'Zoran'
  const says = about === 'Zoran' ? String(truth(now)) : OFFICES[about].number
  return { ...d, now, calls: d.calls + 1, lacks: undefined, heard: { from: o, about, says, until: now + (about === 'Zoran' ? GOOD_FOR : DAY), written: false } }
}
export const write = (d: Desk): Desk => {
  if (!d.heard || d.heard.written) return d
  const { about, says, until } = d.heard
  return { ...d, notes: [...d.notes.filter((n) => n.about !== about), { about, says, until }], heard: { ...d.heard, written: true } }
}
/** The address that he'd give now. What he has just heard goes before what he wrote earlier. */
export const address = (d: Desk) => (d.heard?.about === 'Zoran' ? { house: Number(d.heard.says), book: false } : good(d, 'Zoran') ? { house: Number(good(d, 'Zoran')!.says), book: true } : undefined)
export function tell(d: Desk): Desk {
  const a = address(d)
  if (!a || d.served.length === GUESTS.length) return d
  const served = [...d.served, { ...a, calls: d.calls, at: d.now }], next = GUESTS[served.length]
  // The last guest comes ten minutes after the note about Zoran has ended, whenever that is
  const note = d.notes.find((n) => n.about === 'Zoran'), comes = !next ? d.now : served.length === 3 && note ? Math.max(next.at, note.until + 600) : next.at
  return { ...d, now: Math.max(d.now + 2, comes), heard: undefined, lacks: undefined, calls: 0, served }
}
export const wrong = (s: Served) => s.house !== truth(s.at)

/** The register's plan for the move at eleven: from `cut` on, its line about Zoran is good for `short` seconds only. */
export function plan(cut: number, short: number) {
  // The last notes with the long time were written just before `cut`, those with the short time just before the move
  const old = Math.min(cut, MOVES) + GOOD_FOR, late = short < GOOD_FOR && cut < MOVES ? MOVES + short : MOVES + GOOD_FOR
  const until = Math.max(short < GOOD_FOR ? old : late, late)
  return { old, late, until, minutes: Math.max(0, until - MOVES) / 60, calls: short < GOOD_FOR && cut < MOVES ? Math.ceil((MOVES - cut) / short) : 0 }
}
