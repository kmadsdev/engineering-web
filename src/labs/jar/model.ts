// "Token Bucket": the jar of ID-01 and ID-02, the limit of AL-05 and SM-16, the two windows of ID-03 and RA-17. Time is in seconds.
export interface Rules { size: number; perToken: number }
export interface Jar { t: number; left: number; log: Row[] }
export interface Row { t: number; asked: number; passed: number; left: number; retry: number }
export const full = (r: Rules, t = 0): Jar => ({ t, left: r.size, log: [] })
/** Rounded to a millionth, so that 0.1 + 0.2 tokens are 0.3. */
const tidy = (x: number) => Math.round(x * 1e6) / 1e6

export const wait = (j: Jar, r: Rules, seconds: number): Jar => ({ ...j, t: tidy(j.t + seconds), left: Math.min(r.size, tidy(j.left + seconds / r.perToken)) })
/** Seconds until there's a whole token. */
export const nextIn = (j: Jar, r: Rules) => tidy(j.left >= 1 ? 0 : (1 - j.left) * r.perToken)
export function ask(j: Jar, r: Rules, asked: number): Jar {
  const passed = Math.min(asked, Math.floor(j.left)), now = { ...j, left: tidy(j.left - passed) }
  return { ...now, log: [...j.log, { t: j.t, asked, passed, left: now.left, retry: passed < asked ? Math.max(1, Math.ceil(nextIn(now, r))) : 0 }] }
}
/** The promise of every token bucket: size + rate × T. */
export const most = (r: Rules, seconds: number) => Math.floor(r.size + seconds / r.perToken)

// Two windows, one lid. Each window reads the lid, then writes the new number and lets the friend ride.
export type Window = 'pia' | 'oskar'
export interface Race { lid: number; read: Record<Window, number | null>; done: Record<Window, 'ride' | 'no' | null>; log: string[] }
export const LID: Race = { lid: 1, read: { pia: null, oskar: null }, done: { pia: null, oskar: null }, log: [] }
const NAME = { pia: 'Pia', oskar: 'Oskar' }
export const other = (w: Window): Window => (w === 'pia' ? 'oskar' : 'pia')
/** With the rule, whoever reads the lid takes it off the shelf until the new number is written. */
export const waits = (x: Race, w: Window, takes: boolean) => takes && x.read[other(w)] !== null && !x.done[other(w)]
export function move(x: Race, w: Window, takes: boolean): Race {
  if (x.done[w] || waits(x, w, takes)) return x
  const seen = x.read[w]
  if (seen === null) return { ...x, read: { ...x.read, [w]: x.lid }, log: [...x.log, `${NAME[w]} ${takes ? 'takes the lid and reads' : 'reads the lid'}: ${x.lid} left.`] }
  return seen < 1 ? { ...x, done: { ...x.done, [w]: 'no' }, log: [...x.log, `${NAME[w]} says: “Empty, come back later.”`] }
    : { ...x, lid: seen - 1, done: { ...x.done, [w]: 'ride' }, log: [...x.log, `${NAME[w]} writes “${seen - 1} left” and lets the friend ride.`] }
}
export const rides = (x: Race) => Object.values(x.done).filter((d) => d === 'ride').length
export const over = (x: Race) => !!x.done.pia && !!x.done.oskar
