// "Head-of-Line Blocking" SM-08, step1.py and step2.py: six pictures in 420 packets, a loss, and three ways to form lines.
export const TOTAL = 420, PICTURES = 6, PACE = 0.5, ONE_WAY = 100, RTT = 2 * ONE_WAY
export const PACKETS = Array.from({ length: TOTAL }, (_, i) => i + 1)
/** Packets 1 2 3 4 5 6 7 hold pictures 1 2 3 4 5 6 1. */
export const picture = (n: number) => ((n - 1) % PICTURES) + 1
export type Design = 'one' | 'six' | 'streams'
export const DESIGNS: readonly Design[] = ['one', 'six', 'streams']
/** Which connection carries packet n, and in which line it waits. */
const connection = (d: Design, n: number) => (d === 'six' ? picture(n) : 0)
const line = (d: Design, n: number) => (d === 'one' ? 0 : picture(n))
export const first = (n: number) => n * PACE + ONE_WAY
export interface Run {
  /** By packet number: when it reaches the phone, and when the browser gets it. Place 0 is empty. */
  arrived: number[]; handed: number[]
  /** When each picture is complete. */
  done: number[]
  /** Packets that were in the phone and had to wait for another one. */
  waited: number
  /** Pictures that are complete later than without a loss. */
  late: number[]
}
export function run(d: Design, lost: ReadonlySet<number>): Run {
  const arrived = [0, ...PACKETS.map(first)]
  for (const n of lost) {
    const same = (m: number) => connection(d, m) === connection(d, n) && !lost.has(m)
    const later = PACKETS.slice(n, Math.min(TOTAL, n + 200)).filter(same).slice(0, 3)
    // Three later ones have overtaken it. With fewer: a quarter of a round trip of patience. With none: silence, and a probe after two round trips
    const noticed = later.length === 3 ? first(later[2]) + ONE_WAY : later.length ? first(later[0]) + ONE_WAY + RTT / 4 : (PACKETS.slice(0, n - 1).filter(same).map(first).at(-1) ?? ONE_WAY) + ONE_WAY + 2 * RTT
    arrived[n] = noticed + ONE_WAY
  }
  const handed = [0], latest: Record<number, number> = {}, done = Array<number>(PICTURES).fill(0)
  for (const n of PACKETS) {
    const l = line(d, n), p = picture(n) - 1
    handed[n] = latest[l] = Math.max(latest[l] ?? 0, arrived[n])
    done[p] = Math.max(done[p], handed[n])
  }
  return { arrived, handed, done, waited: PACKETS.filter((n) => handed[n] > arrived[n]).length, late: done.flatMap((t, i) => (t > first(TOTAL - PICTURES + i + 1) ? [i + 1] : [])) }
}
/** `many` packets in a row, from `from` on. 0 is no loss at all. */
export const losses = (from: number, many: number): ReadonlySet<number> => new Set(from ? PACKETS.slice(from - 1, from - 1 + many) : [])
/** What the browser has at a moment. */
export const at = (r: Run, t: number) => {
  const given = PACKETS.filter((n) => r.handed[n] <= t).length, here = PACKETS.filter((n) => r.arrived[n] <= t).length
  return { given, held: here - given, pictures: r.done.filter((x) => x <= t).length }
}
