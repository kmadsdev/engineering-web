import { memo, useEffect, useLayoutEffect, useRef, useState } from 'react'
import { markWide } from '../enhance'
import { useFrame } from '../app'
import { LabFrame } from '../labs/LabFrame'
import { labsAt } from '../labs/registry'
import { MotionPlayer } from '../motion'
import { Quiz } from '../quiz'
import { BASE, plural, subjectAt, url } from '../site'
import { getSaved, save, toggleRead, useSaved } from '../store'
import type { Block, LinkRef, Program, Section, SubjectPage } from '../types'
import { Container, DepthMark, Flash, Guard, Icon } from '../ui'

const useIsoLayout = typeof window === 'undefined' ? useEffect : useLayoutEffect

/** Text of the archive. In the first page that opens, its HTML is only in the document and not in the data: React leaves it as it is. */
const Raw = memo(({ html, n }: { html: string; n: number }) =>
  <div className="prose" data-raw={n} suppressHydrationWarning dangerouslySetInnerHTML={{ __html: html }} />)

const Blocks = ({ blocks, numbers }: { blocks: Block[]; numbers: Map<Block, number> }) =>
  <>{blocks.map((b, i) => (b.t === 'html' ? <Raw key={i} html={b.html} n={numbers.get(b)!} /> : <Guard key={b.src} part="player" name="This slow motion"><MotionPlayer motion={b} /></Guard>))}</>

function numbersOf(page: SubjectPage) {
  const map = new Map<Block, number>()
  const add = (bs: Block[]) => { for (const b of bs) if (b.t === 'html') map.set(b, map.size) }
  add(page.intro)
  for (const l of page.levels) { add(l.intro); for (const s of l.sections) add(s.blocks) }
  return map
}

const Refs = ({ label, refs }: { label: string; refs: LinkRef[] }) => refs.length === 0 ? null : (
  <div className="refs"><h2>{label}</h2><ul>{refs.map((r) => {
    const s = r.href ? subjectAt(r.href.slice(BASE.length + 1)) : null
    return <li key={r.title}>{r.href ? <a href={r.href}>{r.title}</a> : <span>{r.title}</span>} {s ? <DepthMark depth={s.depth} /> : <span className="status s-off">not on the site yet</span>}</li>
  })}</ul></div>
)

