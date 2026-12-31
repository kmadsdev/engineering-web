// "Quorums" OV-06, SZ-09 and SZ-10: N machines keep one note, a write waits for W of them, a read asks R.
export const NAMES = ['A', 'B', 'C', 'D', 'E', 'F']
/** Every way to choose k of these. */
export function groups<T>(of: readonly T[], k: number): T[][] {
  if (!k) return [[]]
  return of.flatMap((x, i) => groups(of.slice(i + 1), k - 1).map((g) => [x, ...g]))
}
export interface Setting { n: number; w: number; r: number; off: readonly number[] }
export interface Result {
  up: number[]
  /** The machines with the new note: the first W that answer, the worst case for a reader. With fewer than W answers the writer gets an error, but every machine that's on has stored the note (LI-16: the error means "unknown", not "no"). */
  fresh: number[]
  writes: boolean; reads: boolean
  sets: { who: number[]; old: boolean }[]
  misses: number
}
export function ask({ n, w, r, off }: Setting): Result {
  const up = Array.from({ length: n }, (_, i) => i).filter((i) => !off.includes(i))
  const writes = up.length >= w, reads = up.length >= r, fresh = writes ? up.slice(0, w) : up
  const sets = reads ? groups(up, r).map((who) => ({ who, old: !who.some((i) => fresh.includes(i)) })) : []
  return { up, fresh, writes, reads, sets, misses: sets.filter((s) => s.old).length }
}
/** Share of the time in which fewer than k of n machines are up, if each one is down 1 % of the time. */
export function stops(n: number, k: number, down = 0.01) {
  let sum = 0
  for (let up = 0; up < k; up++) sum += groups(Array.from({ length: n }, (_, i) => i), up).length * (1 - down) ** up * down ** (n - up)
  return sum
}
export const MINUTES = 365.25 * 24 * 60
