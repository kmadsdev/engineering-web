// The labs of Data Structures & Algorithms against the numbers and the outputs of their pages.
import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import * as cake from '../src/labs/cake/model'
import * as school from '../src/labs/school/model'
import * as coat from '../src/labs/coat/model'
import * as kids from '../src/labs/kids/model'
import * as coins from '../src/labs/coins/model'

const D = 'content/data-structures-algorithms/'
const page = (p: string) => readFileSync(`${D}${p}/README.md`, 'utf8')

describe('who took the cake?', () => {
  const text = page('algorithm-paradigms/binary-search')
  it('has the times and the pictures of the page', () => {
    expect([1, 240, 287, 360, 480].map(cake.time)).toEqual(['22:01', '2:00', '2:47', '4:00', '6:00'])
    expect([230, 250, 380].map(cake.time)).toEqual(['1:50', '2:10', '4:20'])
    for (const s of ['number 287, from 2:47', 'number 230, from 1:50', 'picture 380, from 4:20', 'away for 20 pictures', 'number 360, from 4:00']) expect(text).toContain(s)
    expect(Array.from({ length: 481 }, (_, p) => cake.gone(2, p)).filter((g, p, a) => g && !a[p - 1])).toHaveLength(2)
  })
  it('needs nine looks with the middle, wherever the reader starts', () => {
    let k = cake.START, n = 0
    while (cake.left(k) > 1) { k = cake.look(k, (k.there + k.gone) >> 1); n++ }
    expect([n, k.gone]).toEqual([9, 287])
    for (let p = 1; p < 480; p++) { const l = cake.look(cake.START, p); expect(l.there < 287 && l.gone >= 287).toBe(true) }
  })
  it('plays the two rules of quim.py, and the one that works', () => {
    const one = cake.search({ move: 'before', stop: 'same' }), two = cake.search({ move: 'on', stop: 'same' }), good = cake.search({ move: 'on', stop: 'touch' })
    expect(one).toMatchObject({ right: 286, ends: true }); expect(one.looks).toHaveLength(8)
    expect(one.looks[1]).toEqual({ p: 360, gone: true, left: 240, right: 359 })
    expect(two).toMatchObject({ left: 286, right: 287, ends: false })
    expect(good).toMatchObject({ left: 286, right: 287, ends: true }); expect(good.looks).toHaveLength(9)
    expect(cake.search({ move: 'before', stop: 'touch' }).right).not.toBe(287)
  })
  it('finds Quim in the second night, as break_it.py prints, and the driver behind 2:10', () => {
    const rule = { move: 'on', stop: 'touch' } as const, night = cake.search(rule, 2)
    expect(text).toContain(`looks ${night.looks.map((l) => l.p).join(' ')}\nthe search says ${night.right}`)
    expect(cake.search(rule, 2, 250)).toMatchObject({ right: 380 }); expect(cake.search(rule, 2, 250).looks).toHaveLength(7)
    expect(text).toContain('After seven looks she has picture 380')
    for (let from = 250; from < 380; from++) expect(cake.search(rule, 2, from).right).toBe(380)
    const early = Array.from({ length: 230 }, (_, from) => cake.search(rule, 2, from).right)
    expect(new Set(early)).toEqual(new Set([230, 380]))
  })
})

