// "Choose a leader" plays thousands of random runs. The promises of the page have to hold in each one.
import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import { ask, BASE, call, deliver, drop, end, leaders, move, order, power, restless, solved, start, termAt, type Group } from '../src/labs/leader/model'

const text = readFileSync('content/distributed-systems/consensus/raft/README.md', 'utf8')
const run = (g: Group) => { for (let k = 0; k < 400 && (g.way.length || restless(g)); k++) g = g.way.length ? deliver(g) : call(g); return g }

/** A small generator with a seed, so that a failed run can be played again. */
const dice = (seed: number) => () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 2 ** 32 }
function play(seed: number, check: boolean, steps = 160) {
  const r = dice(seed), any = (n: number) => Math.floor(r() * n)
  let g = start(check)
  const lead = new Map<number, number>([[7, 0]]), promised = new Map<number, string>()
  const bad = { twoLeaders: false, changed: false, lacks: false, logs: false }
  const entry = (s: Group['servers'][0], index: number) => { const e = s.log[index - BASE - 1]; return e ? `${e.term} ${e.what}` : 'none' }
  for (let k = 0; k < steps; k++) {
    const x = r()
    // Any message may come next, and some never arrive
    if (x < 0.7 && g.way.length) g = deliver(g, any(g.way.length))
    else if (x < 0.72 && g.way.length) g = drop(g, any(g.way.length))
    else if (x < 0.76) g = ask(g, any(5))
    else if (x < 0.84) { const l = leaders(g); if (l.length) g = order(g, l[any(l.length)]) }
    else if (x < 0.95) g = call(g)
    else if (x < 0.98) g = move(g, any(5))
    else g = power(g, any(5))
    for (const i of leaders(g)) {
      const { term } = g.servers[i], before = lead.get(term)
      if (before === undefined) { lead.set(term, i); for (const [index, e] of promised) if (entry(g.servers[i], index) !== e) bad.lacks = true }
      else if (before !== i) bad.twoLeaders = true
    }
    for (const s of g.servers) for (let index = BASE + 1; index <= s.commit; index++) {
      const e = entry(s, index)
      if ((promised.get(index) ?? e) !== e) bad.changed = true
      if (!promised.has(index)) promised.set(index, e)
    }
    // Equal terms at one line mean equal logs up to there
    for (const a of g.servers) for (const b of g.servers) for (let at = Math.min(end(a), end(b)), same = false; at > BASE; at--) {
      if (termAt(a, at) === termAt(b, at)) { same = true; if (entry(a, at) !== entry(b, at)) bad.logs = true } else if (same) bad.logs = true
    }
  }
  return { ...bad, broken: g.seen.broken, promised: promised.size, leaders: lead.size }
}

