// Opens the built site in a real browser: every kind of page, light and dark, on a laptop and a phone, and then uses it.
// Run: pnpm browser   (CHROME_BIN says where Chrome is)
import { chromium, type Page } from 'playwright-core'
import { AREAS } from '../src/areas.ts'
import { LABS } from '../src/labs/registry.ts'
import { serve } from './serve.ts'

const site = await serve(0)
const browser = await chromium.launch(process.env.CHROME_BIN ? { executablePath: process.env.CHROME_BIN } : { channel: 'chrome' })
const problems: string[] = []
let checks = 0
const ok = (yes: unknown, what: string) => { checks++; if (!yes) problems.push(what) }
const CA = '/subjects/system-design/caching-strategies/cache-aside'
const only = process.argv[2]

async function open(path: string, o: { w?: number; dark?: boolean; calm?: boolean } = {}) {
  const w = o.w ?? 1440
  const page = await browser.newPage({ viewport: { width: w, height: w < 700 ? 844 : 900 }, colorScheme: o.dark ? 'dark' : 'light', hasTouch: w < 700, isMobile: w < 700, reducedMotion: o.calm ? 'reduce' : 'no-preference' })
  page.setDefaultTimeout(8000)
  const name = `${path} ${w}${o.dark ? ' dark' : ''}`
  page.on('console', (m) => { if (['error', 'warning'].includes(m.type())) problems.push(`${name}: console: ${m.text().slice(0, 300)}`) })
  page.on('pageerror', (e) => problems.push(`${name}: ${e.message.slice(0, 300)}`))
  page.on('request', (r) => { if (!r.url().startsWith(site.url) && !/^(data|blob):/.test(r.url())) problems.push(`${name}: asks another server: ${r.url()}`) })
  page.on('response', (r) => { if (r.status() >= 400 && !path.includes('nothing')) problems.push(`${name}: ${r.status()} for ${r.url()}`) })
  await page.goto(site.url + path, { waitUntil: 'networkidle' })
  return page
}

/** Contrast of every visible text, names of controls and the size of what can be touched. */
const inspect = (page: Page) => page.evaluate((room) => {
  const out: string[] = []
  const rgb = (s: string) => { const c = document.createElement('canvas').getContext('2d')!; c.fillStyle = '#000'; c.fillStyle = s; c.fillRect(0, 0, 1, 1); const d = c.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255] }
  const memo = new Map<string, number[]>()
  const parse = (s: string) => { if (!memo.has(s)) memo.set(s, rgb(s)); return memo.get(s)! }
  const lum = (c: number[]) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4 }); return 0.2126 * r + 0.7152 * g + 0.0722 * b }
  const back = (el: Element | null): number[] => { for (; el; el = el.parentElement) { const c = parse(getComputedStyle(el).backgroundColor); if (c[3] > 0.98) return c } return [255, 255, 255, 1] }
  const seen = new Set<string>()
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT)
  while (walk.nextNode()) {
    const el = walk.currentNode.parentElement!
    if (!walk.currentNode.textContent!.trim() || el.closest('svg, script, noscript, .vh, :disabled, [aria-disabled=true], .off') || !el.checkVisibility({ opacityProperty: true, contentVisibilityAuto: true })) continue
    const s = getComputedStyle(el), key = `${s.color}|${s.fontSize}|${s.fontWeight}|${el.className}`
    if (seen.has(key)) continue
    seen.add(key)
    const a = lum(parse(s.color)), b = lum(back(el)), ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)
    const large = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.6 && Number(s.fontWeight) >= 700)
    if (ratio < (large ? 3 : 4.5)) out.push(`contrast ${ratio.toFixed(2)} of "${el.textContent!.trim().slice(0, 40)}" (${el.className || el.tagName})`)
  }
  for (const el of document.querySelectorAll<HTMLElement>('button, input, summary, [role=tab]')) {
    if (!el.checkVisibility({ contentVisibilityAuto: true })) continue
    const r = el.getBoundingClientRect()
    if (r.width < 24 || r.height < 24) out.push(`too small to touch: ${el.outerHTML.slice(0, 90)} ${r.width.toFixed(0)}×${r.height.toFixed(0)}`)
    if (!(el.getAttribute('aria-label') || el.textContent!.trim() || (el as HTMLInputElement).labels?.length)) out.push(`a control without a name: ${el.outerHTML.slice(0, 90)}`)
  }
  if (document.documentElement.scrollWidth > room) {
    const wide = [...document.querySelectorAll('main *')].find((e) => e.getBoundingClientRect().right > room + 1 && !e.closest('.table-frame, pre, .tabs, dialog'))
    out.push(`scrolls sideways: ${document.documentElement.scrollWidth} px, ${wide?.outerHTML.slice(0, 100)}`)
  }
  return out
}, page.viewportSize()!.width)