export function Subject({ page }: { page: SubjectPage }) {
  const { target, setTopic } = useFrame()
  const saved = useSaved()
  const read = saved.read[page.path] ?? []
  const [active, setActive] = useState(0)
  const numbers = numbersOf(page)
  const tabs = page.levels.length > 1
  const check = page.quiz.length > 0
  const count = page.levels.length + (check ? 1 : 0)
  const topics = page.levels.flatMap((l) => l.sections).filter((s) => s.code)
  const panels = useRef<HTMLDivElement>(null)
  const tablist = useRef<HTMLDivElement>(null)
  const goal = useRef('')

  // A link to a topic opens its level first, and then goes there
  useIsoLayout(() => {
    if (!target.n) return
    if (!target.id) { return }
    const level = page.levels.findIndex((l) => l.id === target.id)
    const el = document.getElementById(target.id)
    const panel = el?.closest<HTMLElement>('[data-level]')
    goal.current = target.id
    const next = target.id === 'check' && check ? count - 1 : level >= 0 ? level : panel ? Number(panel.dataset.level) : active
    if (next !== active) setActive(next); else land()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [target])
  const land = () => {
    const id = goal.current
    const el = id && document.getElementById(id)
    // Its level may not be open yet: then the next round goes there
    const level = el && el.closest<HTMLElement>('[data-level]')
    if (!el || (level && Number(level.dataset.level) !== active)) return
    goal.current = ''
    for (let d = el.closest('details'); d; d = d.parentElement!.closest('details')) d.open = true
    el.scrollIntoView({ block: 'start' })
    // The keyboard goes on from the topic, as after a link inside of a page. Not while the search is still open.
    if (!document.querySelector('dialog[open]')) { if (!el.hasAttribute('tabindex')) el.tabIndex = -1; el.focus({ preventScroll: true }) }
    if (el.matches('section, tr, details')) { el.classList.remove('found'); void el.offsetWidth; el.classList.add('found') }
  }
  useIsoLayout(() => {
    panels.current?.querySelectorAll<HTMLElement>('[data-level]').forEach((p) => {
      if (Number(p.dataset.level) === active) p.removeAttribute('hidden'); else p.setAttribute('hidden', 'until-found')
    })
    // Before the page goes to a topic, because each line below a wide table moves what follows
    markWide(panels.current!)
    // On a phone the row of levels is wider than the window
    const tab = tablist.current?.children[active] as HTMLElement | undefined
    if (tab) tablist.current!.scrollLeft = tab.offsetLeft - (tablist.current!.clientWidth - tab.offsetWidth) / 2
    land()
  }, [active, page])

  useEffect(() => {
    const size = new ResizeObserver(([e]) => markWide(e.target as HTMLElement))
    size.observe(panels.current!)
    return () => size.disconnect()
  }, [page])
  useEffect(() => {
    const box = panels.current!
    // The browser's own search opens the level in which it finds something
    const found = (e: Event) => { const p = (e.target as Element).closest<HTMLElement>('[data-level]'); if (p) setActive(Number(p.dataset.level)) }
    box.addEventListener('beforematch', found)
    // Which topic is being read: for the list on the right, and for "continue" tomorrow
    const spy = new IntersectionObserver((es) => {
      for (const e of es) if (e.isIntersecting) {
        const id = e.target.id, title = e.target.getAttribute('data-title') ?? ''
        setTopic(id)
        if (page.depth !== 'plan') save({ last: { path: page.path, title: page.title, topic: id, topicTitle: title } })
      }
    }, { rootMargin: '-25% 0px -65% 0px' })
    box.querySelectorAll('section[data-title]').forEach((s) => spy.observe(s))
    return () => { box.removeEventListener('beforematch', found); spy.disconnect() }
  }, [page, setTopic])
  useEffect(() => {
    if (page.depth !== 'plan' && getSaved().last?.path !== page.path) save({ last: { path: page.path, title: page.title, topic: '', topicTitle: '' } })
  }, [page])

  const open = (i: number, focus = false) => {
    setActive(i)
    const top = tablist.current!.getBoundingClientRect().top + scrollY - 98
    if (scrollY > top) window.scrollTo(0, top)
    if (focus) tablist.current!.querySelectorAll<HTMLElement>('[role=tab]')[i].focus()
  }
  const keys = (e: React.KeyboardEvent) => {
    const to = { ArrowRight: active + 1, ArrowLeft: active - 1, Home: 0, End: count - 1 }[e.key]
    if (to === undefined) return
    e.preventDefault()
    open((to + count) % count, true)
  }

  return (
    <article className={`subject is-${page.depth}`}>
      <header className="page-head">
        <h1 tabIndex={-1}>{page.title}</h1>
        <p className="facts"><DepthMark depth={page.depth} /><code>{page.code}</code>{page.depth === 'deep' && page.minutes && <span>about {page.minutes} minutes</span>}
          {topics.length > 0 && <span>{plural(page.depth === 'plan' ? page.groups.reduce((n, g) => n + g.topics!.length, 0) : topics.length, 'topic')}</span>}
          {read.length > 0 && <span className="s-ok">{read.length} read</span>}</p>
      </header>
      {page.depth === 'plan' && <Flash kind="warn"><strong>This is an outline.</strong> It only lists what the subject will cover. Nothing in it has been checked against sources yet.</Flash>}
      {page.depth === 'base' && <Flash kind="info"><strong>This page has the facts.</strong> They have their sources. It isn't a learning path yet: it has no scene at the start and nothing to build.</Flash>}
      <div className="container intro"><div className="container-body">
        <Blocks blocks={page.intro} numbers={numbers} />
        {(page.needs.length > 0 || page.leads.length > 0 || page.needsNote) && <div className="refs-row">
          {page.needs.length > 0 || !page.needsNote ? <Refs label="Needs" refs={page.needs} /> : <div className="refs"><h2>Needs</h2><p dangerouslySetInnerHTML={{ __html: page.needsNote }} /></div>}
          <Refs label="Leads to" refs={page.leads} />
        </div>}
      </div></div>

      {page.depth === 'plan' && page.groups.map((g) => (
        <section key={g.name} className="container plan-group"><header className="container-head"><div><h2>{g.name} <span className="counter">({g.topics!.length})</span></h2></div></header>
          <ul className="plan-topics">{g.topics!.map((t) => <li key={t.code} id={t.code.toLowerCase()}><code>{t.code}</code><div><b>{t.title}</b><span>{t.answers}</span></div></li>)}</ul></section>
      ))}

      {(tabs || check) && <div className="tabs" role="tablist" aria-label="Levels of this page" ref={tablist} onKeyDown={keys}>
        {page.levels.map((l, i) => {
          const ids = l.sections.filter((s) => s.code).map((s) => s.id)
          const all = ids.length > 0 && ids.every((x) => read.includes(x))
          return <button key={l.id} type="button" role="tab" id={`tab-${l.id}`} aria-selected={active === i} aria-controls={l.id} tabIndex={active === i ? 0 : -1} onClick={() => open(i)}>
            {l.number && <span className="tab-n">{l.number}</span>}{l.tab || 'Text'}{all && <span className="tab-read"><Icon name="check" size={14} /><span className="vh">, read</span></span>}</button>
        })}
        {check && <button type="button" role="tab" id="tab-check" aria-selected={active === count - 1} aria-controls="check" tabIndex={active === count - 1 ? 0 : -1} onClick={() => open(count - 1)}>Check yourself</button>}
      </div>}

      <div ref={panels}>
        {page.levels.map((l, i) => (
          <div key={l.id} id={l.id} className="panel-level" data-level={i} data-closed={i ? '' : undefined} suppressHydrationWarning role={tabs ? 'tabpanel' : undefined} aria-labelledby={tabs ? `tab-${l.id}` : undefined}>
            {l.title && <div className="level-head"><h2>{l.title}</h2>
              <p className="note">{[l.audience, l.minutes && `about ${l.minutes} minutes`].filter(Boolean).join(' · ')}</p><Blocks blocks={l.intro} numbers={numbers} /></div>}
            {l.sections.map((s, k) => <Topic key={s.id} page={page} section={s} numbers={numbers} read={read.includes(s.id)} first={s.group !== l.sections[k - 1]?.group ? s.group : ''} />)}
            {page.programs.length > 0 && (tabs ? l.id === 'build-your-own' : i === page.levels.length - 1) && <Programs page={page} />}
            {i + 1 < count && <div className="next"><button type="button" className="button primary" onClick={() => open(i + 1)}>Next: {page.levels[i + 1]?.tab ?? 'Check yourself'} <Icon name="right" /></button></div>}
          </div>
        ))}
        {check && <div id="check" className="panel-level" data-level={count - 1} data-closed="" suppressHydrationWarning role="tabpanel" aria-labelledby="tab-check"><Guard part="quiz" name="The check"><Quiz page={page} /></Guard></div>}
      </div>
    </article>
  )
}

const Topic = ({ page, section: s, numbers, read, first }: { page: SubjectPage; section: Section; numbers: Map<Block, number>; read: boolean; first: string }) => (
  <>
    {first && page.levels.length > 1 && <p className="group-name">{first}{page.groups.find((g) => g.name === first)?.sub && <span> {page.groups.find((g) => g.name === first)!.sub}</span>}</p>}
    <section id={s.id} data-title={s.title} className={`container topic${s.code?.startsWith('RC') ? ' case' : ''}`} aria-labelledby={`${s.id}-title`}>
      <header className="container-head">
        <div><h3 id={`${s.id}-title`} dangerouslySetInnerHTML={{ __html: s.titleHtml }} />{s.answers && <p className="note">{s.answers}</p>}</div>
        <div className="actions">{read && <span className="status s-ok"><Icon name="check" />Read</span>}<a className="code-link" href={`#${s.id}`} aria-label={`Link to ${s.title}`}><Icon name="link" size={14} />{s.code}</a></div>
      </header>
      <div className="container-body"><Blocks blocks={s.blocks} numbers={numbers} /></div>
      {s.code && <footer className="container-foot topic-foot"><button type="button" className="button" aria-pressed={read} onClick={() => toggleRead(page.path, s.id)}><Icon name={read ? 'check' : 'plan'} />{read ? 'Read' : 'Mark as read'}</button></footer>}
    </section>
    {labsAt(page.path, s.id).map((l) => <LabFrame key={l.id} lab={l} level={3} here={`${page.path}#${s.id}`} />)}
  </>
)

function Programs({ page }: { page: SubjectPage }) {
  return (
    <Container id="programs" level={3} title="Programs of this page" count={page.programs.length} note="Read them here, or download them and run them yourself." flush>
      {page.programs.map((p) => <ProgramFile key={p.file} page={page} program={p} />)}
    </Container>
  )
}
function ProgramFile({ page, program: p }: { page: SubjectPage; program: Program }) {
  const [code, setCode] = useState('')
  const id = 'file-' + p.file.toLowerCase().replace(/[^a-z0-9]+/g, '-')
  const load = () => { if (!code) void fetch(url(`code/${page.path.replace('subjects/', '')}/${p.file}.txt`)).then((r) => (r.ok ? r.text() : 'The file did not load. Try again later.')).then(setCode) }
  return (
    <details className="program" id={id} onToggle={(e) => e.currentTarget.open && load()}>
      <summary><Icon name="right" size={12} /><code>{p.file}</code><span className="note">{plural(p.lines, 'line')}{p.about && `. ${p.about}`}</span></summary>
      <div className="code"><div className="code-head"><a href={url(`${page.path}/${p.file}`)} download={p.name}><Icon name="download" size={14} />Download {p.name}</a><button type="button" data-copy>Copy</button></div>
        <pre tabIndex={0}><code dangerouslySetInnerHTML={{ __html: code || 'Loading' }} /></pre></div>
    </details>
  )
}
