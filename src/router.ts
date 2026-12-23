// Moving between pages without loading the frame again. Every address is a complete HTML file:
// the next page is fetched, and its data and texts are read out of it.
import { BASE } from './site'
import type { Block, PageData } from './types'

const cache = new Map<string, Promise<PageData>>()
export const pathOf = (loc: { pathname: string }) => decodeURIComponent(loc.pathname).slice(BASE.length).replace(/^\/|\/$|\.html$/g, '').replace(/^index$/, '')

/** All pieces of raw HTML of a page, in the order in which they were numbered by the build. */
export function rawBlocks(page: PageData): { html: string }[] {
  const out: { html: string }[] = []
  const add = (blocks: Block[]) => { for (const b of blocks) if (b.t === 'html') out.push(b) }
  if (page.kind === 'subject') { add(page.intro); for (const l of page.levels) { add(l.intro); for (const s of l.sections) add(s.blocks) } }
  return out
}

export function loadPage(path: string): Promise<PageData> {
  let p = cache.get(path)
  if (!p) {
    p = fetch(`${BASE}/${path}`).then(async (r) => {
      if (!r.ok) throw new Error(`${r.status}`)
      const doc = new DOMParser().parseFromString(await r.text(), 'text/html')
      const page = JSON.parse(doc.getElementById('page-data')!.textContent!) as PageData
      const raws = rawBlocks(page)
      doc.querySelectorAll<HTMLElement>('[data-raw]').forEach((el) => { raws[Number(el.dataset.raw)].html = el.innerHTML })
      return page
    })
    p.catch(() => cache.delete(path))
    cache.set(path, p)
  }
  return p
}
