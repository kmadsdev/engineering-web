// The schedule of "Cache-Aside" RR-10 and RR-11: Ana looks the red shoe up, Clara changes its price from 59 to 49.
export type Step = 'look' | 'read' | 'store' | 'commit' | 'delete'
export type Who = 'ana' | 'clara'
export interface Rules { token: boolean; early: boolean }
export interface World { cache: number | null; database: number; ana: number | null; slip: 'none' | 'out' | 'gone'; refused: boolean; log: { who: Who; step: Step; text: string }[] }

export const ANA: Step[] = ['look', 'read', 'store']
export const clara = (r: Rules): Step[] => (r.early ? ['delete', 'commit'] : ['commit', 'delete'])
export const START: World = { cache: null, database: 59, ana: null, slip: 'none', refused: false, log: [] }

export function next(w: World, who: Who, r: Rules): Step | undefined {
  const done = w.log.filter((l) => l.who === who).length
  return (who === 'ana' ? ANA : clara(r))[done]
}
export function play(w: World, who: Who, r: Rules): World {
  const step = next(w, who, r)
  if (!step) return w
  const n = { ...w }
  let text = ''
  if (step === 'look') {
    if (r.token) n.slip = 'out'
    text = r.token ? 'Ana’s request looks into the cache. Nothing there. It gets token 7001.' : 'Ana’s request looks into the cache. Nothing there.'
  }
  if (step === 'read') { n.ana = w.database; text = `The database gives Ana’s request ${w.database}. It carries the number back.` }
  if (step === 'store') {
    if (r.token && w.slip !== 'out') { n.refused = true; text = `Ana’s request wants to store ${w.ana}. Its token is gone, so the cache refuses.` }
    else { n.cache = w.ana; n.slip = 'none'; text = `Ana’s request stores ${w.ana} in the cache.` }
  }
  if (step === 'commit') { n.database = 49; text = 'Clara commits 49. From now on that’s the price.' }
  if (step === 'delete') {
    text = w.cache === null ? 'Clara deletes the copy. There is none, so nothing changes.' : `Clara deletes the copy. ${w.cache} is gone.`
    if (w.slip === 'out') { n.slip = 'gone'; text = 'Clara deletes the copy. There is none, but the token goes too.' }
    n.cache = null
  }
  n.log = [...w.log, { who, step, text }]
  return n
}
export const over = (w: World) => w.log.length === 5
export const wrong = (w: World) => w.cache !== null && w.cache !== w.database

/** Every order in which three steps of Ana and two of Clara can follow each other: 5 over 2 = 10. */
export function allOrders(r: Rules): { order: Who[]; wrong: boolean }[] {
  const out: { order: Who[]; wrong: boolean }[] = []
  const go = (w: World, order: Who[]) => {
    if (over(w)) { out.push({ order, wrong: wrong(w) }); return }
    for (const who of ['ana', 'clara'] as const) if (next(w, who, r)) go(play(w, who, r), [...order, who])
  }
  go(START, [])
  return out
}
