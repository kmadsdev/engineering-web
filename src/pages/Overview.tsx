import { useEffect, useMemo, useState } from 'react'
import { useFrame } from '../app'
import { chapterId } from '../frame'
import { LabFrame } from '../labs/LabFrame'
import { LABS } from '../labs/registry'
import { area, DEPTHS, plural, subjectsOf, url } from '../site'
import { loadIndex } from '../search'
import { useSaved } from '../store'
import type { Depth, OverviewPage, SubjectRef } from '../types'
import { Container, DepthMark, Icon, Progress } from '../ui'

export const SAY: Record<string, { big: string; line: string; hero: string }> = {
  'system-design': { big: 'Say how many machines an app needs, where it breaks first, and what to do about it.', line: 'How to plan a system before you build it: numbers, trade-offs, caches, and complete designs.', hero: 'request-path' },
  cloud: { big: 'Know what you rent, what it costs, and what still works when a building goes dark.', line: 'What is behind a rented server: buildings, private networks, permissions and the bill.', hero: 'zones' },
}
const RANK: Record<Depth, number> = { deep: 0, base: 1, plan: 2 }

export function Overview({ page }: { page: OverviewPage }) {
  const a = area(page.area)
  const all = subjectsOf(a)
  const saved = useSaved()
  const deep = all.filter((s) => s.depth === 'deep')
  const total = deep.reduce((n, s) => n + s.topics, 0)
  const read = deep.reduce((n, s) => n + Math.min(s.topics, saved.read[`subjects/${a.slug}/${s.path}`]?.length ?? 0), 0)
  const last = saved.last?.path.startsWith(`subjects/${a.slug}/`) ? saved.last : null
  const first = page.start.map((s) => all.find((x) => x.path === s.path)).find((s) => s?.depth === 'deep')!
  const labs = LABS.filter((l) => l.area === a.slug)
  const say = SAY[a.slug]
  const { target } = useFrame()
  useEffect(() => { if (target.id) document.getElementById(target.id)?.scrollIntoView() }, [target])
  const count = (d: Depth) => all.filter((s) => s.depth === d).length
  return (
    <div className="overview">
      <header className="hero">
        <p className="eyebrow">{a.name}</p>
        <h1 tabIndex={-1}>{say.big}</h1>
        <div className="hero-row">
          {last ? <a className="button primary" href={url(last.path) + (last.topic ? `#${last.topic}` : '')}>Continue with {last.title}</a> : <a className="button primary" href={url(`subjects/${a.slug}/${first.path}`)}>Start with {first.title}</a>}
          <a className="button" href="#chapters">All {a.groups.length} chapters</a>
          <span className="note">{last ? (last.topicTitle ? `You stopped at “${last.topicTitle}”.` : 'You opened it last.') : 'No knowledge needed.'}</span>
        </div>
      </header>
      <Container title="Where this subject stands" className="stands">
        <dl className="kv">
          <div><dt>Learning paths</dt><dd className="big"><a href="#subjects">{count('deep')}</a></dd></div>
          {count('base') > 0 && <div><dt>Pages with facts</dt><dd className="big">{count('base')}</dd></div>}
          <div><dt>Outlines</dt><dd className="big">{count('plan')}</dd></div>
          <div><dt>Labs</dt><dd className="big"><a href={url(`subjects/${a.slug}/labs`)}>{labs.length}</a></dd></div>
          <div className="wide"><dt>Your progress</dt><dd>{read ? <Progress value={read} max={total} label={`You have read ${read} of ${total} topics on finished pages`} /> : <span className="note">The finished pages have {total} topics. Mark one as read, and this browser counts it here.</span>}</dd></div>
        </dl>
      </Container>
      <LabFrame lab={labs.find((l) => l.id === say.hero)!} />
      <StartMap page={page} />
      {labs.length > 1 && <LabCards slug={a.slug} skip={say.hero} />}
      <h2 className="section-title" id="chapters">Chapters <span className="counter">({a.groups.length})</span></h2>
      <div className="cards three">
        {a.groups.map((g, i) => {
          const ready = g.subjects.filter((s) => s.depth === 'deep')
          return (
            <details key={g.name} className="chapter" id={`chapter-${chapterId(g.name)}`}>
              <summary><span className="num">{String(i + 1).padStart(2, '0')}</span><span className="chapter-name"><b>{g.name}</b><span className="note">{plural(g.subjects.length, 'subject')}{ready.length > 0 && <span className="s-ok">, {ready.length} finished</span>}</span></span><Icon name="down" size={14} /></summary>
              <ul>{[...g.subjects].sort((x, y) => RANK[x.depth] - RANK[y.depth]).map((s) => <li key={s.path}><a href={url(`subjects/${a.slug}/${s.path}`)}>{s.title}</a><DepthMark depth={s.depth} word={false} /></li>)}</ul>
            </details>
          )
        })}
      </div>
      {page.cases.length > 0 && <Container title="What broke in real life" count={page.cases.length} note="Real outages and repairs, told on the finished pages." flush>
        <Cases page={page} />
      </Container>}
      <SubjectTable page={page} all={all} />
    </div>
  )
}

