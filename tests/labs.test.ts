// Every lab against the numbers in the page that it belongs to. The pages are read from content/, so a number that changes there fails here.
import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import { AREAS } from '../src/areas'
import { LABS } from '../src/labs/registry'
import { estimate, PRACA, RANGE, tornado, transfer } from '../src/labs/estimator/model'
import { FIRST, human, LADDER, request, show, showHuman } from '../src/labs/latency/model'
import { doubles, MOMENTS, outcome, PRICE } from '../src/labs/lost-answer/model'
import { BROWSERS, carries, FIRST as TAG, header, pathFits, REQUESTS, wrongIn, type SameSite } from '../src/labs/cookie/model'
import { ask, full, LID, most, move, nextIn, rides, wait } from '../src/labs/jar/model'
import { missed, nextTen, picture, pin, start, take, twice, type Walk } from '../src/labs/pages/model'
import { believes, FIRST as ORDER, hex, toBytes, varint, write } from '../src/labs/telegram/model'
import { allOrders, play, START, wrong, type Who } from '../src/labs/race/model'
import { lowestHit, queueChance, run as shop, TRIPS } from '../src/labs/request-path/model'
import { border, catchUp, run as mail } from '../src/labs/slow-mail/model'
import { CLIENTS, dropped, FIRST as RULES, walk } from '../src/labs/packet/model'
import { CALLERS, decide, FIRST as POLICY } from '../src/labs/policy/model'
import { enough, loads, nodeOf, slotOf } from '../src/labs/node/model'
import { BEFORE, flip, next, PEOPLE, prevented, SEATS, start as ferry, total, twice as promised } from '../src/labs/cut/model'
import { play as sleep } from '../src/labs/late/model'
import { ask as askR, MINUTES, stops } from '../src/labs/quorum/model'
import { address, call, clock, GOOD_FOR, GUESTS, H, knows, MOVES, OFFICES, plan, start as evening, tell, wrong as wrongDoor, write as note } from '../src/labs/number/model'
import { at as moment, DESIGNS, losses, picture as pictureOf, run as ferries, TOTAL } from '../src/labs/lost-car/model'
import { Bbr, busy, day, HOME, Line, MILL, Reno, Sender, single } from '../src/labs/stone/model'
import { ANSWERS, arrives, differs, dots, fits, ip, LETTERS, own, SACK, takes, THEIRS, VISITORS, WALL, WANTED, winner, written, YOURS } from '../src/labs/longest/model'
import { evaluate, PRESETS, refusedInFailover, spareCost, survivesAny, type Plan } from '../src/labs/zones/model'

