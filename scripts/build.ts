// content/ -> dist/. Compiles the application twice (for the browser and for this script), then writes one HTML file per address.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { build } from 'vite'
import type { PageData } from '../src/types.ts'
import { BASE, loadContent, writeGenerated } from './lib/content.ts'
import { esc } from './lib/parse.ts'

const ORIGIN = (process.env.SITE_ORIGIN ?? 'https://engineering.kmads.dev').replace(/\/$/, '')
const t0 = performance.now()
const { areas, pages, files, credits, problems, loose } = await loadContent()
if (problems.length) { console.error(problems.join('\n')); if (process.env.CI) process.exit(1) }
writeGenerated(areas)
if (loose.length) console.warn(`Links of the archive without a place, they go to the top of the page:\n${loose.join('\n')}`)

rmSync('dist', { recursive: true, force: true })
await build({ logLevel: 'warn' })
await build({ logLevel: 'warn', build: { ssr: 'src/entry-server.tsx', outDir: '.ssr', emptyOutDir: true, copyPublicDir: false } })
const { render, rawBlocks, LABS } = (await import(pathToFileURL(resolve('.ssr/entry-server.js')).href)) as typeof import('../src/entry-server.tsx')

const NAME = 'Engineering Archive'
const DESCRIBE: Record<string, string> = {
  'system-design': 'System design from a scene in real life down to the bytes: estimates, trade-offs, caches and complete designs, with labs you can play with.',
  cloud: 'Cloud from a scene in real life down to the bytes: zones, private networks, permissions and the bill, with labs you can play with.',
}
for (const p of pages) if (p.kind === 'overview') p.description = DESCRIBE[p.area]
const all: PageData[] = [
  { kind: 'home', path: '', title: NAME, description: 'A public study guide to system design and cloud. It starts with a scene from real life and goes down to the bytes.' },
  ...pages,
  ...areas.map((a): PageData => ({ kind: 'labs', area: a.slug, path: `subjects/${a.slug}/labs`, title: `${a.name} labs`, description: LABS.filter((l) => l.area === a.slug).map((l) => l.title).join(', ') + ': small models that you can play with.' })),
  ...LABS.map((l): PageData => ({ kind: 'lab', area: l.area, lab: l.id, path: `subjects/${l.area}/labs/${l.id}`, title: l.title, description: `${l.task} ${l.about}` })),
  { kind: 'about', path: 'about', title: 'About', description: 'What the archive is, what the three depths mean, how the site is built, licenses and photo credits.', photos: credits },
]
const missing: PageData = { kind: 'missing', path: '404', title: 'Page not found', description: '' }

const out = (path: string, data: string | Buffer) => { const to = join('dist', path); mkdirSync(dirname(to), { recursive: true }); writeFileSync(to, data) }
const template = readFileSync('dist/index.html', 'utf8')

function html(p: PageData): string {
  const title = p.kind === 'home' ? `${NAME}: System Design and Cloud` : `${p.title} · ${NAME}`
  const body = render(p)
  // The texts are in the HTML already. In the data they would double the page.
  const slim = structuredClone(p)
  for (const b of rawBlocks(slim)) b.html = ''
  const address = `${ORIGIN}${BASE}/${p.path}`
  const head = [`<title>${esc(title)}</title>`, `<meta name="description" content="${esc(p.description)}">`,
    p.kind === 'missing' ? '<meta name="robots" content="noindex">' : `<link rel="canonical" href="${address}">`,
    `<meta property="og:title" content="${esc(p.title)}"><meta property="og:description" content="${esc(p.description)}"><meta property="og:type" content="website"><meta property="og:site_name" content="${NAME}">`].join('\n')
  const data = `<script type="application/json" id="page-data">${JSON.stringify(slim).replace(/</g, '\\u003c')}</script>`
  return template.replace('<!--head-->', () => head).replace('<!--app-->', () => body).replace('<!--data-->', () => data)
}
/** GitHub Pages sends /a/ to a/index.html. The address of the site has no slash, so this file sends the reader there. */
const redirect = (path: string) => {
  const to = `${BASE}/${path}`
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="${ORIGIN}${to}"><script>location.replace(${JSON.stringify(to)}+location.hash)</script><noscript><meta http-equiv="refresh" content="0;url=${to}"></noscript></head><body><p>This page is at <a href="${to}">${to}</a>.</p></body></html>`
}

for (const f of files) out(f.path, f.data)
for (const p of all) {
  if (!p.path) { out('index.html', html(p)); continue }
  out(`${p.path}.html`, html(p))
  out(`${p.path}/index.html`, redirect(p.path))
}
out('subjects/index.html', redirect(''))
out('404.html', html(missing))
const question = (area: string, path: string) => { const o = pages.find((x) => x.kind === 'overview' && x.area === area); return o?.kind === 'overview' ? (o.questions[path] ?? '') : '' }
out('search.json', JSON.stringify(pages.flatMap((p) => p.kind !== 'subject' ? [] : [{
  path: p.path, title: p.title, code: p.code, depth: p.depth, question: question(p.area, p.path.split('/').slice(2).join('/')),
  topics: p.groups.flatMap((g) => g.topics!.map((t) => ({ id: t.code.toLowerCase(), title: t.title, answers: t.answers }))),
}])))
out('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${all.map((p) => `<url><loc>${esc(`${ORIGIN}${BASE}/${p.path}`)}</loc></url>`).join('\n')}\n</urlset>\n`)
out('robots.txt', `User-agent: *\nAllow: /\nSitemap: ${ORIGIN}${BASE}/sitemap.xml\n`)
rmSync('.ssr', { recursive: true, force: true })
console.log(`${all.length} pages, ${files.length} files, ${((performance.now() - t0) / 1000).toFixed(1)} s, base "${BASE || '/'}"`)
