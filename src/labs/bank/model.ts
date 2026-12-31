// Two tellers and one card, from the page Race Conditions & Critical Sections: the steps of build/step3.py, step4.py and break.py.
export type Who = 0 | 1
/** How a teller works. `old`: ask, then report. `again`: ask twice. `sentence`: look and write in one call. `line`: ask and report without hanging up. */
export type Way = 'old' | 'again' | 'sentence' | 'line'
export type Ways = readonly [Way, Way]
/** What happened in one call. `busy` changes nothing. */
export type Call = { who: Who; say: 'ask' | 'more' | 'now' | 'take' | 'busy'; hears: number; yes: boolean }
export interface Bank { card: number; paid: readonly [number, number]; slip: readonly (number | null)[]; step: readonly [number, number]; done: readonly boolean[]; line: Who | null; calls: readonly Call[] }

export const ACCOUNT = 100, WISH = 80
export const START: Bank = { card: ACCOUNT, paid: [0, 0], slip: [null, null], step: [0, 0], done: [false, false], line: null, calls: [] }
const LOOKS: Record<Way, number> = { old: 1, again: 2, sentence: 0, line: 1 }
const put = <T,>(list: readonly T[], who: Who, x: T) => list.map((y, i) => (i === who ? x : y))

/** What this teller says in the next call. */
export const says = (b: Bank, who: Who, ways: Ways): Call['say'] | null =>
  b.done[who] ? null : ways[who] === 'sentence' ? 'take' : b.step[who] < LOOKS[ways[who]] ? (b.step[who] ? 'more' : 'ask') : 'now'

/** One telephone call. */
export function call(b: Bank, who: Who, ways: Ways): Bank {
  const say = says(b, who, ways)
  if (!say) return b
  const log = (say: Call['say'], hears: number, yes: boolean) => [...b.calls, { who, say, hears, yes }]
  if (b.line !== null && b.line !== who) return { ...b, calls: log('busy', 0, false) }
  const enough = b.card >= WISH, step = put(b.step, who, b.step[who] + 1) as [number, number]
  const pay = (card: number, yes = true): Bank => ({ ...b, card, step, line: null, done: put(b.done, who, true), paid: yes ? (put(b.paid, who, WISH) as [number, number]) : b.paid, calls: log(say, card, yes) })
  if (say === 'take') return pay(enough ? b.card - WISH : b.card, enough)
  if (say === 'now') return pay(b.slip[who]! - WISH)
  return { ...b, step, slip: put(b.slip, who, b.card), done: put(b.done, who, !enough), line: enough && ways[who] === 'line' ? who : null, calls: log(say, b.card, enough) }
}
export const over = (b: Bank) => b.done.every(Boolean)
export const out = (b: Bank) => b.paid[0] + b.paid[1]
export const broken = (b: Bank) => out(b) > ACCOUNT
/** The order of the calls that got through: 0110 means Yannis, Aylin, Aylin, Yannis. */
export const order = (b: Bank) => b.calls.filter((c) => c.say !== 'busy').map((c) => c.who).join('')

/** Every order in which the calls can come, each played to its end. */
export function orders(ways: Ways): Bank[] {
  const go = (b: Bank): Bank[] => over(b) ? [b] : ([0, 1] as const).flatMap((who) => (b.done[who] || (b.line !== null && b.line !== who) ? [] : go(call(b, who, ways))))
  return go(START)
}
