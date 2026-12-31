// The labs of Low-Level Design against the numbers and the programs of their pages.
import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import * as bank from '../src/labs/bank/model'
import * as layers from '../src/labs/layers/model'
import * as dancers from '../src/labs/dancers/model'
import * as desk from '../src/labs/desk/model'

const page = (p: string) => readFileSync(`content/low-level-design/${p}/README.md`, 'utf8')

describe('break the bank', () => {
  const text = page('concurrency-basics/race-conditions-critical-sections')
  const count = (...ways: [bank.Way, bank.Way]) => { const all = bank.orders(ways); return [all.length, all.filter(bank.broken).length] }
  it('has as many orders as the programs of the page, and as many bad ones', () => {
    expect([count('old', 'old'), count('again', 'again'), count('sentence', 'sentence'), count('line', 'line'), count('sentence', 'old')]).toEqual([[6, 4], [20, 12], [2, 0], [2, 0], [3, 1]])
    for (const s of [/now_has +6 orders, +4 bad/, /looks_again +20 orders, +12 bad/, /one_sentence +2 orders, +0 bad/, /stays_on_the_line +2 orders, +0 bad/, /one_sentence and now_has: 3 orders, 1 bad/]) expect(text).toMatch(s)
  })
  it('plays the Thursday of the scene', () => {
    const b = ([0, 1, 0, 1] as const).reduce((x, who) => bank.call(x, who, ['old', 'old']), bank.START)
    expect([b.card, bank.out(b)]).toEqual([20, 160])
  })
  it('never pays more than once if both use a cure', () => {
    for (const w of ['sentence', 'line'] as const) for (const b of bank.orders([w, w])) expect([b.card, bank.out(b)]).toEqual([20, 80])
    const busy = bank.call(bank.call(bank.START, 0, ['line', 'line']), 1, ['line', 'line'])
    expect(busy.calls.at(-1)!.say).toBe('busy'); expect(bank.order(busy)).toBe('0')
  })
})

describe('Fatou’s page, please', () => {
  const text = page('structural-patterns/decorator')
  const lines = (order: string) => { const d = layers.play(order.split(' > ') as layers.Layer[]); return [d.visits.map((v) => v.ms), d.visits.map((v) => v.result), layers.PROMISES.filter((p) => !d.kept[p])] }
  it('plays the two orders of the page step by step', () => {
    const leo = 'page of /leo/today', fatou = 'page of /fatou/today'
    expect(lines('count > login > cache > retry > limit')).toEqual([[1720, 20, 220, 20, 3420], [fatou, fatou, leo, 'please log in', 'no answer within 1000 ms'], ['patient']])
    expect(lines('count > cache > login > limit > retry')).toEqual([[1020, 220, 0, 0, 1020], ['no answer within 1000 ms', fatou, fatou, fatou, 'no answer within 1000 ms'], ['private', 'recovers']])
    expect(text).toContain('**3,420**, no page')
  })
  const all = layers.allOrders(), day = (ms?: number) => all.map((o) => layers.play(o, ms))
  it('counts all 120 orders like step4.py', () => {
    const days = day()
    for (const p of layers.PROMISES) expect(text).toContain(`${p.padEnd(8)} kept by ${String(days.filter((d) => d.kept[p]).length).padStart(3)}`)
    const n = [0, 1, 2, 3, 4, 5].map((k) => days.filter((d) => layers.keeps(d) === k).length)
    expect(n).toEqual([0, 30, 40, 40, 10, 0])
    n.forEach((x, k) => expect(text).toContain(`${k} promises kept by ${String(x).padStart(3)}`))
    // The lab says that the last promise is either `patient` or `recovers`, and that the place of the limit decides
    days.forEach((d, i) => { const inside = all[i].indexOf('limit') > all[i].indexOf('retry'); expect([d.kept.recovers, d.kept.patient]).toEqual([inside, !inside]) })
  })
  it('keeps all five in the same three orders from 200 to 693 ms', () => {
    const good = (ms: number) => day(ms).flatMap((d, i) => (layers.keeps(d) === 5 ? [all[i].join(' > ')] : [])).sort()
    expect(good(600)).toEqual(['count > login > cache > retry > limit', 'count > login > retry > cache > limit', 'count > login > retry > limit > cache'])
    for (const ms of [200, 450, 650, 693]) expect(good(ms)).toEqual(good(600))
    for (const ms of [100, 150, 694, 700, 1500]) expect(good(ms)).toEqual([])
    for (const o of good(600)) expect(text).toContain(o)
  })
})

