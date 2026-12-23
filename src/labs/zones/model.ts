// Marola from "Regions & Availability Zones": Reference region, CP-07, MZ-08, ZF-14 and ZF-17.
export const REGION = { peak: 20_000, part: 20_000 / 6, vcpuMonth: 35.04, failover: 3, ordersAtPeak: 31.7 }
export const NAMES = ['A', 'B', 'C'] as const
export interface Plan { parts: [number, number, number]; copies: [number, number, number] }
export interface Result {
  vcpu: number; load: number; enough: boolean
  orders: 'go' | 'pause' | 'stop'; copiesLeft: number; copiesAll: number
  /** Every confirmed order is in more than half of the copies. Is one of those sure to be left? */
  safe: boolean
  works: boolean
}
const sum = (x: number[]) => x.reduce((a, b) => a + b, 0)
/** The leader lives in the first zone that has a copy. */
export const leader = (p: Plan) => p.copies.findIndex((c) => c > 0)

export function evaluate(p: Plan, down: boolean[]): Result {
  const vcpu = sum(p.parts.filter((_, i) => !down[i])) * REGION.part
  const copiesAll = sum(p.copies), copiesLeft = sum(p.copies.filter((_, i) => !down[i]))
  const majority = copiesLeft * 2 > copiesAll
  const load = vcpu ? REGION.peak / vcpu : Infinity
  const enough = load <= 1 + 1e-9
  const orders = !majority ? 'stop' : down[leader(p)] ? 'pause' : 'go'
  return { vcpu, load, enough, orders, copiesLeft, copiesAll, safe: copiesLeft > copiesAll - (Math.floor(copiesAll / 2) + 1), works: enough && orders !== 'stop' }
}
/** Does the shop go on, whichever single zone is lost? */
export const survivesAny = (p: Plan) => [0, 1, 2].every((i) => evaluate(p, [0, 1, 2].map((k) => k === i)).works)
export const spareCost = (p: Plan) => Math.max(0, sum(p.parts) * REGION.part - REGION.peak) * REGION.vcpuMonth
export const totalVcpu = (p: Plan) => sum(p.parts) * REGION.part
export const refusedInFailover = Math.round(REGION.failover * REGION.ordersAtPeak)
export const PRESETS: { name: string; plan: Plan }[] = [
  { name: 'Everything in A', plan: { parts: [6, 0, 0], copies: [1, 0, 0] } },
  { name: 'Three zones, no spare', plan: { parts: [2, 2, 2], copies: [1, 1, 1] } },
  { name: 'Three copies, two zones', plan: { parts: [6, 6, 0], copies: [2, 1, 0] } },
]
