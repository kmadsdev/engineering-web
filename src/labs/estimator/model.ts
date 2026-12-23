// Praça from "Back-of-the-Envelope Math": the same calculation as estimate.py of that page.
export interface Inputs { users: number; opens: number; peak: number; cpu: number; kb: number; kbIn: number }
export const PRACA: Inputs = { users: 50e6, opens: 10, peak: 17_000 / ((50e6 * 10) / 86_400), cpu: 5, kb: 40, kbIn: 2 }
export const FIXED = { posts: 10e6, index: 1.4, copies: 3, fill: 0.7, hours: 730, zones: 3, target: 0.6, perMachine: 4, machineHour: 0.192, diskGb: 0.08 }
export const RANGE: Record<keyof Inputs, number> = { users: 1.2, opens: 2, peak: 1.5, cpu: 2, kb: 2, kbIn: 2 }
export const TIERS: [number, number][] = [[10_240, 0.09], [51_200, 0.085], [153_600, 0.07], [Infinity, 0.05]]

export function transfer(gb: number): number {
  let cost = 0, low = 0
  for (const [top, price] of TIERS) { cost += Math.max(0, Math.min(gb, top) - low) * price; low = top }
  return cost
}
export function estimate(i: Inputs) {
  const f = FIXED
  const aDay = i.users * i.opens
  const avg = aDay / 86_400
  const peak = avg * i.peak
  const busy = (peak * i.cpu) / 1000
  const machines = f.zones * Math.ceil(busy / f.target / (f.zones - 1) / f.perMachine - 1e-9)
  const gbit = (peak * i.kb * 8) / 1e6
  const outGb = (avg * i.kb * 3600 * f.hours) / 1e6
  const postsGb = (f.posts * i.kbIn * 365) / 1e6
  const diskGb = (postsGb * f.index * f.copies) / f.fill
  const compute = machines * f.machineHour * f.hours, disks = diskGb * f.diskGb, out = transfer(outGb)
  return { aDay, avg, peak, busy, machines, gbit, outGb, postsGb, diskGb, compute, disks, out, total: compute + disks + out }
}
export const NAMES: Record<keyof Inputs, string> = { users: 'Users a day', opens: 'Opens per user', peak: 'Peak factor', cpu: 'CPU per open', kb: 'Size of the answer', kbIn: 'Size of a post' }
/** Change one input to both ends of its range and see what the bill does. Longest first. */
export const tornado = (i: Inputs) => (Object.keys(RANGE) as (keyof Inputs)[])
  .map((k) => ({ key: k, low: estimate({ ...i, [k]: i[k] / RANGE[k] }).total, high: estimate({ ...i, [k]: i[k] * RANGE[k] }).total }))
  .sort((a, b) => b.high - b.low - (a.high - a.low))
