import { useEffect, useRef, useState } from 'react'
import { closeOverlays, togglePanel, useFrame } from './app'
import { LABS } from './labs/registry'
import { areaText } from './areas'
import { AREAS, area, DEPTHS, subjectAt, url } from './site'
import { getSaved, save, useSaved } from './store'
import type { Depth } from './types'
import { DepthMark, Icon } from './ui'

const areaOf = (page: { kind: string; area?: string }) => ('area' in page && page.area ? area(page.area) : null)

export function TopBar({ busy }: { busy: boolean }) {
  const { page, openSearch } = useFrame()
  const menu = useRef<HTMLDetailsElement>(null)
  const a = areaOf(page)
  const theme = () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'
    document.documentElement.dataset.theme = next
    save({ theme: next })
  }
  useEffect(() => { menu.current!.open = false }, [page])
  useEffect(() => {
    const away = (e: Event) => { if (!menu.current!.contains(e.target as Node)) menu.current!.open = false }
    const esc = (e: KeyboardEvent) => { if (e.key === 'Escape' && menu.current!.open) { menu.current!.open = false; menu.current!.querySelector('summary')!.focus() } }
    addEventListener('pointerdown', away); addEventListener('keydown', esc)
    return () => { removeEventListener('pointerdown', away); removeEventListener('keydown', esc) }
  }, [])
  return (
    <header className="topbar">
      <a className="brand" href={url('')}><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v4H3zM5 10h14v4H5zM7 15h10v4H7z" /></svg><span>Engineering Archive</span></a>
      <details className="menu" ref={menu}>
        <summary><span className="menu-name">{a?.name ?? 'Subjects'}</span> <Icon name="down" size={12} /></summary>
        <ul>
          {AREAS.map((x) => <li key={x.slug}><a href={url(`subjects/${x.slug}`)} aria-current={a?.slug === x.slug ? 'true' : undefined}><b>{x.name}{areaText(x.slug).fresh && <> <span className="badge">New</span></>}</b><span>{x.groups.reduce((n, g) => n + g.subjects.length, 0)} subjects in {x.groups.length} chapters</span></a></li>)}
          <li><a href={url('about')}><b>About the archive</b><span>What the three depths mean, licenses and photo credits</span></a></li>
        </ul>
      </details>
      <button type="button" className="search-open" onClick={openSearch} aria-label="Search" aria-keyshortcuts="/ Meta+K Control+K"><Icon name="search" /><span>Search subjects and topics</span><kbd>/</kbd></button>
      <button type="button" className="top-button theme" onClick={theme} aria-label="Change between light and dark"><Icon name="moon" /><Icon name="sun" /><span className="theme-word" /></button>
      <a className="top-button about-link" href={url('about')}>About</a>
      {busy && <div className="loading" role="progressbar" aria-label="The page is loading" />}
    </header>
  )
}

export function Crumbs() {
  const { page } = useFrame()
  const a = areaOf(page)
  const items: { title: string; path: string }[] = []
  if (a) items.push({ title: a.name, path: `subjects/${a.slug}` })
  if (page.kind === 'lab') items.push({ title: 'Labs', path: `subjects/${page.area}/labs` })
  if (page.kind === 'subject') items.push({ title: page.group, path: `subjects/${page.area}#chapter-${chapterId(page.group)}` })
  return (
    <div className="crumbs">
      <button type="button" className="round toggle nav-toggle" onClick={() => togglePanel('nav')} aria-label="Open or close the navigation"><Icon name="menu" /></button>
      <nav aria-label="Where you are"><ol>
        {page.kind !== 'home' && <li><a href={url('')}>Subjects</a></li>}
        {items.filter((i) => i.path !== page.path).map((i) => <li key={i.path}><a href={url(i.path)}>{i.title}</a></li>)}
        <li aria-current="page">{page.kind === 'home' ? 'Subjects' : page.title}</li>
      </ol></nav>
      <button type="button" className="round toggle panel-toggle" onClick={() => togglePanel('panel')} aria-label="Open or close the info panel"><Icon name="info" /></button>
    </div>
  )
}
export const chapterId = (name: string) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-')

