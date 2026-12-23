// Maré from "Cache-Aside": Reference shop, RW-04 and DL-08.
export const SHOP = {
  reads: 100_000, hit: 0.99, cores: 24, loadMs: 2,
  cacheTrip: 0.25, databaseTrip: 1.5, limit: 12_000,
  /** Not from the page: how many questions one copy of the program answers. Chosen for this lab. */
  perProgram: 5_000,
}
export interface Setting { reads: number; hit: number; programs: number; cache: boolean }

/** Chance that a request finds all `c` cores busy, if `a` of them are busy on average (Erlang C). */
export function queueChance(c: number, a: number): number {
  if (a >= c) return 1
  let b = 1
  for (let k = 1; k <= c; k++) b = (a * b) / (k + a * b)
  return b / (1 - (a / c) * (1 - b))
}

export function run(s: Setting) {
  const programLimit = s.programs * SHOP.perProgram
  const inside = Math.min(s.reads, programLimit)
  const hit = s.cache ? s.hit : 0
  const misses = Math.round(inside * (1 - hit) * 1e6) / 1e6
  const loads = Math.min(misses, SHOP.limit)
  const cores = (misses * SHOP.loadMs) / 1000
  const refused = s.reads - inside + (misses - loads)
  const full = misses > SHOP.limit
  // Waiting for a free core, on average. Without balance the line has no end, so there is no number.
  const wait = full || misses === SHOP.limit ? null : (queueChance(SHOP.cores, cores) * SHOP.loadMs) / (SHOP.cores - cores)
  const hitTime = SHOP.cacheTrip
  const missTime = s.cache ? SHOP.cacheTrip * 2 + SHOP.databaseTrip : SHOP.databaseTrip
  return {
    inside, programLimit, programBusy: s.reads / programLimit, hits: inside - misses, misses, loads, cores, busy: cores / SHOP.cores,
    refused, refusedShare: refused / s.reads, full, wait, hitTime, missTime, mean: wait === null ? null : hit * hitTime + (1 - hit) * (missTime + wait),
  }
}
/** The lowest hit ratio, in whole points, at which nobody is refused. */
export const lowestHit = (reads: number) => Math.max(0, Math.ceil((1 - SHOP.limit / reads) * 100 - 1e-9))

export interface Hop { from: string; to: string; label: string; back: string; ms: number; carries: string; why: string }
export const TRIPS: Record<'hit' | 'miss' | 'off', Hop[]> = {
  hit: [{ from: 'program', to: 'cache', label: 'look', back: '59', ms: 0.25, carries: 'GET price:88121\n-> 59', why: 'The copy is there. The database never hears of this shopper.' }],
  miss: [
    { from: 'program', to: 'cache', label: 'look', back: 'nothing', ms: 0.25, carries: 'GET price:88121\n-> nothing (miss)', why: 'No copy. The cache doesn’t know that a database exists, so the program has to walk on.' },
    { from: 'program', to: 'database', label: 'ask', back: '59', ms: 1.5, carries: 'SELECT price FROM product\nWHERE id = 88121\n-> 59', why: 'The truth is here. This trip takes six times as long as the look into the cache.' },
    { from: 'program', to: 'cache', label: 'store', back: 'OK', ms: 0.25, carries: 'SET price:88121 59 EX 60\n-> OK', why: 'The next shopper gets the answer after one trip. After 60 s the copy is gone.' },
  ],
  off: [{ from: 'program', to: 'database', label: 'ask', back: '59', ms: 1.5, carries: 'SELECT price FROM product\nWHERE id = 88121\n-> 59', why: 'Without a cache every shopper goes to the database. One alone is even faster than a miss: 1.5 ms instead of 2.0.' }],
}
