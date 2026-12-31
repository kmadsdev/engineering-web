import { useEffect, useMemo, useRef, useState } from 'react'
import { AREAS, url } from './site'
import type { Depth } from './types'
import { DepthMark, Icon } from './ui'

export interface Topic { id: string; title: string; answers: string }
export interface Entry { path: string; title: string; code: string; depth: Depth; question: string; topics: Topic[] }
const files = new Map<string, Promise<unknown>>()
/** Loads a file once. A failed one is asked for again the next time. */
function get<T>(file: string) {
  if (!files.has(file)) files.set(file, fetch(url(file)).then((r) => { if (!r.ok) throw new Error('search'); return r.json() }).catch((e) => { files.delete(file); throw e }))
  return files.get(file) as Promise<T>
}
/** All pages without their topics. The file is small, so a slow line shows the first results early. */
const loadPages = () => get<Omit<Entry, 'topics'>[]>('search/pages.json')
/** The topics of one area, by page. */
export const loadTopics = (area: string) => get<Record<string, Topic[]>>(`search/${area}.json`)

interface Hit { href: string; title: string; sub: string; depth: Depth; score: number; kind: string }
const fold = (s: string) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
/** Does a word of the title start with w? Without a regular expression, so that "stale-set", "c++" or "(" can't break it. */
const startsWord = (t: string, w: string) => { for (let i = t.indexOf(w); i >= 0; i = t.indexOf(w, i + 1)) if (i === 0 || !/[a-z0-9]/.test(t[i - 1])) return true; return false }

export function find(entries: Entry[], query: string, limit = 30): Hit[] {
  const words = fold(query).split(/\s+/).filter(Boolean)
  if (!words.length) return []
  const rank = { deep: 0, base: -4, plan: -8 }
  const score = (title: string, rest: string, code: string) => {
    const t = fold(title), r = fold(rest), c = fold(code)
    let sum = 0
    for (const w of words) {
      if (c === w || (/^[\d.]+$/.test(w) && (c.endsWith(`-${w}`) || c.endsWith(`.${w}`)))) sum += 60
      else if (t === w) sum += 50
      else if (t.startsWith(w)) sum += 32
      else if (startsWord(t, w)) sum += 24
      else if (t.includes(w)) sum += 12
      else if (r.includes(w)) sum += 6
      else return 0
    }
    return sum + Math.max(0, 8 - t.length / 8)
  }
  const hits: Hit[] = []
  for (const e of entries) {
    const area = AREAS.find((a) => e.path.startsWith(`subjects/${a.slug}/`))!.name
    const s = score(e.title, `${e.question} ${area}`, e.code)
    if (s) hits.push({ href: url(e.path), title: e.title, sub: e.question, depth: e.depth, score: s + 14 + rank[e.depth], kind: area })
    for (const t of e.topics) {
      const n = score(t.title, `${t.answers} ${e.title}`, t.id)
      if (n) hits.push({ href: url(`${e.path}#${t.id}`), title: t.title, sub: t.answers, depth: e.depth, score: n + rank[e.depth], kind: `${e.title}, ${area}` })
    }
  }
  return hits.sort((a, b) => b.score - a.score).slice(0, limit)
}

/** `here` is the area of the open page. Its topics come before those of the other areas. */
export function Search({ here, close, go }: { here?: string; close(): void; go(href: string): void }) {
  const box = useRef<HTMLDialogElement>(null)
  const [pages, setPages] = useState<Omit<Entry, 'topics'>[] | null>(null)
  const [topics, setTopics] = useState<Record<string, Topic[]>>({})
  const [failed, setFailed] = useState(false)
  const [have, setHave] = useState<'pages' | 'here' | 'all'>('pages')
  const [query, setQuery] = useState('')
  const [at, setAt] = useState(0)
  useEffect(() => {
    box.current!.showModal()
    // One after the other: on a slow line two files at the same time would both come late.
    const load = async () => {
      setPages(await loadPages())
      if (here) { setTopics(await loadTopics(here)); setHave('here') }
      setTopics(Object.assign({}, ...await Promise.all(AREAS.map((a) => loadTopics(a.slug)))))
      setHave('all')
    }
    load().catch(() => setFailed(true))
  }, [here])
  const entries = useMemo(() => pages?.map((p) => ({ ...p, topics: topics[p.path] ?? [] })) ?? null, [pages, topics])
  const hits = useMemo(() => (entries ? find(entries, query) : []), [entries, query])
  useEffect(() => setAt(0), [query])
  useEffect(() => { box.current?.querySelector('[aria-selected=true]')?.scrollIntoView({ block: 'nearest' }) }, [at])
  const open = (h: Hit) => { box.current!.close(); go(h.href) }
  return (
    <dialog className="search" ref={box} onClose={close} aria-label="Search" onClick={(e) => { if (e.target === box.current) box.current!.close() }}>
      <div className="search-box">
        <div className="search-input"><Icon name="search" /><input autoFocus type="search" role="combobox" aria-expanded={hits.length > 0} aria-controls="hits" aria-activedescendant={hits[at] ? `hit-${at}` : undefined} aria-label="Search subjects and topics" placeholder="Cache, zone, lease token, AD-07.73" value={query} onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'ArrowDown') { e.preventDefault(); setAt(Math.min(hits.length - 1, at + 1)) }
            if (e.key === 'ArrowUp') { e.preventDefault(); setAt(Math.max(0, at - 1)) }
            if (e.key === 'Enter' && hits[at]) { e.preventDefault(); open(hits[at]) }
          }} /><button type="button" className="button small" onClick={() => box.current!.close()}>Close</button></div>
        <ul id="hits" role="listbox" aria-label="Results">{hits.map((h, i) => (
          <li key={h.href} id={`hit-${i}`} role="option" aria-selected={i === at} onMouseMove={() => at !== i && setAt(i)} onClick={() => open(h)}><div><b>{h.title}</b><span>{h.sub}</span></div><div className="hit-side"><DepthMark depth={h.depth} /><span className="note">{h.kind}</span></div></li>
        ))}</ul>
        <p className="search-note" aria-live="polite">{failed ? "The search didn't load. Check your connection." : !entries ? 'The list is loading.' : !query ? 'Type a word. Use the arrow keys and Enter to open a result.' : have !== 'all' ? `${hits.length === 0 ? 'Nothing so far.' : hits.length === 1 ? '1 result so far.' : `${hits.length} results so far.`} ${have === 'here' ? 'The topics of the other areas are still loading.' : 'The topics are still loading.'}` : hits.length === 0 ? 'Nothing found. Try one shorter word.' : `${hits.length === 30 ? 'The best 30 results' : hits.length === 1 ? '1 result' : `${hits.length} results`}`}</p>
      </div>
    </dialog>
  )
}
