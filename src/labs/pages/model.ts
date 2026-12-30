// "Pagination" ID-01 to ID-03 and SM-13: Ida copies a wall of cards in pictures of ten, while Bruno pins cards up and takes cards down.
export type Rule = 'skip' | 'note'
export interface Walk { rule: Rule; wall: number[]; pictures: number[][]; pinned: number[]; taken: number[] }
export const TEN = 10
export const PICTURES = 4
const NEWEST = 4730
export const start = (rule: Rule): Walk => ({ rule, wall: Array.from({ length: 80 }, (_, i) => NEWEST - i), pictures: [], pinned: [], taken: [] })

/** The ten cards that the next picture shows. */
export function nextTen(w: Walk): number[] {
  if (w.rule === 'skip') return w.wall.slice(w.pictures.length * TEN, (w.pictures.length + 1) * TEN)
  const last = w.pictures.at(-1)?.at(-1) ?? Infinity
  return w.wall.filter((c) => c < last).slice(0, TEN)
}
export const picture = (w: Walk): Walk => (w.pictures.length < PICTURES ? { ...w, pictures: [...w.pictures, nextTen(w)] } : w)
export const pin = (w: Walk): Walk => { const c = NEWEST + w.pinned.length + 1; return { ...w, wall: [c, ...w.wall], pinned: [...w.pinned, c] } }
export const take = (w: Walk, card: number): Walk => ({ ...w, wall: w.wall.filter((c) => c !== card), taken: [...w.taken, card] })

export const twice = (w: Walk) => { const all = w.pictures.flat(); return [...new Set(all.filter((c, i) => all.indexOf(c) !== i))] }
/** Cards that hung there from the first picture on, still hang there, and that no picture will show any more. */
export function missed(w: Walk): number[] {
  if (!w.pictures.length) return []
  const seen = new Set(w.pictures.flat()), next = nextTen(w)[0] ?? 0
  return w.wall.filter((c) => c > next && !seen.has(c) && !w.pinned.includes(c))
}
