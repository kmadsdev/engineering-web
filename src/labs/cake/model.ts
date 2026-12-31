// The strip of the page Binary Search: 480 pictures, one a minute, 22:01 to 6:00. Night 1 is ID-01 and ID-02, night 2 is ID-03.
export const PICTURES = 480
export type Night = 1 | 2
/** Is the window empty on picture p? */
export const gone = (night: Night, p: number) => (night === 1 ? p >= 287 : (p >= 230 && p < 250) || p >= 380)
export const time = (p: number) => { const m = 22 * 60 + p; return `${Math.floor(m / 60) % 24}:${String(m % 60).padStart(2, '0')}` }

/** What is sure: the last picture with the cake, and the first one without it. Before the first look that's 22:00 and 6:00. */
export interface Known { there: number; gone: number }
export const START: Known = { there: 0, gone: PICTURES }
export const look = (k: Known, p: number): Known => (gone(1, p) ? { ...k, gone: p } : { ...k, there: p })
/** How many pictures can still be the first one without the cake. */
export const left = (k: Known) => k.gone - k.there

export interface Rule {
  /** Where the right finger goes when the cake is gone: on that picture, or on the one before. */
  move: 'before' | 'on'
  /** When the search ends: both fingers on one picture, or nothing between them. */
  stop: 'same' | 'touch'
}
export interface Look { p: number; gone: boolean; left: number; right: number }
/** Runs a rule from a left finger to the end of the strip. `ends` is false if a look changes nothing: then it goes on forever. */
export function search(rule: Rule, night: Night = 1, from = 0) {
  const looks: Look[] = []
  let l = from, r = PICTURES
  while (rule.stop === 'same' ? l < r : r - l > 1) {
    const p = Math.floor((l + r) / 2), before = [l, r].join()
    if (gone(night, p)) r = rule.move === 'on' ? p : p - 1
    else l = p
    looks.push({ p, gone: gone(night, p), left: l, right: r })
    if ([l, r].join() === before) return { looks, left: l, right: r, ends: false }
  }
  return { looks, left: l, right: r, ends: true }
}
