// "Latency Numbers": the ladder of NU-06, Lia's feed of NU-07, and the ways to ask of RT-08 and RT-09.
export interface Rung { name: string; ns: number; does: string }
export const LADDER: Rung[] = [
  { name: 'Nearest memory of the processor (L1)', ns: 1.1, does: 'ignore it' },
  { name: 'L3 cache', ns: 13.5, does: 'share data inside one piece of the chip' },
  { name: 'Main memory', ns: 100, does: 'count the misses of a data structure' },
  { name: 'Question to the operating system', ns: 200, does: 'ask for many bytes at once' },
  { name: 'Waking a sleeping thread', ns: 5_000, does: 'each blocking call pays it' },
  { name: 'Read from an SSD in the server', ns: 80_000, does: 'faster than any cache behind a network' },
  { name: 'Call in the same zone', ns: 250_000, does: 'count them, one by one' },
  { name: 'Round trip to the next zone', ns: 600_000, does: 'the price of surviving a building' },
  { name: 'Hard disk', ns: 8_000_000, does: 'only read it in long runs' },
  { name: 'Phone to São Paulo', ns: 23_000_000, does: 'it stays, also with a server nearby' },
  { name: 'Virginia to Frankfurt', ns: 90_000_000, does: 'once per user action, never in a loop' },
  { name: 'Frankfurt to São Paulo', ns: 200_000_000, does: 'copy data ahead of time' },
]
/** One cycle takes 0.27 ns, and a hit in L1 takes 4. If that hit took a second, everything else would take this many. */
export const human = (ns: number) => ns / 0.27 / 4
export const FEELS = 100
export const show = (ns: number) => (ns < 1000 ? `${ns} ns` : ns < 1e5 ? `${ns / 1000} µs` : `${ns / 1e6} ms`)
export function showHuman(s: number): string {
  const units: [number, string][] = [[365 * 86_400, 'years'], [30.4 * 86_400, 'months'], [86_400, 'days'], [3600, 'h'], [60, 'min'], [1, 's']]
  for (const [size, name] of units) if (s >= size * (name === 'months' ? 6 : name === 'days' ? 1.5 : 1)) { const v = s / size; return `${v < 9.95 && name !== 's' ? Math.round(v * 10) / 10 : Math.round(v)} ${name}` }
  return `${Math.round(s)} s`
}

export interface Choice { place: 'virginia' | 'saopaulo'; posts: 'single' | 'batch'; calls: 'none' | 'row' | 'side'; work: 'full' | 'half'; answer: 'plain' | 'packed' }
export const FIRST: Choice = { place: 'virginia', posts: 'batch', calls: 'none', work: 'full', answer: 'plain' }
export const FIVE = [0.6, 0.8, 3.0, 1.6, 0.5]
export interface Part { name: string; ms: number; kind: 'trip' | 'work' | 'queue' | 'transfer' }
export function request(c: Choice): { parts: Part[]; total: number } {
  const w = c.work === 'half' ? 0.5 : 1
  const parts: Part[] = [
    { name: c.place === 'virginia' ? 'Phone to Virginia and back' : 'Phone to São Paulo and back', ms: c.place === 'virginia' ? 138 : 23, kind: 'trip' },
    { name: 'To a server in the next zone', ms: 0.6, kind: 'trip' },
    { name: 'Cache: the list of post numbers', ms: 0.25, kind: 'trip' },
    // One by one means post, author and likes for each of 20 posts: 60 trips instead of one
    c.posts === 'batch' ? { name: 'Cache: 20 posts in one question', ms: 0.25, kind: 'trip' } : { name: 'Cache: 60 questions, one after the other', ms: 60 * 0.25, kind: 'trip' },
    { name: 'Storage server and its SSD, for one post', ms: 0.25 + 0.08, kind: 'trip' },
    { name: 'Call of the ranking service', ms: 0.25, kind: 'trip' },
  ]
  if (c.calls !== 'none') parts.push({ name: c.calls === 'row' ? 'Five more services, one after the other' : 'Five more services at the same time', ms: c.calls === 'row' ? FIVE.reduce((a, b) => a + b, 0) : Math.max(...FIVE), kind: 'trip' })
  parts.push(
    { name: 'Ranking and building the answer', ms: (1.5 + 3.5) * w, kind: 'work' },
    { name: 'Waiting for a free core', ms: 1.92, kind: 'queue' },
    { name: c.answer === 'plain' ? '40 KB to the phone' : '10 KB to the phone', ms: c.answer === 'plain' ? 6.4 : 1.6, kind: 'transfer' },
  )
  return { parts, total: Math.round(parts.reduce((n, p) => n + p.ms, 0) * 1000) / 1000 }
}