export function Nav() {
  const { page } = useFrame()
  const saved = useSaved()
  const a = areaOf(page)
  const [open, setOpen] = useState<Record<string, boolean>>({})
  const box = useRef<HTMLElement>(null)
  useEffect(() => {
    // The current subject is always in sight in the list
    const el = box.current!.querySelector<HTMLElement>('[aria-current=page]')
    if (el && (el.offsetTop < box.current!.scrollTop || el.offsetTop > box.current!.scrollTop + box.current!.clientHeight - 60)) box.current!.scrollTop = el.offsetTop - 200
  }, [page])
  const here = (path: string) => (page.path === path ? ('page' as const) : undefined)
  return (
    <>
      <div className="veil nav-veil" onClick={closeOverlays} />
      <nav className="nav" aria-label="Contents" ref={box}>
        <div className="nav-head"><a href={url(a ? `subjects/${a.slug}` : '')}>{a?.name ?? 'Engineering Archive'}</a><button type="button" className="round" onClick={() => togglePanel('nav', false)} aria-label="Close the navigation"><Icon name="left" /></button></div>
        {!a && <ul className="nav-list">{AREAS.map((x) => <li key={x.slug}><a href={url(`subjects/${x.slug}`)}><span>{x.name}{areaText(x.slug).fresh && <> <span className="badge">New</span></>}</span></a></li>)}<li><a href={url('about')} aria-current={here('about')}>About the archive</a></li></ul>}
        {a && <>
          <ul className="nav-list">
            <li><a href={url(`subjects/${a.slug}`)} aria-current={here(`subjects/${a.slug}`)}>Overview</a></li>
            <li><a href={url(`subjects/${a.slug}/labs`)} aria-current={here(`subjects/${a.slug}/labs`)}>Labs <span className="count">{LABS.filter((l) => l.area === a.slug).length}</span></a></li>
          </ul>
          <hr />
          {a.groups.map((g, i) => {
            const mine = page.kind === 'subject' && page.group === g.name
            const isOpen = open[g.name] ?? mine
            const ready = g.subjects.filter((s) => s.depth === 'deep').length
            return (
              <div key={g.name}>
                {g.section !== a.groups[i - 1]?.section && <p className="nav-section">{g.section}</p>}
                <button type="button" className="nav-chapter" aria-expanded={isOpen} onClick={() => setOpen({ ...open, [g.name]: !isOpen })}>
                  <Icon name="right" size={12} /><span className="num">{String(i + 1).padStart(2, '0')}</span><span>{g.name}</span><span className="count" title={`${ready} of ${g.subjects.length} are learning paths`}>{ready > 0 && <b>{ready}</b>}{ready > 0 && ' / '}{g.subjects.length}</span>
                </button>
                {isOpen && <ul className="nav-list in">{g.subjects.map((s) => {
                  const path = `subjects/${a.slug}/${s.path}`
                  const all = s.depth === 'deep' && s.topics > 0 && (saved.read[path]?.length ?? 0) >= s.topics
                  return <li key={s.path}><a href={url(path)} aria-current={here(path)} className={`d-${s.depth}`}><span>{s.title}</span>{all ? <span className="read-mark">read</span> : <DepthMark depth={s.depth} word={false} />}</a></li>
                })}</ul>}
              </div>
            )
          })}
        </>}
      </nav>
    </>
  )
}