function Cases({ page }: { page: OverviewPage }) {
  const [more, setMore] = useState(false)
  const list = more ? page.cases : page.cases.slice(0, 8)
  return <><ul className="cases">{list.map((c) => <li key={c.href}><a href={c.href}>{c.title}</a><span>{c.answers}</span><span className="note">{c.subject}</span></li>)}</ul>
    {page.cases.length > list.length && <p className="more"><button type="button" className="button" onClick={() => setMore(true)}>Show all {page.cases.length}</button></p>}</>
}

/** The reading path as a map: columns from left to right, a line goes from what a page needs to the page. */
function StartMap({ page }: { page: OverviewPage }) {
  const a = area(page.area)
  const all = subjectsOf(a)
  const rank = page.start.map(() => 0)
  for (let k = 0; k < page.start.length; k++) page.start.forEach((s, i) => { for (const n of s.needs) rank[i] = Math.max(rank[i], rank[n] + 1) })
  const cols = Math.max(...rank) + 1
  const columns = Array.from({ length: cols }, (_, c) => page.start.map((_, i) => i).filter((i) => rank[i] === c))
  // A page stands next to what it needs, if that place is free
  const row: number[] = []
  columns.forEach((col, c) => { const used = new Set<number>(); for (const i of col) { let r = c ? row[page.start[i].needs.find((n) => rank[n] === c - 1) ?? page.start[i].needs[0]] : used.size; while (used.has(r)) r++; used.add(r); row[i] = r } })
  const rows = Math.max(...row) + 1
  const x = (i: number, end: boolean) => ((rank[i] + (end ? 0.86 : 0)) / cols) * 100
  const y = (i: number) => ((row[i] + 0.5) / rows) * 100
  return (
    <Container id="start" title="Start here" count={page.start.length} note="The pages that most others stand on, in the order to read them. A line leads from a page to the pages that build on it.">
      <div className="map" style={{ '--cols': cols, '--rows': rows } as React.CSSProperties}>
        <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{page.start.flatMap((s, i) => s.needs.map((n) => { const [x0, x1, y0, y1] = [x(n, true), x(i, false), y(n), y(i)], m = (x0 + x1) / 2; return <path key={`${n}-${i}`} d={`M${x0} ${y0}C${m} ${y0} ${m} ${y1} ${x1} ${y1}`} /> }))}</svg>
        <ol>{page.start.map((s, i) => {
          const r = all.find((v) => v.path === s.path)
          return r && <li key={s.path} style={{ gridColumn: rank[i] + 1, gridRow: row[i] + 1 }}><a className={`map-node d-${r.depth}`} href={url(`subjects/${a.slug}/${s.path}`)} title={s.question}>
            <span className="num">{i + 1}</span><span><b>{r.title}</b><span className="map-facts"><DepthMark depth={r.depth} />{r.minutes && <span className="note">{r.minutes} min</span>}</span></span></a></li>
        })}</ol>
      </div>
    </Container>
  )
}

export function LabCards({ slug, skip }: { slug: string; skip?: string }) {
  const done = useSaved().labs
  return (
    <section aria-labelledby="labs-title"><h2 className="section-title" id="labs-title">{skip ? 'More labs' : 'All labs'}</h2>
      <div className="cards three">{LABS.filter((l) => l.area === slug && l.id !== skip).map((l) => (
        <a key={l.id} className="lab-card" href={url(`subjects/${slug}/labs/${l.id}`)}><b>{l.title}</b><span>{l.task}</span><span className="note">{l.about}</span><span className={`status ${done.includes(l.id) ? 's-ok' : 's-off'}`}><Icon name={done.includes(l.id) ? 'check' : 'plan'} />{done.includes(l.id) ? 'Done' : 'Not done yet'}</span></a>
      ))}</div></section>
  )
}

