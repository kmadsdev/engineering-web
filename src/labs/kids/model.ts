// Mr. Vandermeer's rule from the page Quicksort & Quickselect, with the eight children of its drawing (build/step1.py).
export const FRIDAY: readonly number[] = [146, 143, 148, 141, 149, 142, 147, 144]
export const NAMES: Record<number, string> = { 141: 'Pia', 142: 'Theo', 146: 'Milos' }

export interface Group { kids: readonly number[]; state: 'open' | 'placed' | 'home' }
export const start = (row: readonly number[]): Group[] => [{ kids: row, state: 'open' }]
/** The others of the group each get one look. Everybody keeps the order in which they stood. A side with one child is finished. */
export function split(kids: readonly number[], measure: number) {
  return { shorter: kids.filter((k) => k < measure), taller: kids.filter((k) => k > measure), looks: kids.length - 1 }
}
export function pick(groups: readonly Group[], measure: number) {
  const i = groups.findIndex((g) => g.state === 'open' && g.kids.includes(measure)), { shorter, taller, looks } = split(groups[i].kids, measure)
  const side = (kids: number[]): Group[] => (kids.length ? [{ kids, state: kids.length === 1 ? 'placed' : 'open' }] : [])
  return { shorter, taller, looks, groups: [...groups.slice(0, i), ...side(shorter), { kids: [measure], state: 'placed' } as Group, ...side(taller), ...groups.slice(i + 1)] }
}

/** Each of the two rows is the worst one for one of the two fixed habits: Friday's for the middle, Monday's for the first. */
export const ROWS = { friday: FRIDAY, monday: [...FRIDAY].sort((a, b) => a - b) } as const
export type RowId = keyof typeof ROWS
export type Habit = 'first' | 'middle' | 'hat'
/** A small random generator, so that the same draw always gives the same result. */
export function dice(seed: number) { let s = seed * 2654435761 >>> 0; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 2 ** 32 } }
export interface Step { kids: readonly number[]; measure: number; looks: number }
export function run(row: readonly number[], habit: Habit, seed = 1): Step[] {
  const out: Step[] = [], draw = dice(seed)
  const go = (kids: readonly number[]) => {
    if (kids.length < 2) return
    const measure = kids[habit === 'first' ? 0 : habit === 'middle' ? kids.length >> 1 : Math.floor(draw() * kids.length)], s = split(kids, measure)
    out.push({ kids, measure, looks: s.looks })
    go(s.shorter); go(s.taller)
  }
  go(row)
  return out
}
export const looks = (steps: readonly Step[]) => steps.reduce((n, s) => n + s.looks, 0)
/** What the hat needs for n children on average: 2 (n + 1) H(n) - 4 n. */
export const average = (n: number) => { let h = 0; for (let i = 1; i <= n; i++) h += 1 / i; return 2 * (n + 1) * h - 4 * n }
/** Everybody against everybody: the most that any row and habit can need. */
export const most = (n: number) => (n * (n - 1)) / 2
/** The fewest looks that this rule can need for n children. */
export const fewest = (n: number): number => (n < 2 ? 0 : n - 1 + Math.min(...Array.from({ length: n }, (_, i) => fewest(i) + fewest(n - 1 - i))))