/** The room that is kept for a lab until it has loaded. If it's wrong, the text below it jumps. */
async function room() {
  for (const l of LABS) for (const [i, w] of [1440, 390].entries()) {
    const t = l.topics[0], page = await open(`/${t.path}#${t.id}`, { w })
    await page.locator(`#lab-${l.id}`).scrollIntoViewIfNeeded()
    const h = await page.locator(`#lab-${l.id} .lab-body[data-ready]`).evaluate((e) => e.getBoundingClientRect().height)
    ok(Math.abs(h - l.height[i]) < 60, `${l.id} ${w}: ${Math.round(h)} px high, ${l.height[i]} are kept`)
    await page.close()
  }
}
const tests: Record<string, () => Promise<void>> = {
  room,
  async pages() {
    const paths = ['/', ...AREAS.map((a) => `/subjects/${a.slug}`), CA, `${CA}#rr-10`, `${CA}#check`, '/subjects/system-design/caching-strategies/read-through', '/subjects/system-design/core-trade-offs/latency-vs-throughput',
      '/subjects/cloud/cloud-models/regions-availability-zones', '/subjects/system-design/labs', ...LABS.map((l) => `/subjects/${l.area}/labs/${l.id}`), '/about', '/nothing-here']
    const jobs = paths.flatMap((p) => [1440, 390].flatMap((w) => [false, true].map((dark) => ({ p, w, dark }))))
    await Promise.all(Array.from({ length: 4 }, async () => {
      for (let j = jobs.pop(); j; j = jobs.pop()) {
        const page = await open(j.p, { w: j.w, dark: j.dark })
        ok((await page.locator('h1').count()) === 1, `${j.p}: not exactly one h1`)
        for (const x of await inspect(page)) problems.push(`${j.p} ${j.w}${j.dark ? ' dark' : ''}: ${x}`)
        checks++
        await page.close()
      }
    }))
    // The missing page answers with 404, and Chrome writes that into the console
    for (let i = problems.length - 1; i >= 0; i--) if (/nothing-here .*console: Failed to load resource/.test(problems[i])) problems.splice(i, 1)
  },
  async reading() {
    const page = await open(`${CA}#rr-10`)
    ok(await page.locator('#tab-under-the-hood[aria-selected=true]').count(), 'a link to a topic does not open its level')
    const top = await page.locator('#rr-10').evaluate((e) => e.getBoundingClientRect().top)
    ok(top > 90 && top < 240, `the topic of the link is at ${top} px`)
    ok((await page.locator('#the-idea').getAttribute('hidden')) === 'until-found', 'the browser can’t search in closed levels')
    await page.locator('#rr-10 a.cite').first().click()
    ok(/Nishtala/.test(await page.locator('.panel .source').innerText()), 'a number doesn’t show its source')
    ok(page.url().endsWith('#rr-10'), 'a number of a source moves the page')
    await page.locator('#rr-10 .topic-foot button').click()
    await page.locator('#tab-under-the-hood').press('ArrowRight')
    ok(await page.locator('#tab-build-your-own[aria-selected=true]').count(), 'the arrow keys don’t change the level')
    await page.locator('#file-model-py summary').click()
    await page.waitForFunction(() => document.querySelector('#file-model-py code')?.parentElement && document.querySelector('#file-model-py pre')!.textContent!.includes('def misses'))
    await page.reload({ waitUntil: 'networkidle' })
    ok(await page.locator('#rr-10 .s-ok').count(), 'a read topic is forgotten')
    await page.goto(`${site.url}/subjects/system-design`, { waitUntil: 'networkidle' })
    ok(await page.getByRole('link', { name: 'Continue with Cache-Aside' }).count(), 'the overview has no way back to the last page')
    await page.close()
  },
  async moving() {
    const page = await open('/subjects/system-design')
    await page.evaluate(() => { (window as any).same = true })
    await page.locator('.map a', { hasText: 'Cache-Aside' }).click()
    await page.waitForURL(`**${CA}`)
    await page.locator('h1', { hasText: /^Cache-Aside$/ }).waitFor()
    ok((await page.locator('#id-01 .prose').innerText()).includes('Clara owns a shoe shop'), 'a page that is opened by a link has no text')
    ok(/^Cache-Aside · /.test(await page.title()), 'the title doesn’t change')
    await page.goBack()
    await page.waitForFunction(() => document.querySelector('h1')?.textContent?.startsWith('Say how many'))
    ok(await page.evaluate(() => (window as any).same), 'the page was loaded again')
    await page.goForward()
    await page.waitForFunction(() => document.querySelector('#id-01 .prose')?.textContent?.includes('Clara'))
    await page.close()
    // The first page keeps its text after going away and coming back
    const first = await open(CA)
    await first.locator('.refs a', { hasText: 'Cache Stampede' }).click()
    await first.waitForFunction(() => document.querySelector('h1')?.textContent === 'Cache Stampede')
    await first.goBack()
    await first.waitForFunction(() => document.querySelector('h1')?.textContent === 'Cache-Aside')
    ok((await first.locator('#id-01 .prose').innerText()).includes('Clara owns'), 'the first page lost its text')
    await first.close()
  },
  async search() {
    const page = await open('/subjects/cloud')
    ok((await page.locator('.menu li .badge').count()) === 1 && /Data Structures & Algorithms New/.test((await page.locator('.menu li:has(.badge)').textContent())!), 'the menu doesn’t name the new area')
    await page.keyboard.press('/')
    await page.keyboard.type('lease tok')
    await page.locator('#hits li').first().waitFor()
    ok((await page.locator('#hits li b').first().innerText()) === 'Lease Tokens', 'the search doesn’t find Lease Tokens first')
    ok((await page.locator('#hits .hit-side .note').first().innerText()) === 'Cache-Aside, System Design', 'a topic in the search doesn’t name its area')
    await page.keyboard.press('Enter')
    await page.waitForURL('**/cache-aside#rr-11')
    await page.locator('#tab-under-the-hood[aria-selected=true]').waitFor()
    await page.waitForTimeout(200)
    const top = await page.locator('#rr-11').evaluate((e) => e.getBoundingClientRect().top)
    ok(top > 90 && top < 240, `the topic that was found is at ${top} px`)
    await page.close()
    // On a slow line the pages come first, then the topics of the open area, then all others
    const p = await open('/subjects/networking'), held: Record<string, () => void> = {}
    await p.route('**/search/*.json', async (r) => { await new Promise<void>((go) => { held[r.request().url().split('/').pop()!] = go }); await r.continue() })
    const until = async (file: string) => { for (let i = 0; i < 80 && !held[file]; i++) await p.waitForTimeout(25); ok(held[file], `the search doesn’t ask for ${file}`); held[file]?.() }
    const says = (text: string) => p.locator('.search-note', { hasText: text }).waitFor().then(() => ok(true, ''), () => ok(false, `the search never says “${text}”`))
    await p.keyboard.press('/'); await p.keyboard.type('bufferbloat'); await says('The list is loading.')
    ok(Object.keys(held).join() === 'pages.json', `the search asks for more than the pages at first: ${Object.keys(held)}`)
    await until('pages.json'); await says('Nothing so far. The topics are still loading.')
    ok(!held['cloud.json'], 'the search asks for another area too early')
    await until('networking.json'); await says('The topics of the other areas are still loading.')
    ok((await p.locator('#hits li b').first().innerText()) === 'Bufferbloat', 'the search doesn’t find a topic of the open area early')
    for (const a of AREAS) if (a.slug !== 'networking') await until(`${a.slug}.json`)
    await p.waitForFunction(() => /^\d+ results?$/.test(document.querySelector('.search-note')!.textContent!)).then(() => ok(true, ''), () => ok(false, 'the search never says that it’s complete'))
    await p.close()
  },
  async table() {
    const page = await open('/subjects/system-design')
    await page.getByLabel('Find subjects').fill('cache')
    const n = await page.locator('#subjects tbody tr').count()
    ok(n > 3 && n < 30, `the filter leaves ${n} rows`)
    await page.locator('#subjects tbody button').first().click()
    await page.locator('.split-topics li').first().waitFor()
    await page.keyboard.press('Escape')
    ok(!(await page.locator('.split').count()), 'Escape doesn’t close the details')
    await page.close()
    // The filter with the keyboard alone, and with a finger
    for (const w of [1440, 390]) {
      const p = await open('/subjects/networking', { w }), rows = () => p.locator('#subjects tbody tr').count(), use = async (name: string) => { const b = p.locator('#subjects').getByRole('button', { name, exact: true }); if (w < 700) await b.tap(); else { await b.focus(); await p.keyboard.press('Space') } }
      const all = await rows(), field = p.getByLabel('Find subjects')
      if (w < 700) await field.tap(); else await field.focus()
      await p.keyboard.type('tcp')
      const some = await rows()
      ok(some > 2 && some < all, `filter ${w}: “tcp” leaves ${some} of ${all} rows`)
      await use('Learning path')
      const ready = await rows()
      ok(ready > 0 && ready < some && (await p.locator('#subjects tbody .d-deep').count()) === ready, `filter ${w}: “Learning path” leaves ${ready} of ${some} rows`)
      if (w > 700) ok(await p.evaluate(() => document.activeElement?.textContent === 'Learning path'), 'filter: the button loses the keyboard')
      await field.fill('no such subject')
      await use('Clear the filter')
      ok((await rows()) === all && (await field.inputValue()) === '', `filter ${w}: it isn’t clear again`)
      ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `filter ${w}: the page scrolls sideways`)
      await p.close()
    }
    // No chapter and no lab stands alone in its row
    for (const a of AREAS) for (const w of [1440, 1024]) {
      const p = await open(`/subjects/${a.slug}`, { w })
      const lonely = await p.locator('.cards.three').evaluateAll((l) => l.filter((g) => { const tops = [...g.children].map((e) => Math.round(e.getBoundingClientRect().top)), last = g.lastElementChild!; return tops.length > 1 && tops.filter((t) => t === tops.at(-1)).length === 1 && last.getBoundingClientRect().width < g.getBoundingClientRect().width - 2 }).length)
      ok(!lonely, `${a.slug} ${w}: a card stands alone in its row`)
      await p.close()
    }
  },
  async motion() {
    const page = await open(`${CA}#rr-10`)
    const box = page.locator('#rr-10 .motion')
    const time = () => box.locator('.motion-stage').evaluate((e) => Number(e.shadowRoot!.getAnimations()[0].currentTime))
    await box.getByRole('button', { name: 'Step 5' }).click()
    await page.waitForTimeout(300)
    const at = await time()
    ok(at > 19_400 && at < 24_100, `step 5 is at ${at} ms`)
    ok(/COMMIT|Clara changes/.test(await box.locator('.motion-text').evaluate((e) => e.textContent!)), 'the text doesn’t follow the step')
    await box.getByRole('button', { name: 'Pause' }).click()
    const a = await time(); await page.waitForTimeout(200)
    ok(a === (await time()), 'pause doesn’t stop')
    await page.getByRole('button', { name: 'Change between light and dark' }).click()
    await page.waitForFunction(() => document.querySelector('#rr-10 .motion-stage')!.shadowRoot!.innerHTML.length && !document.querySelector('#rr-10 .motion-stage')!.shadowRoot!.innerHTML.includes('#191919'))
    ok(Math.abs((await time()) - a) < 5, 'the drawing starts again when the colors change')
    const calm = await open(`${CA}#rr-10`, { calm: true })
    await calm.locator('#rr-10 .motion').getByRole('button', { name: 'Step 5' }).click()
    ok(/^5 \/ 8/.test(await calm.locator('#rr-10 .motion-stage').evaluate((e) => [...e.shadowRoot!.querySelectorAll('.an')].filter((g) => Number(getComputedStyle(g).opacity) > 0.5).map((g) => g.textContent!).find((t) => /^\d+ \/ \d+/.test(t)) ?? '')), 'without motion the drawing doesn’t show the step')
    ok(await calm.locator('#rr-10 .motion').getByRole('button', { name: 'Play' }).count(), 'a step moves although the reader wants no motion')
    await calm.close(); await page.close()
  },
  async figures() {
    const page = await open(CA, { w: 390 })
    await page.locator('#id-01 .drawing .fig-open').click()
    const w = await page.locator('dialog.full img').evaluate((e) => e.getBoundingClientRect().width)
    ok(w >= 860, `a drawing in full size is ${w} px wide`)
    await page.keyboard.press('Escape')
    await page.locator('dialog.full').waitFor({ state: 'detached' })
    await page.locator('#id-01 .photo img').scrollIntoViewIfNeeded()
    await page.close()
    // On a phone every text of a drawing is about 10 px high, what is hidden is announced, and no button lies on a picture
    for (const path of [CA, '/subjects/apis-backend/rate-limiting/token-bucket']) for (const w of [390, 1024, 1440]) {
      const p = await open(path, { w, calm: true })
      for (const t of await p.locator('[role=tab]').all()) {
        await t.click()
        for (const x of await p.evaluate((phone) => [...document.querySelectorAll<HTMLElement>('.fig')].filter((f) => f.checkVisibility()).flatMap((f) => {
          const out: string[] = [], box = f.querySelector<HTMLElement>('.fig-scroll')!, name = f.innerText.slice(0, 40)
          const pic = [...f.querySelectorAll<HTMLElement>('img, .motion-stage')].find((i) => i.checkVisibility())!, need = parseFloat(f.style.getPropertyValue('--need'))
          if (phone && need && pic.getBoundingClientRect().width < need - 1) out.push(`${name}: ${pic.getBoundingClientRect().width} px wide, its text needs ${need}`)
          const hidden = box.scrollWidth > box.clientWidth + 1, hint = f.querySelector<HTMLElement>('.fig-hint')
          if (hidden !== !!(hint?.checkVisibility() && hint.getBoundingClientRect().height > 20)) out.push(`${name}: the hint is wrong, hidden: ${hidden}`)
          const a = f.querySelector('.fig-open')?.getBoundingClientRect(), b = f.querySelector('.fig-frame')!.getBoundingClientRect()
          if (a && a.top < b.bottom) out.push(`${name}: the button lies on the picture`)
          return out
        }), w < 700)) problems.push(`${path} ${w}: ${x}`)
        checks++
      }
      await p.close()
    }
    // The frame of a slow motion goes to where the step happens
    const m = await open('/subjects/apis-backend/http-methods/post#sm-12', { w: 390, calm: true })
    const left = () => m.locator('#sm-12 .fig-scroll').evaluate((e) => e.scrollLeft)
    const seen = new Set<number>()
    for (const b of await m.locator('#sm-12 .motion-steps button').all()) { await b.click(); await m.waitForTimeout(60); seen.add(Math.round(await left())) }
    ok(seen.size > 1, 'a slow motion on a phone doesn’t follow its steps')
    await m.close()
    // The second kind of slow motion: one group for each step, and dots with a clock of their own
    const g = await open('/subjects/networking/routing/bgp-autonomous-systems', { calm: true }), film = g.locator('.motion')
    await g.locator(`#tab-${await film.evaluate((e) => e.closest('[role=tabpanel]')!.id)}`).click()
    await film.scrollIntoViewIfNeeded()
    await film.getByRole('button', { name: 'Step 8' }).click()
    const shown = await film.locator('.motion-stage').evaluate((e) => [[...e.shadowRoot!.querySelectorAll('.s')].flatMap((x, i) => (Number(getComputedStyle(x).opacity) > 0.5 ? [i + 1] : [])).join(), e.shadowRoot!.querySelector('svg')!.getCurrentTime()] as const)
    ok(shown[0] === '8' && shown[1] > 23.8 && shown[1] < 27.2, `the slow motion with groups shows step ${shown[0]} at ${shown[1]} s`)
    ok(/Dunmore gives up/.test(await film.locator('.motion-text').innerText()), 'the slow motion with groups has no captions')
    await g.close()
  },
  async tables() {
    // A wide table says that it goes on, a narrow one says nothing, and the line doesn't move the topic of a link
    for (const w of [1440, 390]) {
      const page = await open('/subjects/distributed-systems/consensus/raft#sl-12', { w })
      const top = await page.locator('#sl-12').evaluate((e) => e.getBoundingClientRect().top)
      ok(top > 90 && top < 240, `tables ${w}: the topic of the link is at ${top} px`)
      let wide = 0
      for (const t of await page.locator('[role=tab]').all()) {
        await t.click()
        await page.waitForTimeout(80)
        const r = await page.locator('.prose .table-frame').evaluateAll((l) => (l as HTMLElement[]).filter((e) => e.checkVisibility()).map((e) => [e.scrollWidth > e.clientWidth + 1, !!e.dataset.more]))
        ok(r.every(([a, b]) => a === b), `tables ${w}: the hint is wrong`)
        wide += r.filter(([a]) => a).length
      }
      ok(w > 700 || wide > 5, `tables: only ${wide} wide ones on a phone`)
      await page.close()
    }
    // Copy gives the whole program, and on a phone the question of "Lose the answer" comes into sight
    const page = await open('/subjects/distributed-systems/fundamental-limits/cap-theorem#cu-13', { w: 390 })
    await page.context().grantPermissions(['clipboard-read', 'clipboard-write'])
    const code = page.locator('#cu-13 .code').first()
    await code.locator('[data-copy]').click()
    ok((await page.evaluate(() => navigator.clipboard.readText())) === (await code.locator('code').textContent()), 'copy doesn’t give the whole text')
    await page.close()
    const lab = await open('/subjects/apis-backend/labs/lost-answer', { w: 390 })
    await lab.getByRole('button', { name: 'The call gets lost', exact: true }).click()
    await lab.waitForTimeout(900)
    ok(await lab.getByRole('button', { name: 'He calls again' }).evaluate((e) => e.getBoundingClientRect().bottom <= innerHeight), 'lose the answer: the question stays below the screen')
    await lab.close()
  },
  async quiz() {
    const page = await open(`${CA}#check`)
    const q = page.locator('.question').first()
    for (let i = 0; i < 3; i++) await q.locator('.choice').nth(i).click()
    ok(await q.locator('.choice[data-state=right]').count(), 'no answer is right')
    await page.close()
  },
  async labs() {
    const solved = (page: Page) => page.locator('.lab-result').waitFor().then(() => true, () => false)
    const slide = (page: Page, name: string, v: number) => page.getByLabel(name, { exact: true }).evaluate((e, x) => { const i = e as HTMLInputElement; Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!.call(i, String(x)); i.dispatchEvent(new Event('input', { bubbles: true })) }, v)
    const press = async (page: Page, ...names: string[]) => { for (const n of names) await page.getByRole('button', { name: n, exact: true }).click() }
    for (const w of [1440, 390]) {
      const at = (l: string) => open(`/subjects/${LABS.find((x) => x.id === l)!.area}/labs/${l}`, { w })
      let p = await at('request-path')
      await press(p, 'Switch the cache off')
      ok(/88 of 100/.test(await p.locator('.lab-facts').innerText()), 'request path: without a cache 88 of 100 are not refused')
      await slide(p, 'Hits in the cache', 88)
      ok(await solved(p), `request path ${w}: 88 % is not the answer`)
      await press(p, 'One step forward', 'One step forward', 'One step forward')
      ok(/2\.00 ms/.test(await p.locator('.hops .sum').innerText()), 'request path: a miss is not 2.00 ms')
      ok((await p.locator('.spent text').allTextContents()).join() === '0.50 ms,1.50 ms', 'request path: the boxes don’t show 0.50 and 1.50 ms')
      await p.close()
      p = await at('race')
      for (const n of ['Look into the cache', 'Read the price in the database', 'Change the price to 49', 'Delete the copy', 'Store the price in the cache']) await p.getByRole('button', { name: n }).click()
      ok(await solved(p), `race ${w}: the order of the page is not wrong`)
      ok(/The cache is wrong/.test(await p.locator('.verdict-box').innerText()), 'race: no verdict')
      await press(p, 'Lease token')
      await p.getByRole('button', { name: 'Look into the cache' }).press('Enter')
      ok(await p.evaluate(() => document.activeElement?.classList.contains('now')), 'race: the keyboard loses its place')
      await press(p, 'Start again')
      for (const n of ['Look into the cache', 'Read the price in the database', 'Change the price to 49', 'Delete the copy', 'Store the price in the cache']) await p.getByRole('button', { name: n }).click()
      ok(/The cache is right/.test(await p.locator('.verdict-box').innerText()), 'race: the token doesn’t help')
      await p.close()
      p = await at('zones')
      await press(p, 'Three zones, no spare', 'Flood zone A')
      ok(/150 % load/.test(await p.locator('.lab-facts').innerText()), 'zones: no overload without a spare')
      for (const z of 'ABC') await press(p, `Servers in zone ${z}: one more`)
      ok(await solved(p), `zones ${w}: three zones with a spare don’t survive`)
      ok(/\$350,400/.test(await p.locator('.lab-facts').innerText()), 'zones: the spare doesn’t cost 350,400')
      await p.close()
      p = await at('estimator')
      ok(/\$45,381/.test(await p.locator('.lab-facts').innerText()), 'estimator: the bill is not 45,381')
      await p.locator('.guesses button').nth(4).click()
      ok(!(await p.locator('.lab-result').count()), 'estimator: a wrong guess counts')
      await p.locator('.guesses button').nth(1).click()
      ok(await solved(p), `estimator ${w}: the right guess doesn’t count`)
      await p.close()
      p = await at('latency')
      await press(p, 'Packed to 10 KB', 'Twice as fast')
      ok(!(await p.locator('.lab-result').count()), 'latency: solved from Virginia')
      await press(p, 'São Paulo')
      ok(await solved(p), `latency ${w}: São Paulo doesn’t solve it`)
      await p.close()
      p = await at('slow-mail')
      await slide(p, 'Time for one mail', 9)
      ok(/after 108 s/.test(await p.locator('.lab-controls').innerText()), 'slow mail: not full after 108 s')
      await slide(p, 'Time', 600)
      await press(p, 'An order book')
      await slide(p, 'Time', 600)
      ok(await solved(p), `slow mail ${w}: the order book doesn’t save the shop`)
      await p.close()
      p = await at('node')
      await p.getByRole('button', { name: /^Node 3,/ }).click()
      ok(/17,500\/s/.test(await p.locator('.lab-facts').innerText()), 'node: one of six is not 17,500 loads')
      await slide(p, 'Nodes', 9)
      ok(await solved(p), `node ${w}: nine nodes are not the answer`)
      await p.close()
      p = await at('lost-answer')
      await press(p, 'The bank has paid', 'He calls again')
      ok(/Paid twice: 259\.80/.test(await p.locator('.two-books').innerText()), 'lose the answer: a repeat without a word is not paid twice')
      await press(p, 'His order and the word “mia-1”', 'Break all seven moments')
      ok(/2 of 7/.test(await p.locator('.every').innerText()) && !(await p.locator('.lab-result').count()), 'lose the answer: solved although the bank doesn’t know the word')
      await press(p, 'The bakery and the bank', 'Break all seven moments')
      ok(await solved(p), `lose the answer ${w}: two books don’t solve it`)
      await p.close()
      p = await at('jar')
      await press(p, 'Six children', '5 minutes', 'One child')
      ok(/next token comes at 2:10/.test(await p.locator('.jar-log').innerText()), 'jar: Nell isn’t told to come back at 2:10')
      await press(p, 'A program’s, at a web shop', '350 at once')
      ok(/200 pass: 200[^]*150 refused: 429, Retry-After: 1/.test(await p.locator('.jar-log').innerText()), 'jar: a burst of 350 isn’t 200 and 150')
      await press(p, 'Pia: Read the lid', 'Oskar: Read the lid', 'Pia: Write 0, let the friend ride', 'Oskar: Write 0, let the friend ride')
      ok(/Two rides, one token/.test(await p.locator('.windows').innerText()) && !(await p.locator('.lab-result').count()), 'jar: the race gives no second ride')
      await press(p, 'Whoever reads it takes it', 'Pia: Read the lid')
      ok(await p.getByRole('button', { name: 'Oskar: Read the lid' }).isDisabled(), 'jar: two people hold one lid')
      await press(p, 'Pia: Write 0, let the friend ride', 'Oskar: Read the lid', 'Oskar: Say no')
      ok(await solved(p), `jar ${w}: the rule for the lid doesn’t solve it`)
      await p.close()
      p = await at('pages')
      const down = (c: number) => p.getByRole('button', { name: new RegExp(`^Card ${c}`) }).click()
      await press(p, 'Take picture 1', 'Pin a new card to the front', 'Take picture 2')
      await down(4728); await down(4727)
      ok(/Twice: 4721[^]*Missed[^]*4711/.test(await p.locator('.finds').innerText()), `pages ${w}: no card twice or missed: ${await p.locator('.finds').innerText()}`)
      await press(p, 'Go on behind the last card', 'Take picture 1', 'Pin a new card to the front', 'Take picture 2')
      await down(4728)
      await press(p, 'Take picture 3', 'Take picture 4')
      ok(await solved(p), `pages ${w}: the note doesn’t solve it`)
      await p.close()
      p = await at('telegram')
      await press(p, 'Add line 7')
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'telegram: solved without a wrong value')
      await press(p, 'Use line 5 again')
      await p.getByText('A wrong value, and no error').waitFor()
      await p.waitForTimeout(400)
      await press(p, 'Add line 7')
      ok(await solved(p), `telegram ${w}: a new line doesn’t solve it`)
      await p.close()
      p = await at('cookie')
      const domain = p.getByRole('switch', { name: /^Domain/ })
      await domain.focus(); await p.keyboard.press('Space'); await p.keyboard.press('Space')
      ok(await domain.isChecked(), `cookie ${w}: a switch loses the keyboard after one press`)
      ok(/You haven’t solved it yet/.test(await p.locator('.lab').innerText()), `cookie ${w}: an unsolved lab doesn’t say that the visitor hasn’t solved it`)
      for (const s of [/^Domain/, /^Secure/, /^HttpOnly/]) await p.getByRole('switch', { name: s }).click()
      ok(/not in Firefox and Safari/.test(await p.locator('.verdict-box').innerText()), 'cookie: a missing SameSite is right everywhere')
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'cookie: solved in Chrome only')
      await press(p, 'Lax')
      ok(await solved(p), `cookie ${w}: a written Lax doesn’t solve it`)
      await p.close()
      if (w === 1440) {
        p = await open('/', { w })
        const tops = await p.locator('.areas > *').evaluateAll((l) => l.map((e) => [e, e.querySelector('.kv')!].map((x) => Math.round(x.getBoundingClientRect().top))))
        ok(tops.length > 1 && tops.every(([card, n]) => tops.every(([c, m]) => c !== card || m === n)), `start page: the numbers of the cards in one row aren’t on one line (${tops.join(' ')})`)
        await p.close()
      }
      p = await at('number')
      const goals = () => p.locator('.goals .done').count()
      await p.getByRole('button', { name: /^Call Oldtown/ }).click()
      ok(/You don’t have the number of Oldtown/.test(await p.locator('.verdict-box').innerText()), 'number: an office answers although nobody knows its number')
      for (const o of ['the capital', 'Lipa', 'Oldtown']) { await p.getByRole('button', { name: new RegExp(`^Call ${o}`) }).click(); await press(p, 'Write it down') }
      ok(/10:00 p\.m\./.test(await p.locator('.guest-says').innerText()), 'number: it isn’t ten o’clock after three calls')
      for (let i = 0; i < 3; i++) await press(p, 'Say: Mill Lane 12')
      ok((await goals()) === 3 && /Nobody opens at No\. 12/.test(await p.locator('.verdict-box').first().innerText()), `number ${w}: the old note sends nobody to the wrong door`)
      await p.getByRole('button', { name: /^Call Oldtown/ }).press('Enter')
      ok(await p.evaluate(() => /^Call Oldtown/.test(document.activeElement?.textContent ?? '')), 'number: the keyboard loses its place')
      await press(p, 'Say: Mill Lane 30', '1 minute')
      await p.waitForTimeout(900)
      ok(/Your change came too late/.test(await p.locator('.move-plan .verdict-box').innerText()) && !(await p.locator('.lab-result').count()), 'number: solved with a change that comes too late')
      await slide(p, 'Change the line at', 3600)
      ok(await solved(p), `number ${w}: a short line two hours before doesn’t solve it`)
      await p.close()
      p = await at('lost-car')
      const facts = () => p.locator('.lab-facts').innerText()
      await slide(p, 'Packet that gets lost', 40)
      ok(/All six pictures are late/.test(await p.locator('.verdict-box').innerText()) && /380 packets had to wait[^]*321\.5 ms/.test(await facts()), 'lost car: packet 40 doesn’t hold back 380 packets')
      await p.locator('.goals .done').first().waitFor()
      await press(p, 'Six lines', 'Streams')
      await p.locator('.goals .done').nth(1).waitFor()
      ok(/Only picture 4 is late/.test(await p.locator('.verdict-box').innerText()) && (await facts()).match(/1 late/g)?.length === 2, `lost car ${w}: streams don’t keep the loss inside picture 4`)
      await slide(p, 'Lost in a row', 5)
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'lost car: solved although the designs differ')
      await slide(p, 'Lost in a row', 6)
      ok(await solved(p), `lost car ${w}: six in a row don’t solve it`)
      const deck = (await p.locator('.cars-deck > svg').boundingBox())!
      await p.locator('.cars-deck > svg').click({ position: { x: deck.width - 2, y: deck.height - 4 } })
      ok(/420, picture 6/.test(await p.locator('.cars-set').innerText()), 'lost car: a press on the last box doesn’t choose packet 420')
      await p.close()
      p = await at('stone')
      ok(/stands still 60 %/.test(await p.locator('.verdict-box').innerText()), 'stone: two baskets keep it busy')
      await slide(p, 'Baskets on the way', 30)
      await p.waitForTimeout(900)
      ok(!(await p.locator('.goals .done').count()) && /lie in the grass/.test(await p.locator('.verdict-box').innerText()), 'stone: 30 baskets count as right')
      await slide(p, 'Baskets on the way', 5)
      await p.locator('.goals .done').first().waitFor()
      await press(p, 'Carmen', 'She hears of it')
      ok(/44 s earlier[^]*from 51 to 26/.test(await p.locator('.verdict-box').innerText()), 'stone: Carmen doesn’t halve from 51 to 26')
      await p.locator('.goals .done').nth(1).waitFor()
      await press(p, 'Esteban')
      await p.locator('.goals .done').nth(2).waitFor()
      await press(p, 'Carmen', '200 baskets')
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'stone: solved after one minute')
      await slide(p, 'Time', 600)
      ok(await solved(p), `stone ${w}: the long chute doesn’t solve it`)
      await p.close()
      p = await at('longest')
      const hole = (x: string) => p.locator('.holes button', { hasText: x }).click()
      await hole('/8')
      ok(/fits, but a longer label fits too/.test(await p.locator('.verdict-box').innerText()), 'longest: the big sack takes the first letter')
      for (const x of ['/26', '/26']) await hole(x)
      ok(/Lamp 26 is/.test(await p.locator('.verdict-box').innerText()), 'longest: it doesn’t name the lamp that differs')
      for (const x of ['/20', '/8', 'no label', '/20', '/8']) await hole(x)
      await slide(p, 'Length of your label', 31)
      await p.waitForTimeout(900)
      ok(/takes 2 letters/.test(await p.locator('.verdict-box').nth(1).innerText()) && (await p.locator('.goals .done').count()) === 1, 'longest: a label of 31 lamps takes one letter')
      await slide(p, 'Length of your label', 32)
      await press(p, 'hangs there', 'the same /24')
      ok(/helped only in part/.test(await p.locator('.verdict-box').last().innerText()), 'longest: the same label twice says nothing')
      await press(p, 'two /25')
      ok(await solved(p), `longest ${w}: two longer labels don’t solve it`)
      await p.close()
      p = await at('cut')
      const nextOne = async (...who: string[]) => press(p, ...who.map((x) => `Next: ${x}`))
      const five = ['the fisherman, at Maren’s', 'Mrs. Olufsen, at Tadeo’s', 'the teacher, at Maren’s', 'the cyclist, at Tadeo’s', 'the nurse, at Maren’s']
      await press(p, 'Cut the line')
      await nextOne(...five)
      ok(/42 tickets for 40 seats/.test(await p.locator('.verdict-box').innerText()), 'cut: not 42 tickets')
      await press(p, 'Mend the line')
      ok(/The cyclist and the nurse bought last/.test(await p.locator('.verdict-box').innerText()), 'cut: the wrong people get Monday’s boat')
      await press(p, 'Start again with these rules')
      await p.getByRole('group', { name: 'In the storm, Tadeo' }).getByRole('button', { name: 'refuses' }).click()
      await nextOne(...five)
      ok(!(await p.locator('.lab-result').count()) && /Now cut the line first/.test(await p.locator('.verdict-box').innerText()), 'cut: solved without a cut')
      await press(p, 'Start again with these rules', 'Cut the line')
      await nextOne(...five)
      ok(await solved(p), `cut ${w}: one side that refuses doesn’t solve it`)
      ok(/Mrs\. Olufsen and the cyclist/.test(await p.locator('.verdict-box').innerText()), 'cut: it doesn’t say who was sent away')
      await press(p, 'Start again with these rules')
      ok(await p.getByRole('button', { name: 'Mend the line' }).count() === 1, 'cut: a new round mends the line by itself')
      await p.close()
      p = await at('leader')
      const ticks = () => p.locator('.goals .done').count()
      if (w < 700) {
        await p.locator('.machines').evaluate((e) => scrollTo(0, e.getBoundingClientRect().top + scrollY - 100))
        ok(await p.evaluate(() => [...document.querySelectorAll('.machine')].at(-1)!.getBoundingClientRect().bottom <= document.querySelector('.post-bar')!.getBoundingClientRect().top), 'leader: not all five machines fit above the bar on a phone')
      }
      await press(p, 'Cut off S1', 'S3: ask for votes')
      ok(/S3 to S2:[^]*lead term 8/.test(await p.locator('.post-next').innerText()), 'leader: the first message isn’t a question for S2')
      await press(p, 'Next message')
      ok(/S2 votes for S3/.test(await p.locator('.vote-log').innerText()), 'leader: S2 doesn’t vote')
      await press(p, 'Let it run')
      await p.getByRole('button', { name: 'Stop', exact: true }).waitFor()
      await p.waitForTimeout(1600)
      await press(p, 'Stop')
      ok(!/S2 votes/.test(await p.locator('.vote-log li').first().innerText()), 'leader: nothing runs')
      await press(p, 'To the end')
      ok((await ticks()) === 1 && (await p.locator('.crown').count()) === 2, `leader ${w}: not two leaders`)
      ok(await p.evaluate(() => document.activeElement?.textContent === 'To the end'), `leader ${w}: “To the end” loses the keyboard’s focus when it has nothing left to do`)
      await press(p, 'Send an order to S3', 'To the end', 'Send an order to S1')
      ok((await ticks()) === 2, 'leader: the two orders don’t show who can confirm')
      await press(p, 'Connect S1', 'To the end')
      ok((await ticks()) === 3 && /Lost\. Nobody was told yes/.test(await p.locator('.vote-orders').innerText()), 'leader: the order without a confirmation isn’t lost')
      await press(p, 'Cut off S5', 'Send an order to S3', 'To the end', 'Connect S5', 'S5: ask for votes', 'To the end')
      ok(await solved(p), `leader ${w}: nobody refuses S5`)
      await press(p, 'Anybody who asks', 'Cut off S5', 'Send an order to S1', 'To the end', 'Connect S5', 'S5: ask for votes', 'To the end')
      ok(/A confirmed order is gone/.test(await p.locator('.lab-says').innerText()), 'leader: without the rule nothing is lost')
      await p.close()
      p = await at('late')
      const step = async (k: number) => p.waitForFunction((x) => document.querySelectorAll('.goals .done').length === x, k).then(() => true, () => false)
      await slide(p, 'A stands still for', 10)
      ok(await step(1), `late ${w}: a pause of 10 s doesn’t destroy the file`)
      ok(/Order 119 has no invoice/.test(await p.locator('.verdict-box').innerText()), 'late: no verdict')
      await slide(p, 'A lock runs out after', 30)
      ok(await step(2), 'late: a longer lock doesn’t help')
      await slide(p, 'A stands still for', 60)
      ok(await step(3), 'late: a longer pause does no harm')
      await press(p, 'compares numbers')
      ok(await solved(p), `late ${w}: the number doesn’t solve it`)
      ok(/seen 34 and refused/.test(await p.locator('.verdict-box').innerText()), 'late: nothing is refused')
      await p.close()
      // The longest pause is longer than the longest lock: the lab has to say so, and a shorter pause has to count
      p = await at('late')
      await slide(p, 'A stands still for', 90)
      ok(await step(1), 'late: a pause of 90 s doesn’t destroy the file')
      await slide(p, 'A lock runs out after', 60)
      ok(/Take a pause under 59 s/.test(await p.locator('.verdict-box').innerText()), 'late: no way out when no lock outlasts the pause')
      await slide(p, 'A stands still for', 40)
      ok(await step(2), `late ${w}: stuck after the longest pause`)
      await p.close()
      p = await at('quorum')
      await slide(p, 'Ulla asks (R)', 1)
      ok(await step(1), `quorum ${w}: 2 + 1 of 3 misses nothing`)
      ok(/1 of 3 ways/.test(await p.locator('.verdict-box').innerText()), 'quorum: not 1 of 3')
      await slide(p, 'Ulla asks (R)', 2)
      ok(await step(2), 'quorum: 2 + 2 of 3 still misses')
      ok(/157 minutes/.test(await p.locator('.lab-facts').innerText()), 'quorum: not the 157 minutes of the page')
      for (const m of 'AB') await p.getByRole('button', { name: new RegExp(`^Machine ${m},`) }).click()
      ok(await solved(p), `quorum ${w}: two dead machines don’t solve it`)
      ok(/nobody takes it back/.test(await p.locator('.verdict-box').innerText()) && await p.getByRole('button', { name: /^Machine C, says 18:00/ }).count() === 1, 'quorum: a write with too few answers leaves no trace')
      await p.close()
      p = await at('policy')
      await p.getByRole('switch', { name: /AWSRevokeOlderSessions/ }).click()
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'policy: stopping both counts as solved')
      await p.getByRole('switch', { name: /AWSRevokeOlderSessions/ }).click()
      await p.getByRole('switch', { name: /OnlyOurEndpoint/ }).click()
      ok(await solved(p), `policy ${w}: the private door doesn’t solve it`)
      await p.close()
      p = await at('packet')
      for (let i = 0; i < 5; i++) await press(p, 'One step')
      ok(/Both are right/.test(await p.locator('.verdict-box').innerText()), 'packet: the answer isn’t lost')
      await press(p, '32768 to 60999')
      await p.waitForTimeout(900)
      ok(!(await p.locator('.lab-result').count()), 'packet: solved although Windows hears nothing')
      await press(p, '1024 to 65535')
      ok(await solved(p), `packet ${w}: the wide line doesn’t solve it`)
      await p.close()
    }
  },
}
/** A part that fails says so in its place, and the page around it stays. `?break=` forces the failure. */
tests.broken = async () => {
  for (const [part, path, w] of [['lab', '/subjects/system-design/labs/race', 1440], ['lab', '/subjects/system-design', 390], ['player', CA, 1440], ['quiz', CA, 390], ['search', '/subjects/cloud', 1440]] as const) {
    const p = await browser.newPage({ viewport: { width: w, height: 900 } })
    await p.goto(`${site.url}${path}?break=${part}${part === 'player' ? '#rr-10' : part === 'quiz' ? '#check' : ''}`, { waitUntil: 'networkidle' })
    if (part === 'search') await p.keyboard.press('/')
    const note = p.locator('.guard').first()
    await note.waitFor({ state: 'visible' })
    ok(/stopped working/.test(await note.innerText()), `broken ${part}: no sentence`)
    ok(await p.locator('main h1').isVisible() && (await p.locator('main').innerText()).length > 200, `broken ${part}: the page is gone`)
    if (part === 'search') { await p.locator('.guard button').click(); ok(!(await p.locator('.guard').count()), 'broken search: the note stays') }
    if (part === 'player') ok(await p.locator('#rr-11').count() > 0 && await p.locator('.lab').count() > 0, 'broken player: topics or labs are gone')
    await p.close()
  }
}
for (const [name, run] of Object.entries(tests)) {
  if (only && only !== name) continue
  const t = performance.now()
  await run().catch((e: Error) => problems.push(`${name}: ${e.message.split('\n').slice(0, 4).join(' ')}`))
  console.log(`${name}: ${((performance.now() - t) / 1000).toFixed(1)} s`)
}
await browser.close(); site.close()
const unique = [...new Set(problems)]
console.log(`${checks} checks, ${unique.length ? `${unique.length} problems` : 'no problem'}`)
if (unique.length) { console.error(unique.slice(0, 80).join('\n')); process.exit(1) }
