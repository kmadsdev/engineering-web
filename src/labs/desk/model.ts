// Goran's desk from the page State Machine Diagrams: five circles, five buttons, and what each button does to the real train.
export const CIRCLES = ['boarding', 'bars locked', 'on the track', 'back', 'leaving'] as const
export type Circle = (typeof CIRCLES)[number]
export const BUTTONS = ['lock', 'start', 'brake', 'open', 'next'] as const
export type Button = (typeof BUTTONS)[number]
export type Case = `${Circle}: ${Button}`
/** The six arrows of the card. */
export const CARD: Partial<Record<Case, Circle>> = {
  'boarding: lock': 'bars locked', 'bars locked: open': 'boarding', 'bars locked: start': 'on the track', 'on the track: brake': 'back', 'back: open': 'leaving', 'leaving: next': 'boarding',
}
export const CASES = CIRCLES.flatMap((c) => BUTTONS.map((b): Case => `${c}: ${b}`))

/** The train itself: are the bars locked, does it move, and have these guests had their ride? */
export interface Train { locked: boolean; moving: boolean; ridden: boolean }
export const TRAIN: Record<Circle, Train> = {
  boarding: { locked: false, moving: false, ridden: false }, 'bars locked': { locked: true, moving: false, ridden: false }, 'on the track': { locked: true, moving: true, ridden: false },
  back: { locked: true, moving: false, ridden: true }, leaving: { locked: false, moving: false, ridden: true },
}
/** What a working button does. New guests can only get in if the bars are open and the train stands. */
export function press(t: Train, b: Button): Train {
  if (b === 'lock') return { ...t, locked: true }
  if (b === 'open') return { ...t, locked: false }
  if (b === 'start') return { ...t, moving: true }
  if (b === 'brake') return t.moving ? { ...t, moving: false, ridden: true } : t
  return t.locked || t.moving ? t : { ...t, ridden: false }
}
export const circleOf = (t: Train) => CIRCLES.find((c) => (['locked', 'moving', 'ridden'] as const).every((k) => TRAIN[c][k] === t[k]))
export type Trouble = 'loose' | 'twice'
const trouble = (t: Train): Trouble => (t.locked ? 'twice' : 'loose')

export interface Found { circles: Circle[]; bad: { way: Button[]; what: Trouble } | null; stuck: Circle | null; noWayOut: boolean; idle: Case[] }
/** Presses every working button in every circle that can be reached, and notes the shortest way into trouble. */
export function search(works: ReadonlySet<Case>): Found {
  const ways = new Map<Circle, Button[]>([['boarding', []]]), to = new Map<Circle, Circle[]>()
  let bad: Found['bad'] = null
  for (const c of ways.keys()) {
    for (const b of BUTTONS) if (works.has(`${c}: ${b}`)) {
      const t = press(TRAIN[c], b), next = circleOf(t), way = [...ways.get(c)!, b]
      if (!next) { if (!bad || way.length < bad.way.length) bad = { way, what: trouble(t) }; continue }
      to.set(c, [...(to.get(c) ?? []), next])
      if (!ways.has(next)) ways.set(next, way)
    }
  }
  const circles = [...ways.keys()]
  // The train is stuck if no way leads back to the track. The last such circle is where the next button is missing
  const rides = (c: Circle, seen: Circle[] = []): boolean => (to.get(c) ?? []).some((n) => n === 'on the track' || (!seen.includes(n) && rides(n, [...seen, n])))
  return { circles, bad, stuck: circles.findLast((c) => !rides(c)) ?? null, noWayOut: !works.has('bars locked: open'), idle: CASES.filter((c) => works.has(c) && !CARD[c]) }
}

/** Nilo's four lamps, in this order: bars locked, moving, ride over, gate open. */
export const LAMPS = ['Bars locked', 'Train moving', 'Ride over', 'Gate open'] as const
export type Picture = readonly boolean[]
export const PICTURES: Record<Circle, Picture> = { boarding: [false, false, false, true], 'bars locked': [true, false, false, false], 'on the track': [true, true, false, false], back: [true, false, true, false], leaving: [false, false, true, false] }
export const ALL_PICTURES: Picture[] = Array.from({ length: 16 }, (_, i) => LAMPS.map((_, k) => Boolean((i >> k) & 1)))
export type Ask = 'on' | 'off' | null
export const allows = (rule: readonly Ask[], p: Picture) => rule.every((r, i) => r === null || (r === 'on') === p[i])
export const circleShown = (p: Picture) => CIRCLES.find((c) => PICTURES[c].join() === p.join())