describe('choose a leader', () => {
  it('keeps every promise in 3,000 random runs', () => {
    let entries = 0, changes = 0
    for (let seed = 0; seed < 3000; seed++) {
      const r = play(seed, true)
      expect({ seed, two: r.twoLeaders, changed: r.changed, lacks: r.lacks, logs: r.logs, broken: r.broken }).toEqual({ seed, two: false, changed: false, lacks: false, logs: false, broken: false })
      entries += r.promised; changes += r.leaders
    }
    // The runs must contain something to break
    expect(entries).toBeGreaterThan(3000)
    expect(changes).toBeGreaterThan(6000)
  }, 60_000)
  it('loses confirmed entries as soon as anybody gets a vote, and never has two leaders in one term', () => {
    const runs = Array.from({ length: 600 }, (_, seed) => play(seed, false))
    expect(runs.filter((r) => r.changed).length).toBeGreaterThan(50)
    expect(runs.filter((r) => r.twoLeaders).length).toBe(0)
    expect(text).toContain('**Two leaders in one term never appear**, also without the rule')
  })
  it('plays Vera’s afternoon of the page', () => {
    let g = order(start(), 0)
    g = deliver(deliver(g)) // S2 and S3 have line 81
    g = move(g, 0) // S1 is cut off, and the answers are lost
    g = order(g, 0) // Paul's line 82, alone
    g = ask(g, 3)
    while (g.way.length) g = deliver(g)
    expect(g.servers[3]).toMatchObject({ role: 'candidate', term: 8, votes: [3, 4] })
    g = ask(g, 2)
    expect(g.servers[2].term).toBe(9)
    g = run(g)
    expect(leaders(g)).toEqual([0, 2])
    expect(g.orders.map((o) => o.confirmed)).toEqual([true, false])
    g = run(move(g, 0))
    expect(g.servers.map((s) => s.log.map((e) => `${e.term} ${e.what}`))).toEqual(Array(5).fill(['7 Ana', '9 ']))
    expect(g.orders[1]).toMatchObject({ what: 'Paul', gone: true, confirmed: false })
    expect(g.servers.every((s) => s.commit === 82)).toBe(true)
    expect(text).toContain('| 9, 82 | 9, 82 | 9, 82 | 9, 82 | 9, 82 |')
  })
  it('says what a late vote is: not a no', () => {
    let g = ask(move(start(), 0), 2)
    for (let k = 0; k < 20 && leaders(g).length < 2; k++) g = deliver(g)
    // S5's yes is still on its way, and S3 leads already
    const late = g.way.findIndex((m) => m.kind === 'vote' && m.yes)
    expect(late).toBeGreaterThanOrEqual(0)
    g = deliver(g, late)
    expect(g.says[0]).toBe('S3 leads already and doesn’t need S5’s vote.')
    expect(run(g).says.some((t) => /gets a no/.test(t))).toBe(false)
  })
  it('replaces an old line that lies on three machines, because no leader of a later term counted it', () => {
    // Only what the lab's buttons can do: the next message, cut off, switch off, ask, call
    const all = (g: Group) => { for (let k = 0; k < 200 && g.way.length; k++) g = deliver(g); return g }
    let g = deliver(order(start(), 0)) // Ana's line 81 of term 7 is on S1 and S2
    g = move(g, 0) // S1 is cut off before it hears an answer
    g = ask(g, 4) // S5 wins term 8 with S3 and S4. S2 refuses, its log is newer
    for (let k = 0; k < 20 && leaders(g).length < 2; k++) g = deliver(g)
    expect(leaders(g)).toEqual([0, 4])
    g = power(g, 4) // S5 goes off with its own line 81, which nobody else has
    expect(g.servers[4].log.map((e) => `${e.term} ${e.what}`)).toEqual(['8 '])
    g = all(call(move(g, 0))) // S1 is back, calls, and hears that its term is over
    expect(leaders(g)).toEqual([])
    g = ask(g, 0)
    const term = g.servers[0].term
    for (let k = 0; k < 20 && !leaders(g).length; k++) g = deliver(g)
    expect(leaders(g)).toEqual([0])
    g = move(g, 1) // S2 is cut off and keeps its line 81
    for (let k = 0; k < 40 && g.servers[2].log.length < 2; k++) g = deliver(g) // S3 writes line 81 and the new leader's empty line
    g = power(g, 0) // S1 is off before it hears of it, so it never counted anything
    const have81 = g.servers.filter((s) => s.log[0]?.what === 'Ana').length
    expect([have81, g.orders[0].confirmed, g.servers.map((s) => s.commit)]).toEqual([3, false, [80, 80, 80, 80, 80]])
    g = move(power(g, 4), 1) // S5 is on again, and S2 is back
    g = all(ask(g, 4))
    if (!leaders(g).length) g = all(ask(g, 4))
    expect(leaders(g)).toEqual([4])
    expect(g.servers[4].term).toBeGreaterThan(term)
    g = run(power(run(g), 0))
    expect(g.orders[0]).toMatchObject({ what: 'Ana', confirmed: false, gone: true })
    expect([g.seen.lost, g.seen.broken]).toEqual([true, false])
    expect(new Set(g.servers.map((s) => s.log.map((e) => `${e.term} ${e.what}`).join())).size).toBe(1)
    expect(text).toContain('Commit Rule for Older Terms (Figure 8)')
  })
  it('can be solved', () => {
    let g = run(ask(move(start(), 0), 2))
    expect([g.seen.two, solved(g)]).toEqual([true, false])
    g = run(order(run(order(g, 2)), 0))
    expect(g.seen.only).toBe(true)
    g = run(move(g, 0))
    expect(g.seen.lost).toBe(true)
    g = run(order(move(g, 4), 2))
    g = run(ask(move(g, 4), 4))
    expect([g.seen.refused, g.seen.broken, solved(g)]).toEqual([true, false, true])
  })
})