const page = (p: string) => readFileSync(`content/${p}/README.md`, 'utf8')
const n = (x: number, digits = 0) => x.toLocaleString('en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits })

describe('request path', () => {
  const text = page('system-design/caching-strategies/cache-aside')
  const at = (hit: number, more = {}) => shop({ reads: 100_000, hit, programs: 40, cache: true, ...more })
  it('has the rows of the table in DL-08', () => {
    for (const [hit, row] of [[0.99, '| 99 % | 1,000 | 2 | 8 % |'], [0.98, '| 98 % | 2,000 | 4 | 17 % |'], [0.88, '| 88 % | 12,000 | 24 | 100 %, the limit |'], [0.825, '| 82.5 % | 17,500 | 35 | 146 %'], [0, '| 0 % | 100,000 | 200 | 833 % |']] as const) {
      const r = at(hit)
      expect(row).toContain(`| ${n(r.misses)} | ${n(r.cores)} | ${n(r.busy * 100)} %`)
      expect(text).toContain(row)
    }
  })
  it('refuses 88 of 100 without the cache, and finds the limit of 88 %', () => {
    expect(at(0.99, { cache: false }).refusedShare).toBeCloseTo(0.88)
    expect(text).toContain('true for 12 readers of 100')
    expect(lowestHit(100_000)).toBe(88)
    expect(at(0.88).refused).toBe(0)
    expect(at(0.87).refused).toBeCloseTo(1000)
  })
  it('takes 0.25 ms for a hit, 2.0 for a miss and 0.2675 on average', () => {
    expect(TRIPS.miss.reduce((s, h) => s + h.ms, 0)).toBe(2)
    expect(TRIPS.hit[0].ms).toBe(0.25)
    expect(at(0.99).mean).toBeCloseTo(0.2675, 4)
    expect(text).toContain('0.2675 ms')
  })
  it('knows the queue formula: one core at 50 % makes half of all wait', () => { expect(queueChance(1, 0.5)).toBeCloseTo(0.5); expect(queueChance(2, 1)).toBeCloseTo(1 / 3) })
})

describe('race', () => {
  const go = (order: Who[], r = { token: false, early: false }) => order.reduce((w, who) => play(w, who, r), START)
  const bad: Who[] = ['ana', 'ana', 'clara', 'clara', 'ana']
  it('leaves 59 in the cache in the order of RR-10, and in no other', () => {
    const w = go(bad)
    expect([w.cache, w.database, wrong(w)]).toEqual([59, 49, true])
    const all = allOrders({ token: false, early: false })
    expect(all).toHaveLength(10)
    expect(all.filter((o) => o.wrong).map((o) => o.order)).toEqual([bad])
  })
  it('refuses the late store with a token, in every order', () => {
    expect(go(bad, { token: true, early: false })).toMatchObject({ cache: null, refused: true })
    expect(allOrders({ token: true, early: false }).some((o) => o.wrong)).toBe(false)
  })
  it('stores 59 in spite of the token if the delete comes before the commit, as stale_set.py prints', () => {
    expect(page('system-design/caching-strategies/cache-aside')).toContain('delete before commit  lease    reader: 59 stored')
    expect(allOrders({ token: true, early: true }).some((o) => o.wrong)).toBe(true)
  })
})

describe('zones', () => {
  const text = page('cloud/cloud-models/regions-availability-zones')
  const three: Plan = { parts: [3, 3, 3], copies: [1, 1, 1] }
  it('needs 30,000 vCPU in three zones, for $350,400 a month', () => {
    expect(survivesAny(three)).toBe(true)
    expect(n(spareCost(three))).toBe('350,400')
    expect(text).toContain('350,400')
    expect(survivesAny({ parts: [3, 3, 2], copies: [1, 1, 1] })).toBe(false)
  })
  it('is at 150 % without a spare', () => {
    const r = evaluate(PRESETS[1].plan, [true, false, false])
    expect(n(r.vcpu)).toBe('13,333')
    expect(r.load).toBeCloseTo(1.5)
    expect(text).toContain('13,333 vCPU are left for a load of 20,000: 150 %')
  })
  it('stops if two of three copies are gone, and pauses for 3 s if only the leader is', () => {
    expect(evaluate(three, [true, true, false]).orders).toBe('stop')
    expect(evaluate(three, [true, false, false]).orders).toBe('pause')
    expect(evaluate(three, [false, false, true]).orders).toBe('go')
    expect(evaluate(PRESETS[2].plan, [true, false, false]).orders).toBe('stop')
    expect(evaluate(three, [true, false, false]).safe).toBe(true)
    expect(evaluate(three, [true, true, false]).safe).toBe(false)
    expect(evaluate({ parts: [3, 3, 3], copies: [1, 1, 0] }, [true, false, false])).toMatchObject({ safe: true, orders: 'stop' })
    expect(refusedInFailover).toBe(95)
    expect(text).toContain('= 95 orders are refused')
  })
})

describe('estimator', () => {
  const text = page('system-design/capacity-estimation/back-of-the-envelope-math')
  it('ends at $45,381 like the six lines of NU-05', () => {
    const e = estimate(PRACA)
    expect([n(e.avg), n(e.peak), n(e.busy), e.machines, n(e.gbit, 2), n(e.outGb / 1000), n(e.diskGb / 1000, 1)]).toEqual(['5,787', '17,000', '85', 54, '5.44', '608', '43.8'])
    expect([n(e.compute), n(e.disks), n(e.out), n(e.total)]).toEqual(['7,569', '3,504', '34,308', '45,381'])
    expect(text).toContain('7,569 + 3,504 + 34,308   = $45,381 a month')
    expect(Math.round(transfer(900_000))).toBe(48_891)
  })
  it('has the bars of SM-14 in the same order', () => {
    const rows = tornado(PRACA)
    expect(rows.map((r) => r.key)).toEqual(['opens', 'kb', 'users', 'cpu', 'peak', 'kbIn'])
    for (const r of rows) expect(text).toContain(`x or / ${RANGE[r.key]}`)
    for (const r of rows) expect(text.replace(/ +/g, ' ')).toContain(`${n(r.low)} ${n(r.high)} moves the bill by`)
  })
})

describe('latency', () => {
  const text = page('system-design/capacity-estimation/latency-numbers')
  it('adds up to the two sums of NU-07', () => {
    expect(request(FIRST).total).toBe(153)
    const sp = { ...FIRST, place: 'saopaulo' as const }
    expect(request(sp).total).toBe(38)
    expect(request({ ...sp, work: 'half' }).total).toBe(35.5)
    expect(request({ ...sp, answer: 'packed' }).total).toBe(33.2)
    for (const s of ['153.00 ms', '38.00 ms', '35.5 ms', '33.2 ms']) expect(text).toContain(s)
  })
  it('spends 23.35 ms in the server with 61 reads, and 6.5 or 3.0 ms for five calls', () => {
    const server = (c: typeof FIRST) => request(c).total - 138 - 6.4
    expect(server(FIRST)).toBeCloseTo(8.6)
    expect(server({ ...FIRST, posts: 'single' })).toBeCloseTo(23.35)
    expect(request({ ...FIRST, calls: 'row' }).total - 153).toBeCloseTo(6.5)
    expect(request({ ...FIRST, calls: 'side' }).total - 153).toBeCloseTo(3)
    expect(text).toContain('23.35 ms')
  })
  it('has the times and the human scale of the table in NU-06', () => {
    for (const [ns, h] of [[100, '1.5 min'], [5000, '1.3 h'], [80_000, '21 h'], [250_000, '2.7 days'], [600_000, '6.4 days'], [90_000_000, '2.6 years'], [200_000_000, '5.9 years']] as const) {
      const row = text.split('\n').find((l) => l.startsWith('|') && l.includes(`| ${h} |`))
      expect(row, h).toBeTruthy()
      expect(showHuman(human(ns))).toBe(h)
    }
    for (const r of LADDER) expect(text, r.name).toContain(show(r.ns))
  })
})

describe('slow mail', () => {
  const text = page('system-design/core-trade-offs/synchronous-vs-asynchronous-communication')
  const old = { mailMs: 800, lines: 20, handover: false, room: 1e9, whenFull: 'wait' as const }
  it('is full after 108 s at 800 ms, and then refuses 46 %', () => {
    const r = mail(old)
    expect(r.sends).toBe(25)
    expect(Math.round(r.fullAt!)).toBe(108)
    expect(Math.round(r.refusedShare * 100)).toBe(46)
    expect(text).toContain('all 2,560 slots at 108 s')
    expect(text).toContain('46 % of *all* requests are refused')
  })
  it('is full after 50 s if the mail server hangs for 30 s', () => { const r = mail({ ...old, mailMs: 30_000 }); expect(Math.round(r.fullAt!)).toBe(50); expect(Math.round(r.refusedShare * 100)).toBe(99) })
  it('has its border at 435 ms, and at 870 with 40 lines', () => {
    expect(Math.round(border(20))).toBe(435)
    expect(Math.round(border(40))).toBe(870)
    expect(mail({ ...old, mailMs: 430 }).fullAt).toBeNull()
  })
  it('piles up 12,600 receipts after a handover, gone 111 s later', () => {
    const r = mail({ ...old, handover: true })
    expect(r.fullAt).toBeNull()
    expect(r.seconds.at(-1)!.book).toBe(12_600)
    expect(Math.round(catchUp(12_600))).toBe(111)
  })
})

describe('policy', () => {
  const text = page('cloud/accounts-access/cloud-iam-roles-policies')
  const [shop, thief, report, vendor] = CALLERS
  const all = { ...POLICY, OnlyOurEndpoint: true }
  it('decides like evaluate.py: rows 1 to 4 and 11', () => {
    const row = (n: number) => text.split('\n').find((l) => new RegExp(`^ ?${n} .*(ALLOW|DENY) +(ALLOW|DENY)`).test(l))!
    const same = (n: number, a: { allow: boolean; by: string }) => { expect(row(n)).toContain(a.allow ? 'ALLOW     ALLOW' : 'DENY      DENY'); if (!a.allow && a.by !== 'no yes') expect(row(n)).toContain(a.by) }
    same(1, decide(shop, all)); same(2, decide(thief, all)); same(3, decide(report, all)); same(4, decide(vendor, all))
    same(11, decide(shop, { ...all, AWSRevokeOlderSessions: true }))
    expect(row(3)).toContain('res: no allow')
    expect(decide(report, all).stop).toBe(6)
  })
  it('stops the laptop at the third check, and passes all eight from the server', () => {
    expect(decide(thief, all)).toEqual({ allow: false, stop: 3, by: 'OnlyOurEndpoint' })
    expect(decide(shop, all).allow).toBe(true)
    expect(text).toContain('**`OnlyOurEndpoint` fits: DENY**')
  })
  it('has only one sentence that stops the thief and not the shop', () => {
    const hits = (Object.keys(POLICY) as (keyof typeof POLICY)[]).filter((k) => { const r = { ...POLICY, [k]: !POLICY[k] }; return decide(shop, r).allow && !decide(thief, r).allow })
    expect(hits).toEqual(['OnlyOurEndpoint'])
  })
})

describe('lose a node', () => {
  const text = page('system-design/cache-operations/distributed-caches')
  it('has the table of DL-28', () => {
    for (const nodes of [6, 9, 12, 24]) expect(text.replace(/ +/g, ' ')).toContain(`of ${nodes} nodes ${[0, 1, 2, 3].map((k) => n(loads(nodes, k))).join(' ')} 100,000`)
    expect(enough).toBe(9)
    expect(text).toContain('the loss of one fits from 9 primaries on')
  })
  it('puts sku:88121 into slot 6457 on node 3', () => {
    expect(slotOf('sku:88121')).toBe(6457)
    expect(nodeOf(6457, 6) + 1).toBe(3)
    expect(text).toContain('`GET sku:88121`, slot 6457, node 3')
    expect(slotOf('123456789')).toBe(0x31c3 % 16_384)
    expect(slotOf('{user:1}.a')).toBe(slotOf('{user:1}.b'))
  })
})

describe('packet', () => {
  const text = page('cloud/cloud-networking/security-groups-network-acls')
  const [linux, windows] = CLIENTS
  it('drops the answer at the gate if the way out has no line, and the log says ACCEPT and REJECT', () => {
    const w = walk(linux, RULES)
    expect(w).toMatchObject({ result: 'silence', question: 'ACCEPT', answer: 'REJECT' })
    expect(w.stops.map((s) => [s.place, s.way, s.ok])).toEqual([['gate', 'in', true], ['door', 'in', true], ['program', 'in', true], ['door', 'out', true], ['gate', 'out', false]])
    expect(text).toContain('**ACCEPT for the question and REJECT for the answer** can only be the ACL')
    expect(text).toContain('10.40.12.7 10.40.96.15 41822 5432')
  })
  it('lets Linux through a line of 32768 to 60999, and not every Windows', () => {
    const r = { ...RULES, gateOut: 'linux' as const }
    expect([walk(linux, r).result, walk(windows, r).result]).toEqual(['connected', 'silence'])
    expect([dropped(linux.picks, 'linux'), (dropped(windows.picks, 'linux') * 100).toFixed(1), (dropped([1024, 65535], 'linux') * 100).toFixed(1)]).toEqual([0, '27.7', '56.2'])
    expect(text).toContain('27.7% dropped')
    expect(walk(windows, { ...RULES, gateOut: 'all' }).result).toBe('connected')
  })
  it('refuses at once only if the program is missing', () => {
    expect(walk(linux, { ...RULES, gateOut: 'all', program: false }).result).toBe('refused')
    expect(walk(linux, { ...RULES, door: false, gateOut: 'all' })).toMatchObject({ result: 'silence', question: 'REJECT', answer: null })
  })
})

describe('the areas', () => {
  it('each have a lab of their own at the top of their overview', () => {
    for (const a of AREAS) expect(LABS.find((l) => l.id === a.hero)?.area, a.name).toBe(a.slug)
  })
})

describe('lose the answer', () => {
  const text = page('apis-backend/correctness-patterns/idempotency')
  const has = { nothing: 'none', started: 'started, attempt 1', done: 'done, attempt 1' }
  it('has the ten rows of crash_lab.py', () => {
    const [knows, not] = text.split('-- the bank does not recognize a repeated reference')
    for (const [part, bank] of [[knows.slice(knows.lastIndexOf('-- the bank recognizes')), true], [not, false]] as const) for (const id of ['A', 'B', 'C', 'D', 'E'] as const) {
      const row = new RegExp(`^${id} .*$`, 'm').exec(part)![0]
      const o = outcome(id, { word: true, bank })
      expect(row).toContain(has[o.book])
      expect(row).toContain({ paid: '201 paid  ', repeated: '201 paid (replayed)  ', 'call later': '409 still running  ' }[o.atOnce])
      expect(row).toMatch(o.later === 'paid' ? /201 paid +\d$/ : /201 paid \(replayed\) +\d$/)
      expect(row.at(-1)).toBe(String(o.paid))
    }
  })
  it('says like CO-05 where the money has moved, and pays the price of the page', () => {
    expect(['way', 'B', 'D', 'back'].map((m) => outcome(m as 'B', { word: false, bank: false }).paidFirst)).toEqual([0, 0, 1, 1])
    expect(text).toContain('| The request never arrived | no |')
    expect(text).toContain('| The server died after the bank paid | yes |')
    expect(text).toContain(`Pay ${PRICE.toFixed(2)}, word "mia-1"`)
  })
  it('is only safe at every moment when both books know the word', () => {
    expect([{ word: false, bank: false }, { word: true, bank: false }, { word: true, bank: true }].map(doubles)).toEqual([4, 2, 0])
    expect(MOMENTS).toHaveLength(7)
  })
})

describe('fill the jar', () => {
  const text = page('apis-backend/rate-limiting/token-bucket')
  const web = { size: 200, perToken: 0.01 }, park = { size: 6, perToken: 600 }
  it('has every row of slowmotion.py', () => {
    // [milliseconds to wait before, requests]
    let j = full(web)
    const rows: [number, number][] = [[0, 1], [0, 199], [0, 150], [10, 0], [490, 0], [500, 150], [500, 50], [2000, 0]]
    for (const [ms, asked] of rows) {
      j = wait(j, web, ms / 1000)
      if (asked) j = ask(j, web, asked)
      const passed = asked ? j.log.at(-1)!.passed : 0
      expect(text).toMatch(new RegExp(`^ +${n(j.t * 1000)}   .* ${passed} +${asked - passed} +${Math.floor(j.left)} +${n(nextIn(j, web) * 1000)} ms$`, 'm'))
    }
  })
  it('tells the 150 refused ones to come back in one second', () => {
    const r = ask(full(web), web, 350).log[0]
    expect([r.passed, r.asked - r.passed, r.retry]).toEqual([200, 150, 1])
    expect(text).toContain('Retry-After: 1')
  })
  it('lets at most size + rate × T pass', () => {
    for (const [t, row] of [[1, '200 + 100 × 1 = 300'], [10, '200 + 100 × 10 = 1,200'], [60, '200 + 100 × 60 = 6,200'], [3600, '200 + 100 × 3,600 = 360,200']] as const) { expect(row).toMatch(new RegExp(`= ${n(most(web, t))}$`)); expect(text).toContain(row) }
  })
  it('tells Nell’s afternoon', () => {
    let j = ask(full(park), park, 6)
    j = ask(wait(j, park, 300), park, 1)
    expect(j.log[1]).toMatchObject({ passed: 0, retry: 300 })
    j = ask(wait(j, park, 65 * 60), park, 4)
    expect(j.left).toBe(2)
    expect(wait(j, park, 30 * 60).left).toBe(5)
    expect(text).toContain('writes "2 left at 3:10"')
    expect(text).toContain('2 left, and 30 minutes have passed, so 3 more. That makes 5.')
  })
  it('gives two rides for one token only if the lid stays on the shelf', () => {
    const run = (o: string, takes: boolean) => [...o].reduce((x, c) => move(x, c === 'p' ? 'pia' : 'oskar', takes), LID)
    expect(rides(run('popo', false))).toBe(2)
    expect(text).toContain('2 requests passed with 1 token')
    for (const o of ['popopo', 'ppoo', 'oopp', 'opopop', 'poopop']) expect(rides(run(o, true)), o).toBe(1)
  })
})

describe('turn the page', () => {
  const text = page('apis-backend/contract-design/pagination')
  /** SM-13: two pictures, three new cards, a picture, three cards down, a picture. */
  const afternoon = (rule: 'skip' | 'note') => {
    let w: Walk = picture(picture(start(rule)))
    w = pin(pin(pin(w)))
    w = picture(w)
    for (const c of [4728, 4725, 4719]) w = take(w, c)
    return picture(w)
  }
  const range = (p: number[]) => `${p[0]} to ${p.at(-1)}`
  it('reads the same cards as the two clients of SM-13', () => {
    const [skip, note] = [afternoon('skip'), afternoon('note')]
    expect(text).toContain('4731, 4732 and 4733 are committed')
    expect(text).toContain('4728, 4725 and 4719 are deleted')
    const rows = ['page 1', 'page 2', 'page 3', 'page 4'].map((p) => text.split('\n').find((l) => l.includes(`| ${p} is read |`))!)
    rows.forEach((row, i) => { const cells = row.split('|'); expect(cells[4]).toContain(range(skip.pictures[i])); expect(cells[5]).toContain(range(note.pictures[i])) })
    expect(twice(skip)).toEqual([4713, 4712, 4711])
    expect(missed(skip)).toEqual([4703, 4702, 4701])
    expect(new Set(skip.pictures.flat()).size).toBe(37)
    expect(text).toContain('40 read, 37 different')
    expect([twice(note), missed(note)]).toEqual([[], []])
  })
  it('goes on behind a card that is gone', () => {
    let w = picture(picture(start('note')))
    w = take(w, 4711)
    expect(nextTen(w)[0]).toBe(4710)
  })
})

describe('take a message apart', () => {
  const text = page('apis-backend/binary-contracts/field-numbers-the-wire-format')
  it('writes the 12 bytes of step2.py', () => {
    const b = toBytes(write(ORDER, 'reuse', 'number'))
    expect(text).toContain(`Wilma's telegram, 12 bytes: ${hex(b)}`)
    expect(toBytes(write(ORDER, 'none', 'number'))).toEqual(b)
    expect(hex(varint(12990))).toBe('be 65')
  })
  it('is read by an old card as EV-10 says', () => {
    const five = (c: 'reuse' | 'new', k: 'number' | 'text') => believes(write(ORDER, c, k))
    expect(five('reuse', 'number')[4]).toMatchObject({ state: 'wrong', value: 48, name: 'station' })
    expect(five('reuse', 'text')[4].state).toBe('missing')
    expect(text).toContain('If the new field were a text, its wire type would differ, and the reader would find the field missing')
    for (const k of ['number', 'text'] as const) expect(five('new', k).map((r) => r.state)).toEqual(['right', 'right', 'right', 'right', 'right', 'kept'])
  })
  it('reads every price that the slider can send', () => {
    for (let price = 10; price <= 20000; price += 10) expect(believes(write({ ...ORDER, price }, 'none', 'number'))[3].value).toBe(price)
  })
})

describe('who gets the cookie', () => {
  const text = page('apis-backend/http-messages/cookies')
  const good = { ...TAG, domain: false, secure: true, httpOnly: true }
  it('has the table of TR-11', () => {
    const says = (id: string, s: SameSite) => carries(REQUESTS.find((r) => r.id === id)!, { ...good, sameSite: s }, 'Chrome').carries
    const all = ['Strict', 'Lax', 'None'] as const
    expect(all.map((s) => says('link', s))).toEqual([false, true, true])
    expect(all.map((s) => says('form', s))).toEqual([false, false, true])
    expect(all.map((s) => says('picture', s))).toEqual([false, false, true])
    expect(text).toContain('| Click on a link on another site (GET, opens a page) | no | **yes** | yes |')
    expect(text).toContain('| Form on another site (POST, opens a page) | no | no | **yes** |')
    expect(text).toContain('| Picture, script or frame on another site | no | no | yes, if the browser allows third-party cookies |')
  })
  it('takes a missing SameSite as DF-21 says', () => {
    const form = REQUESTS.find((r) => r.id === 'form')!
    expect(BROWSERS.map((b) => carries(form, { ...good, sameSite: 'missing' }, b).carries)).toEqual([false, true, true])
    expect(text).toContain('| Missing `SameSite` is treated like `Lax` | since 80 | only behind a setting (since 69) | no |')
    expect(text).toContain('| `None` is refused without `Secure` | since 80 | since 131 | no |')
  })
  it('compares paths up to a slash', () => expect(['/orders', '/orders/7', '/ordersheet'].map((p) => pathFits('/orders', p))).toEqual([true, true, false]))
  it('is right in all browsers only with a written Lax', () => {
    const ok = (s: SameSite) => BROWSERS.every((b) => !wrongIn({ ...good, sameSite: s }, b).length)
    expect((['missing', 'Strict', 'Lax', 'None'] as const).filter(ok)).toEqual(['Lax'])
    expect(header({ ...good, sameSite: 'Lax' })).toBe('Set-Cookie: session=8131; Path=/; Secure; HttpOnly; SameSite=Lax')
  })
})

describe('cut the line', () => {
  const text = page('distributed-systems/fundamental-limits/cap-theorem')
  const all = (f: ReturnType<typeof ferry>) => { for (const _ of PEOPLE) f = next(f); return f }
  it('sells 42 tickets if both go on, and 40 if one of them refuses', () => {
    const both = all(flip(ferry()))
    expect(total(both)).toBe(42)
    expect(text).toContain('37 + 3 + 2 = 42 tickets for 40 seats')
    expect([BEFORE + both.lists.harbor.length, BEFORE + both.lists.island.length]).toEqual([40, 39])
    expect(promised(both)).toEqual([38, 39])
    const one = all(flip(ferry({ harbor: true, island: false })))
    expect([total(one), promised(one), prevented(one)]).toEqual([40, [], true])
    expect(total(all(flip(ferry({ harbor: false, island: false }))))).toBe(BEFORE)
  })
  it('gives each person the answer of timeline.py', () => {
    const rows = (part: string) => PEOPLE.map((p) => new RegExp(`${p.hour} s  ${p.who.replace(/^the /, 'an? ').replace('.', '\\.')} at \\S+\\s+(error|seat \\d+)`).exec(part)![1])
    const [, one, any] = text.split(/one truth: only a majority answers|always answer, every ticket is a row/)
    const says = (f: ReturnType<typeof ferry>) => all(flip(f)).came.map((c) => ('seat' in c ? `seat ${c.seat}` : 'error'))
    expect(says(ferry({ harbor: true, island: false }))).toEqual(rows(one))
    expect(says(ferry())).toEqual(rows(any))
  })
  it('needs no refusal while the line works, and says that the ferry is full', () => {
    const f = all(ferry())
    expect([total(f), promised(f), prevented(f)]).toEqual([SEATS, [], false])
    expect(f.came.slice(3)).toEqual([{ cut: false, no: 'full' }, { cut: false, no: 'full' }])
  })
})

describe('the late writer', () => {
  const text = page('distributed-systems/coordination-services/distributed-locks-fencing-tokens')
  it('has the moments of LW-12', () => {
    const plain = sleep({ lock: 10, pause: 10, compares: false }), safe = sleep({ lock: 10, pause: 10, compares: true })
    const at = (what: string) => plain.moments.find((m) => m.what === what)!.t
    expect([at('A reads'), at('A stands still'), at('order 119'), at('B gets the lock'), at('B reads'), at('B writes'), at('A writes')]).toEqual([0.5, 1, 5, 10, 10.2, 10.5, 11])
    for (const t of ['0.5', '1.0', '5.0', '10.0', '10.2', '10.5', '11.0']) expect(text).toContain(`| ${t} s |`)
    expect([plain.file, safe.file, safe.refused]).toEqual([118, 119, true])
    expect(text).toContain('A goes on with its next line and writes 118 invoices with number 33 | **118** | 119 |')
  })
  it('never loses the invoice with numbers, and always can without them', () => {
    for (let lock = 5; lock <= 60; lock++) {
      for (let pause = 0; pause <= 90; pause++) {
        expect(sleep({ lock, pause, compares: true }).file).toBe(119)
        const s = sleep({ lock, pause, compares: false })
        expect(s.file === 118).toBe(1 + pause > s.b + 0.5)
      }
      expect(sleep({ lock, pause: 90, compares: false }).file).toBe(118)
    }
  })
})

describe('how many have to answer', () => {
  const text = page('distributed-systems/replication-mechanics/quorums')
  it('counts the reads that miss as the table of SZ-09', () => {
    const rows = [...text.matchAll(/^ (\d)  (\d)  (\d)  (yes|no)\s+(yes|no)\s+(\d+) of (\d+)\s+(\S+)\s+(\S+)/gm)]
    expect(rows.length).toBe(9)
    for (const [, n, w, r, meet, , miss, of, write, read] of rows) {
      const a = askR({ n: +n, w: +w, r: +r, off: [] })
      expect([a.misses, a.sets.length]).toEqual([+miss, +of])
      expect(+w + +r > +n).toBe(meet === 'yes')
      expect(stops(+n, +w).toExponential(1)).toBe(Number(write).toExponential(1))
      expect(stops(+n, +r).toExponential(1)).toBe(Number(read).toExponential(1))
    }
  })
  it('stops for the minutes of SZ-10', () => {
    for (const [, k, n, minutes] of text.matchAll(/^(\d) of (\d) +\d +\S+ +([\d.]+)$/gm)) expect((stops(+n, +k) * MINUTES).toFixed(2)).toBe(minutes)
  })
  it('keeps a write that was reported as failed on the machines that are on', () => {
    const a = askR({ n: 3, w: 2, r: 1, off: [1, 2] })
    expect([a.writes, a.reads, a.fresh, a.sets]).toEqual([false, true, [0], [{ who: [0], old: false }]])
    expect(askR({ n: 3, w: 2, r: 1, off: [0, 1, 2] })).toMatchObject({ writes: false, reads: false, fresh: [], sets: [] })
    expect(text).toContain('But A has stored the value, and nobody takes it back. **The error means "unknown", not "no".**')
  })
  it('misses nothing whenever W + R > N, whatever is down', () => {
    for (let n = 3; n <= 6; n++) for (let w = 1; w <= n; w++) for (let r = 1; r <= n; r++) for (let mask = 0; mask < 2 ** n; mask++) {
      const a = askR({ n, w, r, off: Array.from({ length: n }, (_, i) => i).filter((i) => mask >> i & 1) })
      if (w + r > n) expect(a.misses).toBe(0)
      else if (!mask) expect(a.misses).toBeGreaterThan(0)
    }
  })
})

describe('ask your way to a number', () => {
  const text = page('networking/dns/dns-resolution')
  const find = () => (['capital', 'Lipa', 'Oldtown'] as const).reduce((d, o) => note(call(d, o)), evening())
  it('has the evening of ID-01 and ID-02', () => {
    const d = find()
    expect([clock(GUESTS[0].at), clock(d.now), d.calls, address(d)!.house]).toEqual(['9:56 p.m.', '10:00 p.m.', 3, 12])
    expect(d.notes.map((n) => n.says)).toEqual(['2', '53', '12'])
    expect(clock(d.notes[2].until)).toBe('12:00 a.m.')
    expect(Object.values(OFFICES).reduce((s, o) => s + o.secs, 0)).toBe(240)
    for (const s of ['**The capital**, after 10 seconds', '**Lipa**, after 30 seconds', '**Oldtown**, after 3 minutes and 20 seconds: "Zoran? Mill Lane 12. That\'s good for two hours."', 'Its number is 2.', 'Its number is 53.', 'At eleven Zoran moves to number 30', 'For the next day every other name in `photos.example` costs one question']) expect(text).toContain(s)
  })
  it('sends the third guest to the wrong door, and the fourth to the right one after one call', () => {
    let d = tell(tell(tell(find())))
    expect(d.served.map((s) => [s.calls, s.house, wrongDoor(s)])).toEqual([[3, 12, false], [0, 12, false], [0, 12, true]])
    expect([clock(d.now), address(d), knows(d, 'Oldtown')]).toEqual(['12:10 a.m.', undefined, true])
    d = tell(call(d, 'Oldtown'))
    expect(d.served[3]).toMatchObject({ calls: 1, house: 30 })
    expect(tell(d)).toBe(d)
  })
  it('needs all three calls again without a note, and never calls an office without its number', () => {
    let d = evening()
    expect(call(d, 'Oldtown')).toMatchObject({ lacks: 'Oldtown', calls: 0, now: d.now })
    for (const o of ['capital', 'Lipa', 'Oldtown'] as const) d = call(d, o)
    d = tell(d)
    expect([d.notes, address(d), knows(d, 'Lipa')]).toEqual([[], undefined, false])
  })
  it('plans the move: the old notes have to run out before it', () => {
    expect([plan(MOVES, GOOD_FOR).minutes, plan(0, GOOD_FOR).minutes]).toEqual([120, 120])
    for (let cut = 0; cut <= MOVES; cut += 600) for (const short of [60, 600]) {
      // Somebody copies the line in every minute before the move. The last note that's still good says how long the old address lives
      let worst = MOVES
      for (let t = 0; t <= MOVES; t += 60) worst = Math.max(worst, t + (t >= cut && t < MOVES ? short : t < cut ? GOOD_FOR : 0))
      expect(Math.abs(plan(cut, short).until - worst)).toBeLessThanOrEqual(60)
      expect(plan(cut, short).minutes <= 1).toBe(short === 60 && cut <= H)
    }
    expect(text).toContain('make the TTL short, and wait until the old one has run out everywhere')
  })
})

describe('one car is missing', () => {
  const text = page('networking/tcp/head-of-line-blocking')
  const names = { one: 'one connection', six: 'six connections', streams: 'streams' }
  it('prints the tables of step2.py for packet 40 and for 40 to 49', () => {
    for (const many of [1, 10]) {
      const table = text.split(many === 1 ? '$ python3 step2.py 40\n' : '$ python3 step2.py 40-49\n')[1]
      for (const d of DESIGNS) {
        const r = ferries(d, losses(40, many)), row = table.split('\n').find((l) => l.startsWith(names[d]))!
        expect(row.slice(16).trim().split(/\s+/)).toEqual([...r.done.map((t) => t.toFixed(1)), String(r.waited)])
      }
    }
  })
  it('holds back what slowrun.py says at every moment', () => {
    const lines = text.split('$ python3 slowrun.py')[1].split('```')[0].split('\n').filter((l) => / ms /.test(l))
    expect(lines).toHaveLength(8)
    for (const l of lines) {
      const [t, ...rest] = l.replace(' ms', '').trim().split(/\s+/).map(Number)
      expect(DESIGNS.flatMap((d) => { const m = moment(ferries(d, losses(40, 1)), t); return [m.held, m.given, m.pictures] })).toEqual(rest)
    }
  })
  it('makes all six late in one line, and one in the others, except at the end', () => {
    const late = (n: number, many = 1) => DESIGNS.map((d) => ferries(d, losses(n, many)).late)
    expect([pictureOf(4), pictureOf(40), pictureOf(TOTAL)]).toEqual([4, 4, 6])
    for (let n = 18; n <= TOTAL - 6; n++) expect(late(n)).toEqual([[1, 2, 3, 4, 5, 6], [pictureOf(n)], [pictureOf(n)]])
    // An early copy is there before the last packets are, so in the end nothing is late with one line
    for (let n = 1; n <= 11; n++) expect(late(n)[0]).toEqual([])
    expect(late(TOTAL)).toEqual([[6], [6], [6]])
    for (const n of [40, 300]) expect(late(n, 6).map((l) => l.length)).toEqual([6, 6, 6])
    expect(late(40, 5).map((l) => l.length)).toEqual([6, 5, 5])
    expect(late(0).flat()).toEqual([])
  })
})

describe('keep the stone busy', () => {
  const text = page('networking/tcp/congestion-control')
  it('has the table of step1.py mill for a fixed number under way', () => {
    const rows = [...text.split('$ python3 step1.py mill')[1].split('```')[0].matchAll(/^ +(\d+) +([\d.]+) +(\d+) s +(\d+)$/gm)]
    expect(rows).toHaveLength(5)
    for (const [, w, minute, bell, lost] of rows) {
      const line = new Line(MILL), s = new Sender(line, +w)
      s.fill(); line.run(600)
      const done = s.done, fallen = line.dropped
      line.run(4200)
      expect([((s.done - done) / 60).toFixed(1), String(s.trip), String(line.dropped - fallen)]).toEqual([minute, bell, lost])
    }
  })
  it('tells Carmen’s morning as ID-01', () => {
    const d = day('carmen', 0, 20), at = (t: number) => d.seconds[t]
    expect(at(60)).toMatchObject({ underWay: 24, slides: 8, chute: 15, grinds: true, fallen: 0 })
    expect(text).toContain('After one minute 24 baskets are under way (8 slide, 15 wait, one is being ground)')
    expect(d.falls[0]).toBe(72)
    expect(d.cuts.slice(0, 2).map((c) => [c.t, Math.round(c.from), Math.round(c.to)])).toEqual([[116, 51, 26], [218, 27, 14]])
    for (const s of ['At 1:12 basket number 50 finds the chute full', 'At 1:56 the boy calls', 'from 51 to 26', 'About a hundred seconds later another number is missing, and she halves again, from 27 to 14']) expect(text).toContain(s)
    expect(d.falls.filter((f) => f < 116)).toHaveLength(22)
  })
  it('is Esteban of step4.py on the home line', () => {
    const line = new Line(HOME), e = new Bbr(line, 10)
    e.watch(); line.run(120)
    const says = /measured: ([\d.]+) Mbit\/s and (\d+) ms, so (\d+) packets fit\n(\d+) lost, ([\d.]+) Mbit\/s, round trip (\d+) ms on average/.exec(text)!.slice(1)
    expect([((e.best * 1448 * 8) / 1e6).toFixed(1), (e.least * 1000).toFixed(0), (e.best * e.least).toFixed(0), String(line.dropped), ((e.done * 1448 * 8) / 120 / 1e6).toFixed(1), ((1000 * e.log.reduce((s, x) => s + x[2], 0)) / e.log.length).toFixed(0)]).toEqual(says)
  })
  it('is Carmen of step2.py on the home line', () => {
    const line = new Line(HOME), c = new Reno(line, 10)
    c.watch(); line.run(1.2)
    expect([line.falls[0], c.cuts[0].t, c.cuts[1].t].map((t) => Math.round(t * 1000))).toEqual([401, 561, 961])
    expect(c.cuts[0]).toMatchObject({ from: 1625 })
  })
  it('can be solved by hand with 5 and 6 only, and the long chute keeps a small basket for five minutes', () => {
    const right = Array.from({ length: 40 }, (_, i) => i + 1).filter((w) => { const d = day('you', w, 20), s = d.seconds[600]; return busy(d, 600) === 1 && s.chute <= 1 })
    expect(right).toEqual([5, 6])
    const most = (who: 'carmen' | 'esteban', room: number) => Math.max(...day(who, 0, room).seconds.map(single))
    expect(most('carmen', 20)).toBeLessThan(120)
    expect(most('carmen', 200)).toBeGreaterThan(400)
    expect(most('esteban', 200)).toBe(most('esteban', 20))
    expect(day('esteban', 0, 20).seconds.at(-1)!.fallen).toBe(0)
  })
})

describe('which label wins', () => {
  const text = page('networking/routing/routing-tables')
  it('sends each address where step1.py sends it', () => {
    const rows = [...text.split('$ python3 step1.py\n')[1].split('```')[0].matchAll(/^(\S+) +(\S+) +next/gm)]
    expect(rows).toHaveLength(4)
    for (const [, a, label] of rows) { const l = winner(WALL, ip(a))!; expect(l.len ? written(l) : '0.0.0.0/0').toBe(label) }
    expect(LETTERS.map((a) => winner(WALL, a)!.len)).toEqual([26, 20, 8, 0, 20, 8])
    expect(dots(ip('255.0.10.1'))).toBe('255.0.10.1')
  })
  it('names the lamp in which a label differs exactly when it doesn’t fit', () => {
    for (const a of [...LETTERS, ...SACK, ...VISITORS]) for (const l of [...WALL, YOURS, THEIRS, ...ANSWERS.two]) expect(differs(a, l) === -1).toBe(fits(a, l))
    expect(differs(ip('10.20.7.130'), WALL[0])).toBe(25)
  })
  it('takes one letter out of the sack with all 32 lamps, and none with 8 or fewer', () => {
    expect(SACK.every((a) => winner(WALL, a)!.len === 8)).toBe(true)
    expect(takes(32)).toEqual([WANTED])
    for (let len = 0; len <= 32; len++) { expect(takes(len).length).toBe(takes(len).filter((a) => fits(a, own(len))).length); if (len <= 8) expect(takes(len)).toEqual([]); else if (len < 32) expect(takes(len).length).toBeGreaterThan(1) }
  })
  it('gives YouTube its visitors back as RC-29 says', () => {
    const all = (s: boolean, a: 'none' | 'same' | 'two') => VISITORS.map((v) => arrives(v, s, a))
    expect(all(true, 'none')).toEqual(['YouTube', 'Pakistan', 'Pakistan', 'YouTube', 'YouTube'])
    expect(all(true, 'same')).toEqual(['YouTube', 'both', 'both', 'YouTube', 'YouTube'])
    expect(new Set([...all(true, 'two'), ...all(false, 'none')])).toEqual(new Set(['YouTube']))
    const bgp = page('networking/routing/bgp-autonomous-systems')
    for (const s of [`announces ${written(YOURS)}`, `18:47 | Pakistan Telecom (17557) announces ${written(THEIRS)}`, '20:07 | YouTube announces the same /24', '20:18 | YouTube adds two /25']) expect(bgp).toContain(s)
    expect(text).toContain('the longest prefix that most networks accept from each other')
  })
})