describe('school is closed', () => {
  const text = page('graph-algorithms/breadth-first-search')
  const all = (from: 'front' | 'top') => { let t = school.START; while (t.pile.length) t = school.take(t, from).town; return t }
  it('has the lists of step1.py, and each number is known on both sides', () => {
    const lists = readFileSync(`${D}graph-algorithms/breadth-first-search/build/step1.py`, 'utf8')
    for (const f of school.FAMILIES) { expect(lists).toContain(`${f}: ${school.LISTS[f].join(' ')}`); for (const g of school.LISTS[f]) expect(school.LISTS[g]).toContain(f) }
  })
  it('goes ring by ring from the front, and too deep from the top', () => {
    const wide = all('front')
    expect(wide.calls).toEqual({ Adebayo: 0, Bela: 1, Cem: 1, Dara: 1, Emil: 1, Fenna: 2, Gitta: 2, Hugo: 3, Sibel: 3, Jurek: 4 })
    expect(text).toContain(`${school.wayBack(wide, 'Jurek').reverse().join(' -> ')} (4 calls)`)
    expect(all('top').calls).toMatchObject({ Hugo: 5, Jurek: 4 })
  })
  it('never makes a chain longer than five or shorter than four, however the reader mixes', () => {
    const ends = new Set<number>(), names = new Set<string>()
    const go = (t: school.Town) => { if (!t.pile.length) { const l = school.longest(t); ends.add(t.calls[l]); if (t.calls[l] === 5) names.add(l); expect(Object.keys(t.calls)).toHaveLength(10); return } go(school.take(t, 'front').town); if (t.pile.length > 1) go(school.take(t, 'top').town) }
    go(school.START)
    expect([...ends].sort()).toEqual([4, 5])
    expect([...names].sort()).toMatchInlineSnapshot(`
      [
        "Hugo",
        "Jurek",
        "Sibel",
      ]
    `)
  })
  it('counts the calls of ID-03, and the best time is one round before Sibel’s', () => {
    const r = [0, 1, 2, 3, 99].map(school.rounds)
    expect(r[4].map((x) => x.calls)).toEqual([4, 11, 9, 4, 2]); expect(text).toContain('4 in the first round, then 11, 9, 4, and 2')
    expect(r.map(school.total)).toEqual([32, 17, 20, 25, 30]); expect(text).toContain('in all 20 calls instead of 30')
    expect(r[0][0].calls).toBe(19); expect(text).toContain('make 19 calls for the same four yeses')
    for (const x of r) expect(school.lastNews(x)).toBe(4)
  })
})

describe('whose coat is it?', () => {
  const text = page('hash-based-structures/hash-maps-sets')
  it('hangs the coats where the page hangs them', () => {
    expect(coat.FULL).toEqual({ 480: '5480', 483: '2483', 484: '7483', 485: '1483', 487: '9487' })
    expect(coat.GUESTS.map((g) => coat.walk(coat.FULL, g.number).seen.length)).toEqual([1, 1, 1, 2, 3])
    for (const s of ['Hooks 483 and 484 are taken, so his coat goes on 485', 'Three looks instead of one', 'On average it takes 200 looks']) expect(text).toContain(s)
  })
  it('loses Dan’s coat behind an empty hook, and finds it behind a clip', () => {
    expect(coat.walk(coat.without(false), '1483')).toEqual({ seen: [483, 484], found: false })
    expect(coat.walk(coat.without(true), '1483')).toEqual({ seen: [483, 484, 485], found: true })
    expect(coat.place(coat.without(true), '3483')).toBe(484)
  })
  it('gives everybody a coat on the longer rail only if every coat has moved', () => {
    const found = (m: coat.Moves) => coat.GUESTS.filter((g) => coat.walk(coat.longRail(m), g.number, 4).found).map((g) => g.name)
    expect(found('none')).toEqual([]); expect(found('shifted')).toEqual(['Cleo', 'Dan']); expect(found('all')).toHaveLength(5)
    for (const g of coat.GUESTS) expect(coat.walk(coat.longRail('all'), g.number, 4).seen).toHaveLength(1)
  })
})

describe('pick a child', () => {
  const text = page('sorting-selection/quicksort-quickselect')
  const total = (row: readonly number[], h: kids.Habit, seed = 1) => kids.looks(kids.run(row, h, seed))
  it('starts with the row of step1.py and has the page’s numbers for 400', () => {
    expect(readFileSync(`${D}sorting-selection/quicksort-quickselect/build/step1.py`, 'utf8')).toContain(`heights = [${kids.FRIDAY.join(', ')}]`)
    expect(kids.most(400)).toBe(79_800); expect(text).toContain('79,800 looks')
    expect(Math.round(kids.average(400) / 100) * 100).toBe(3700); expect(text).toContain('about 3,700 looks')
    expect(text).toContain('about 860 looks on average')
  })
  it('needs 13 looks at best and 28 at worst, and each fixed habit has a row that ruins it', () => {
    expect([kids.fewest(8), kids.most(8), Math.round(kids.average(8))]).toEqual([13, 28, 17])
    expect([total(kids.ROWS.friday, 'first'), total(kids.ROWS.friday, 'middle'), total(kids.ROWS.monday, 'first'), total(kids.ROWS.monday, 'middle')]).toEqual([13, 28, 28, 13])
  })
  it('draws fairly: the average of the hat is 17 in both rows', () => {
    for (const row of Object.values(kids.ROWS)) {
      const all = Array.from({ length: 4000 }, (_, i) => total(row, 'hat', i + 1))
      expect(all.reduce((a, b) => a + b) / all.length).toBeCloseTo(kids.average(8), 0)
      expect(Math.min(...all)).toBe(13); expect(Math.max(...all)).toBeLessThanOrEqual(28)
    }
  })
  it('puts everybody in order, whatever the reader picks', () => {
    const next = kids.dice(7)
    for (let i = 0; i < 400; i++) {
      let g = kids.start(kids.FRIDAY), n = 0
      while (g.some((x) => x.state === 'open')) { const open = g.filter((x) => x.state === 'open').flatMap((x) => x.kids), r = kids.pick(g, open[Math.floor(next() * open.length)]); g = r.groups; n += r.looks }
      expect(g.flatMap((x) => x.kids)).toEqual(kids.ROWS.monday); expect(n >= 13 && n <= 28).toBe(true)
    }
  })
})