describe('who has to go?', () => {
  const text = page('medium-problems/design-an-lru-cache')
  /** The fewest and the most runs to the garden, over every choice. */
  const span = (e: dancers.Evening): [number, number] => {
    if (!dancers.mustGo(e)) return [e.fetched.length, e.fetched.length]
    const all = e.line.slice(1).map((k) => span(dancers.send(e, k)))
    return [Math.min(...all.map((x) => x[0])), Math.max(...all.map((x) => x[1]))]
  }
  it('begins like the scene: 3 goes to the front, 8 comes in, and 1 leaves by Winifred’s rule', () => {
    expect(dancers.BEGIN.line).toEqual([8, 3, 5, 7, 1])
    expect(dancers.winifred().sent[0]).toBe(1)
    expect(text).toContain('8 3 5 7 1')
  })
  it('counts the runs of Winifred, of somebody who knows the calls, and the fewest there are', () => {
    expect([dancers.winifred().fetched.length, dancers.knows().fetched.length]).toEqual([5, 3])
    expect(span(dancers.BEGIN)).toEqual([3, 11])
    expect([dancers.seconds(dancers.winifred()), dancers.seconds(dancers.knows())]).toEqual([360, 240])
    // The same rule written as a plain list
    let line: number[] = [...dancers.START], runs = 0
    for (const c of dancers.CALLS) { if (line.includes(c)) line = line.filter((x) => x !== c); else { runs++; line.pop() } line.unshift(c) }
    expect(runs).toBe(5)
  })
  it('keeps the line whole in as many orders as orders.py, and names the right reason', () => {
    const orders = (l: number[]): number[][] => (l.length < 2 ? [l] : l.flatMap((x) => orders(l.filter((y) => y !== x)).map((r) => [x, ...r])))
    const all = orders([1, 2, 3, 4, 5, 6])
    for (const [me, n] of [[5, 32], [7, 28], [3, 28], [1, 28]] as const) {
      expect(all.filter((o) => dancers.whole(o.reduce((h, l) => dancers.hand(h, l, me), dancers.HANDS), me))).toHaveLength(n)
      expect(text).toContain(`moving ${me} to the front:  ${n} of 720 orders`)
    }
    for (const o of all) {
      const at = (l: number) => o.indexOf(l), closed = Math.max(at(1), at(2)) < Math.min(at(3), at(4)), last = at(6) > Math.max(at(4), at(5))
      expect(dancers.whole(o.reduce((h, l) => dancers.hand(h, l), dancers.HANDS))).toBe(closed && last)
    }
  })
})

describe('buttons that do nothing', () => {
  const text = page('uml-diagrams/state-machine-diagrams'), card = Object.keys(desk.CARD) as desk.Case[]
  const right = (w: Iterable<desk.Case>) => { const f = desk.search(new Set(w)); return !f.bad && !f.stuck && !f.noWayOut && !f.idle.length }
  it('has the card of the page, and the train does what the arrows say', () => {
    expect(text).toContain('Lock leads from boarding to bars locked, open leads back. Start leads to on the track, brake to back, open to leaving, next to boarding.')
    expect([desk.CASES.length, card.length]).toEqual([25, 6]); expect(text).toContain('the card has only 6 arrows')
    for (const c of card) { const [circle, b] = c.split(': ') as [desk.Circle, desk.Button]; expect(desk.circleOf(desk.press(desk.TRAIN[circle], b))).toBe(desk.CARD[c]) }
  })
  it('accepts only the card: every other desk with one button more or less has a reason', () => {
    expect(right(card)).toBe(true)
    for (const c of desk.CASES) expect(right(card.includes(c) ? card.filter((x) => x !== c) : [...card, c])).toBe(false)
    const bad = desk.CASES.filter((c) => !card.includes(c) && desk.search(new Set([...card, c])).bad)
    expect(bad).toEqual(['boarding: start', 'on the track: open', 'back: start', 'leaving: start'])
  })
  it('finds the shortest way into trouble', () => {
    expect(desk.search(new Set(desk.CASES)).bad).toEqual({ way: ['start'], what: 'loose' })
    expect(desk.search(new Set([...card, 'back: start'])).bad).toEqual({ way: ['lock', 'start', 'brake', 'start'], what: 'twice' })
    expect(desk.search(new Set([...card, 'on the track: open'])).bad).toEqual({ way: ['lock', 'start', 'open'], what: 'loose' })
    expect(desk.search(new Set()).stuck).toBe('boarding')
    for (const [c, where] of [['back: open', 'back'], ['leaving: next', 'leaving'], ['on the track: brake', 'on the track'], ['bars locked: start', 'bars locked']] as const) expect(desk.search(new Set(card.filter((x) => x !== c))).stuck).toBe(where)
  })
  it('needs all four lamps for one button', () => {
    const asks = ['on', 'off', null] as const, good: string[] = []
    for (const a of asks) for (const b of asks) for (const c of asks) for (const d of asks) if (desk.ALL_PICTURES.every((p) => desk.allows([a, b, c, d], p) === (desk.circleShown(p) === 'bars locked'))) good.push([a, b, c, d].join())
    expect(good).toEqual(['on,off,off,off'])
    expect(desk.ALL_PICTURES.filter((p) => !desk.circleShown(p))).toHaveLength(11); expect(text).toContain('Only 5 of them belong to a circle on the card. The other 11 make no sense')
  })
})

describe('Fatou’s page, please: which layers stand wrong', () => {
  it('names a pair for a broken promise, and none for a kept one, as the table of the page does', () => {
    for (const o of layers.allOrders()) {
      const d = layers.play(o)
      for (const p of layers.PROMISES) expect([o.join(), p, layers.wrong(o, p).length > 0]).toEqual([o.join(), p, !d.kept[p]])
    }
  })
  it('blames the order at every limit of the slider that lets a good visit through', () => {
    for (const o of layers.allOrders()) for (let limit = 250; limit <= 1500; limit += 50) {
      const d = layers.play(o, limit)
      for (const p of layers.PROMISES) if (!d.kept[p]) expect([o.join(), limit, p, layers.wrong(o, p).length > 0]).toEqual([o.join(), limit, p, true])
    }
  })
})
