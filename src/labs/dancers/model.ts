// Cyprian's line from the page Design an LRU Cache: the twelve calls of an evening, and the six hands of build/step2.py and orders.py.
/** Front to end, as in the scene. */
export const START = [5, 7, 3, 1] as const
/** The first two calls are those of the page. The rest is made up: three favorites, and two guests who are called once. */
export const CALLS = [3, 8, 5, 8, 4, 10, 5, 3, 8, 5, 8, 3] as const
export const SHOW = 5, FETCH = 60

export interface Evening { line: readonly number[]; at: number; fetched: readonly number[]; sent: readonly number[] }
/** Plays on until somebody has to go. The one who was fetched stands in front, and the line has five. */
export function on(e: Evening): Evening {
  let { line, at, fetched } = e
  while (at < CALLS.length && line.length <= START.length) {
    const c = CALLS[at]
    if (!line.includes(c)) fetched = [...fetched, at]
    line = [c, ...line.filter((x) => x !== c)]
    at++
  }
  return { ...e, line, at, fetched }
}
export const BEGIN = on({ line: START, at: 0, fetched: [], sent: [] })
export const mustGo = (e: Evening) => e.line.length > START.length
export const send = (e: Evening, who: number): Evening => (mustGo(e) && who !== e.line[0] && e.line.includes(who) ? on({ ...e, line: e.line.filter((x) => x !== who), sent: [...e.sent, who] }) : e)
export const seconds = (e: Evening) => e.at * SHOW + e.fetched.length * FETCH
/** Winifred: whoever stands at the end. */
export function winifred(): Evening { let e = BEGIN; while (mustGo(e)) e = send(e, e.line.at(-1)!); return e }
/** When this number is called next, counted in calls. Infinity: never again. */
export const nextCall = (e: Evening, who: number) => { const i = CALLS.findIndex((c, k) => k >= e.at && c === who); return i < 0 ? Infinity : i - e.at + 1 }
/** Somebody who knows all calls: whoever is needed last. */
export function knows(): Evening { let e = BEGIN; while (mustGo(e)) e = send(e, e.line.slice(1).reduce((a, b) => (nextCall(e, b) > nextCall(e, a) ? b : a))); return e }

/** Everybody holds one neighbor in front and one behind. H is Cyprian, T is Winifred. */
export type Node = 'H' | 'T' | number
export interface Hands { front: ReadonlyMap<Node, Node>; behind: ReadonlyMap<Node, Node>; done: readonly number[]; last: readonly ['front' | 'behind', Node, Node] | null }
const ROW: Node[] = ['H', ...START, 'T']
export const HANDS: Hands = { behind: new Map(ROW.slice(0, -1).map((a, i) => [a, ROW[i + 1]])), front: new Map(ROW.slice(1).map((a, i) => [a, ROW[i]])), done: [], last: null }
/** One of the six lines of the program that moves `me` to the front. */
export function hand(h: Hands, line: number, me: Node = 3): Hands {
  const f = h.front, b = h.behind
  const [side, whose, holds] = ([
    ['behind', f.get(me)!, b.get(me)!], ['front', b.get(me)!, f.get(me)!], ['front', me, 'H'], ['behind', me, b.get('H')!], ['front', b.get('H')!, me], ['behind', 'H', me],
  ] as const)[line - 1]
  return { ...h, [side]: new Map(h[side]).set(whose, holds), done: [...h.done, line], last: [side, whose, holds] }
}
/** Who somebody meets who walks from hand to hand, and whether the walk arrives. */
export function walk(h: Hands, side: 'behind' | 'front'): { met: Node[]; arrives: boolean } {
  const end: Node = side === 'behind' ? 'T' : 'H', met: Node[] = []
  let at = h[side].get(side === 'behind' ? 'H' : 'T')
  while (at !== undefined && at !== end && met.length < 9) { met.push(at); at = h[side].get(at) }
  return { met, arrives: at === end }
}
export function whole(h: Hands, me: Node = 3): boolean {
  const there = walk(h, 'behind'), back = walk(h, 'front')
  return there.arrives && back.arrives && there.met.join() === [me, ...START.filter((x) => x !== me)].join() && back.met.join() === [...there.met].reverse().join()
}
