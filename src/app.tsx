import { createContext, useCallback, useContext, useEffect, useLayoutEffect, useRef, useState, type ReactNode } from 'react'
import { SITE_TITLE } from './areas'
import { Guard } from './ui'
import { enhance } from './enhance'
import { Crumbs, InfoPanel, Nav, SplitPanel, TopBar } from './frame'
import { About } from './pages/About'
import { Home } from './pages/Home'
import { LabPageView, LabsPageView } from './pages/Labs'
import { Missing } from './pages/Missing'
import { Overview } from './pages/Overview'
import { Subject } from './pages/Subject'
import { loadPage, pathOf } from './router'
import { BASE } from './site'
import { Search } from './search'
import { save } from './store'
import type { PageData } from './types'

export interface Source { number: string; html: string }
interface Frame {
  page: PageData
  /** The topic that was asked for by a link. `n` counts, so that the same link works twice. */
  target: { id: string; n: number }
  topic: string; setTopic(id: string): void
  source: Source | null; setSource(s: Source | null): void
  split: { title: string; body: ReactNode } | null; setSplit(s: Frame['split']): void
  openSearch(): void
}
const Ctx = createContext<Frame>(null!)
export const useFrame = () => useContext(Ctx)
const useIsoLayout = typeof window === 'undefined' ? useEffect : useLayoutEffect
export const wide = (px: number) => matchMedia(`(min-width: ${px}px)`).matches

/** The panels follow the width of the window until the reader decides. The decision stands on <html>, so that it's there before the first paint. */
export function togglePanel(which: 'nav' | 'panel', on?: boolean) {
  const root = document.documentElement
  const px = which === 'nav' ? 1100 : 1320
  const now = getComputedStyle(document.querySelector(`.${which}`)!).display !== 'none'
  const next = (on ?? !now) ? 'open' : 'closed'
  root.dataset[which] = next
  // What's opened over the page on a small screen is not a wish for the next visit
  if (wide(px)) save({ [which]: next })
}
export const closeOverlays = () => {
  for (const [k, px] of [['nav', 1100], ['panel', 1320]] as const) if (!wide(px)) delete document.documentElement.dataset[k]
}

export function App({ initial }: { initial: PageData }) {
  const [page, setPage] = useState(initial)
  const [target, setTarget] = useState({ id: '', n: 0 })
  const [topic, setTopic] = useState('')
  const [source, setSource] = useState<Source | null>(null)
  const [split, setSplit] = useState<Frame['split']>(null)
  const [searching, setSearching] = useState(false)
  const [busy, setBusy] = useState(false)
  const current = useRef(initial.path)
  const scrollTo = useRef<number | null>(null)

  const show = useCallback(async (path: string, hash: string, y: number | null) => {
    if (path !== current.current) {
      setBusy(true)
      try {
        const next = await loadPage(path)
        current.current = path
        scrollTo.current = hash ? null : (y ?? 0)
        setPage(next); setSource(null); setSplit(null); setTopic('')
        document.title = path ? `${next.title} · Engineering Archive` : SITE_TITLE
      } catch { location.assign(`${BASE}/${path}${hash}`); return } finally { setBusy(false) }
      closeOverlays()
    } else if (!hash) scrollY && window.scrollTo(0, y ?? 0)
    setTarget((t) => ({ id: hash.slice(1), n: t.n + 1 }))
  }, [])

  const go = useCallback((href: string) => {
    const to = new URL(href, location.href)
    const path = pathOf(to)
    history.replaceState({ y: scrollY }, '')
    history.scrollRestoration = 'manual'
    if (to.href !== location.href) history.pushState({}, '', to.pathname + to.hash)
    void show(path, to.hash, null)
  }, [show])

  useIsoLayout(() => { if (scrollTo.current !== null) { window.scrollTo(0, scrollTo.current); scrollTo.current = null } }, [page])
  const first = useRef(true)
  useEffect(() => { if (first.current) { first.current = false; return } if (!target.id) document.querySelector<HTMLElement>('main h1')?.focus({ preventScroll: true }) // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [page])

  const openSearch = useCallback(() => setSearching(true), [])

  useEffect(() => {
    if (location.hash) setTarget({ id: decodeURIComponent(location.hash.slice(1)), n: 1 })
    const click = (e: MouseEvent) => {
      enhance(e)
      const a = (e.target as Element).closest?.('a')
      if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target || a.hasAttribute('download')) return
      const cite = a.classList.contains('cite') && document.getElementById(a.hash.slice(1))?.closest('tr')
      if (cite) {
        e.preventDefault()
        const cells = cite.querySelectorAll('td')
        setSource({ number: a.textContent!.replace(/\D/g, ''), html: cells[1].innerHTML.replace(/>link</g, '>Open the source<') + (cells[2] ? `<p class="mark">${cells[2].innerHTML}</p>` : '') })
        if (wide(720)) togglePanel('panel', true)
        return
      }
      const to = new URL(a.href)
      if (to.origin !== location.origin || !(to.pathname + '/').startsWith(BASE + '/') || /\.\w{2,5}$/.test(to.pathname)) return
      e.preventDefault()
      go(a.href)
    }
    const hover = (e: Event) => {
      const a = (e.target as Element).closest?.('a')
      if (a && a.origin === location.origin && !/\.\w{2,5}$/.test(a.pathname) && pathOf(a) !== current.current && (a.pathname + '/').startsWith(BASE + '/')) void loadPage(pathOf(a)).catch(() => {})
    }
    const pop = (e: PopStateEvent) => void show(pathOf(location), location.hash, e.state?.y ?? 0)
    const key = (e: KeyboardEvent) => {
      const typing = (e.target as Element).closest?.('input, textarea, select')
      if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !typing)) { e.preventDefault(); openSearch() }
      if (e.key === 'Escape') { closeOverlays(); setSplit(null) }
    }
    addEventListener('click', click); addEventListener('mouseover', hover); addEventListener('focusin', hover); addEventListener('popstate', pop); addEventListener('keydown', key)
    return () => { removeEventListener('click', click); removeEventListener('mouseover', hover); removeEventListener('focusin', hover); removeEventListener('popstate', pop); removeEventListener('keydown', key) }
  }, [go, show, openSearch])

  return (
    <Ctx.Provider value={{ page, target, topic, setTopic, source, setSource, split, setSplit, openSearch }}>
      <div className={`app k-${page.kind}`}>
      <a className="skip" href="#main" onClick={(e) => { e.preventDefault(); document.querySelector<HTMLElement>('main h1')?.focus() }}>Skip to the text</a>
      <TopBar busy={busy} />
      <Crumbs />
      <div className="frame">
        <Nav />
        <main id="main" key={page.path}>
          {page.kind === 'home' ? <Home /> : page.kind === 'overview' ? <Overview page={page} /> : page.kind === 'subject' ? <Subject page={page} />
            : page.kind === 'labs' ? <LabsPageView area={page.area} /> : page.kind === 'lab' ? <LabPageView id={page.lab} /> : page.kind === 'about' ? <About page={page} /> : <Missing />}
        </main>
        <InfoPanel />
      </div>
      <SplitPanel />
      {searching && <Guard part="search" name="The search" onClose={() => setSearching(false)}><Search here={'area' in page ? page.area : undefined} close={() => setSearching(false)} go={go} /></Guard>}
      </div>
    </Ctx.Provider>
  )
}