type Sort = 'depth' | 'title' | 'code' | 'chapter'
function SubjectTable({ page, all }: { page: OverviewPage; all: SubjectRef[] }) {
  const a = area(page.area)
  const { setSplit, split } = useFrame()
  const [text, setText] = useState('')
  const [depth, setDepth] = useState<Depth | ''>('')
  const [sort, setSort] = useState<{ by: Sort; down: boolean }>({ by: 'depth', down: false })
  const [size, setSize] = useState(20)
  const chapter = useMemo(() => new Map(a.groups.flatMap((g) => g.subjects.map((s) => [s.path, g.name]))), [a])
  const words = text.toLowerCase().split(/\s+/).filter(Boolean)
  const rows = all.filter((s) => (!depth || s.depth === depth) && words.every((w) => `${s.title} ${s.code} ${chapter.get(s.path)} ${page.questions[s.path]}`.toLowerCase().includes(w)))
  const num = (s: SubjectRef) => Number(s.code.split('.')[1])
  const by: Record<Sort, (x: SubjectRef, y: SubjectRef) => number> = {
    depth: (x, y) => RANK[x.depth] - RANK[y.depth] || num(x) - num(y), title: (x, y) => x.title.localeCompare(y.title), code: (x, y) => num(x) - num(y), chapter: (x, y) => num(x) - num(y),
  }
  rows.sort((x, y) => by[sort.by](x, y) * (sort.down ? -1 : 1))
  const Head = ({ k, children }: { k: Sort; children: string }) => (
    <th aria-sort={sort.by === k ? (sort.down ? 'descending' : 'ascending') : undefined}><button type="button" onClick={() => setSort({ by: k, down: sort.by === k && !sort.down })}>{children}<svg width="9" height="9" viewBox="0 0 8 8" aria-hidden="true"><path d={sort.by === k && !sort.down ? 'M4 1 7.5 7H.500z' : 'M.5 1h7L4 7z'} /></svg></button></th>
  )
  const details = (s: SubjectRef) => void loadIndex().then((index) => {
    const path = `subjects/${a.slug}/${s.path}`
    const topics = index.find((x) => x.path === path)?.topics ?? []
    setSplit({ title: s.title, body: <><p>{page.questions[s.path]}.</p><p className="facts"><DepthMark depth={s.depth} />{s.minutes && <span>about {s.minutes} minutes</span>}<a href={url(path)}>Open the page</a></p>
      <h3 className="mini">{s.depth === 'plan' ? 'What it will cover' : 'Topics'} ({topics.length})</h3><ul className="split-topics">{topics.map((t) => <li key={t.id}><a href={url(`${path}#${t.id}`)}>{t.title}</a><span>{t.answers}</span></li>)}</ul></> })
  })
  return (
    <Container id="subjects" title="All subjects" count={rows.length} flush actions={<div className="segments" role="group" aria-label="Show only">{(['', 'deep', 'base', 'plan'] as const).map((d) => <button key={d} type="button" aria-pressed={depth === d} onClick={() => setDepth(d)}>{d ? DEPTHS[d].word : 'All'}</button>)}</div>}>
      <div className="filter"><Icon name="search" /><input type="search" value={text} onChange={(e) => setText(e.target.value)} placeholder="Find subjects" aria-label="Find subjects" /></div>
      <div className="table-frame" role="region" tabIndex={0} aria-label="All subjects"><table className="grid">
        <thead><tr><Head k="code">Code</Head><Head k="title">Subject</Head><th className="q">What it answers</th><Head k="chapter">Chapter</Head><Head k="depth">Depth</Head><th><span className="vh">Details</span></th></tr></thead>
        <tbody>{rows.slice(0, size).map((s) => <tr key={s.path} data-selected={split?.title === s.title ? '' : undefined}><td><code>{s.code}</code></td><td><a href={url(`subjects/${a.slug}/${s.path}`)}>{s.title}</a></td><td className="q">{page.questions[s.path]}</td><td>{chapter.get(s.path)}</td><td><DepthMark depth={s.depth} /></td><td><button type="button" className="button small" onClick={() => details(s)} aria-label={`Topics of ${s.title}`}>Topics</button></td></tr>)}</tbody>
      </table></div>
      {rows.length === 0 && <p className="empty">Nothing found. <button type="button" className="button" onClick={() => { setText(''); setDepth('') }}>Clear the filter</button></p>}
      {rows.length > size && <p className="more"><button type="button" className="button" onClick={() => setSize(1000)}>Show all {rows.length}</button></p>}
    </Container>
  )
}