export function InfoPanel() {
  const { page, topic, source, setSource } = useFrame()
  const saved = useSaved()
  const [tab, setTab] = useState<'page' | 'source'>('page')
  useEffect(() => { setTab(source ? 'source' : 'page') }, [source])
  const read = saved.read[page.path] ?? []
  return (
    <>
      <div className="veil panel-veil" onClick={closeOverlays} />
      <aside className="panel" aria-label="Info">
        <div className="panel-head">
          {source ? <div className="mini-tabs"><button type="button" aria-pressed={tab === 'page'} onClick={() => setTab('page')}>On this page</button><button type="button" aria-pressed={tab === 'source'} onClick={() => setTab('source')}>Source {source.number}</button></div>
            : <h2>{page.kind === 'subject' ? 'On this page' : 'Info'}</h2>}
          <button type="button" className="round" onClick={() => { togglePanel('panel', false); setSource(null) }} aria-label="Close the info panel"><Icon name="right" /></button>
        </div>
        {source && tab === 'source' ? <SourceText /> : page.kind === 'subject' ? (
          <div className="toc">
            {page.levels.map((l) => (
              <div key={l.id}>
                {l.tab && <a className="toc-level" href={`#${l.id}`}>{l.tab}{l.minutes && <span> {l.minutes} min</span>}</a>}
                <ul>{l.sections.map((s) => <li key={s.id}><a href={`#${s.id}`} aria-current={topic === s.id ? 'true' : undefined}>{s.title}{read.includes(s.id) && <span className="read-mark">read</span>}</a></li>)}</ul>
              </div>
            ))}
            {page.depth === 'plan' && page.groups.map((g) => <div key={g.name}><p className="toc-level">{g.name}</p><ul>{g.topics!.map((t) => <li key={t.code}><a href={`#${t.code.toLowerCase()}`}>{t.title}</a></li>)}</ul></div>)}
            {page.quiz.length > 0 && <a className="toc-level" href="#check">Check yourself</a>}
          </div>
        ) : <DepthHelp />}
      </aside>
    </>
  )
}

export const DepthHelp = () => (
  <div className="depth-help"><h3>How far a page is</h3>
    <dl>{(['deep', 'base', 'plan'] as Depth[]).map((d) => <div key={d}><dt><DepthMark depth={d} /></dt><dd>{DEPTHS[d].means}</dd></div>)}</dl>
    <h3>Keys</h3><dl><div><dt><kbd>/</kbd> or <kbd>⌘ K</kbd></dt><dd>Search</dd></div><div><dt><kbd>Esc</kbd></dt><dd>Close what is open</dd></div></dl>
  </div>
)

function SourceText() {
  const { source } = useFrame()
  return <div className="source"><div dangerouslySetInnerHTML={{ __html: source!.html }} />
    <p className="note"><code>read</code>: the source was opened, and the fact is in its text. <code>seen</code>: only an excerpt was read. <code>lit</code>: known literature.</p></div>
}

/** The panel at the bottom: details of a row, and on a phone the source of a number. */
export function SplitPanel() {
  const { split, setSplit, source, setSource } = useFrame()
  const [phone, setPhone] = useState(false)
  useEffect(() => { const m = matchMedia('(max-width: 719px)'); const f = () => setPhone(m.matches); f(); m.addEventListener('change', f); return () => m.removeEventListener('change', f) }, [])
  const box = useRef<HTMLElement>(null)
  const show = split ?? (phone && source ? { title: `Source ${source.number}`, body: <SourceText /> } : null)
  useEffect(() => { if (show) box.current?.focus({ preventScroll: true }) }, [show?.title])
  if (!show) return null
  return (
    <aside className="split" aria-label={show.title} tabIndex={-1} ref={box}>
      <div className="split-head"><h2>{show.title}</h2><button type="button" className="round" aria-label="Close the details" onClick={() => { setSplit(null); setSource(null) }}><Icon name="close" /></button></div>
      <div className="split-body">{show.body}</div>
    </aside>
  )
}

/** Where a click on "Continue" leads: the last topic, or the first finished page of the reading path. */
export const continueAt = () => { const l = getSaved().last; return l && subjectAt(l.path) ? l : null }