describe('coins of 1, 4 and 6', () => {
  const text = page('algorithm-paradigms/dynamic-programming')
  const brute = (n: number, fours: number): number => (n ? 1 + Math.min(...coins.COINS.filter((c) => c <= n && (c !== 4 || fours)).map((c) => brute(n - c, fours - (c === 4 ? 1 : 0)))) : 0)
  it('fills the strip like Perla', () => {
    const s = coins.strip(30)
    expect(s.slice(0, 9).map((p) => p.coins)).toEqual([0, 1, 2, 3, 1, 2, 1, 2, 2])
    for (let n = 0; n <= 16; n++) expect(s[n].coins).toBe(brute(n, 99))
    expect(coins.readBack(s, 8)).toEqual([4, 4]); expect(coins.readBack(s, 10)).toEqual([4, 6])
    expect(coins.COINS.map((c) => coins.withLast(s, 8, c))).toEqual([3, 2, 3])
    const wrong = s.flatMap((p, n) => (coins.enno(n).length > p.coins ? [n] : []))
    expect(wrong).toEqual([8, 9, 14, 15, 20, 21, 26, 27]); expect(text).toContain('it fails for 8, 9, 14, 15, 20, 21, 26 and 27')
    expect(s.reduce((n, _, i) => n + coins.COINS.filter((c) => c <= i).length, 0)).toBe(82); expect(text).toContain('82 looks to the left')
  })
  it('has the two strips of noon, as forgot.py prints', () => {
    const gone = coins.strip(16, 0), one = coins.strip(16, 1)
    expect(gone[4].coins).toBe(4)
    for (let n = 0; n <= 16; n++) { expect(gone[n].coins).toBe(brute(n, 0)); expect(one[n].coins).toBe(brute(n, 1)) }
    expect([4, 7, 8, 12, 14, 16].map((n) => one[n].coins)).toEqual([1, 2, 3, 2, 4, 3])
    expect(text).toContain('So 8 now takes 3 coins: 6, 1 and 1.')
  })
})

describe('what the labs say about a mixture and about Friday’s row', () => {
  it('names the late families: with no chain of five, only Gitta and Sibel can hear it later than needed', () => {
    const rings: Record<string, number> = {}
    for (let t = school.START; ;) { Object.assign(rings, t.calls); if (!t.pile.length) break; t = school.take(t, 'front').town }
    const late = new Set<string>()
    const go = (t: school.Town) => {
      if (!t.pile.length) { if (t.calls[school.longest(t)] === 4) late.add(school.FAMILIES.filter((f) => t.calls[f] > rings[f]).join()); return }
      go(school.take(t, 'front').town); if (t.pile.length > 1) go(school.take(t, 'top').town)
    }
    go(school.START)
    expect([...late].sort()).toEqual(['', 'Gitta,Sibel'])
  })
  it('counts 128 of 40,320 rows that ruin the middle one, and Friday’s is one of them', () => {
    const rows = (a: number[]): number[][] => (a.length < 2 ? [a] : a.flatMap((x, i) => rows([...a.slice(0, i), ...a.slice(i + 1)]).map((p) => [x, ...p])))
    const all = rows([...kids.FRIDAY]), worst = all.filter((r) => kids.looks(kids.run(r, 'middle')) === kids.most(8))
    expect([all.length, worst.length]).toEqual([40320, 128])
    expect(worst.some((r) => r.join() === kids.FRIDAY.join())).toBe(true)
  })
})
