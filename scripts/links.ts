// Looks for dead links, missing anchors, missing files, doubled ids and requests to other servers in every page of dist/.
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { join } from 'node:path'

const BASE = (process.env.SITE_BASE ?? '').replace(/\/+$/, '')
const root = 'dist'
const walk = (d: string): string[] => readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]))
const text = (s: string) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'")
const pages = walk(root).filter((f) => f.endsWith('.html'))
const ids = new Map<string, Set<string>>()
const problems: string[] = []

const bodies = new Map(pages.map((f) => [f, readFileSync(f, 'utf8').replace(/<script\b[\s\S]*?<\/script>/g, '')]))
for (const [f, s] of bodies) {
  const all = [...s.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])
  ids.set(f, new Set(all))
  for (const id of new Set(all)) if (all.filter((x) => x === id).length > 1) problems.push(`${f}: the id ${id} is there twice`)
}
const fileOf = (path: string) => {
  const rel = path.slice(BASE.length)
  if (rel === '/' || rel === '') return join(root, 'index.html')
  const f = join(root, decodeURIComponent(rel))
  return existsSync(`${f}.html`) ? `${f}.html` : existsSync(f) && statSync(f).isFile() ? f : null
}
let links = 0
for (const [f, s] of bodies) {
  if (/http-equiv="refresh"/.test(s)) { // A page for people who typed a slash
    const to = /url=([^"]+)"/.exec(s)![1]
    if (!fileOf(to)) problems.push(`${f}: sends to ${to}, which is missing`)
    continue
  }
  if (!s.includes('<h1')) problems.push(`${f}: no h1`)
  for (const m of s.matchAll(/\s(href|src|srcset|data-full)="([^"]*)"/g)) {
    const urls = m[1] === 'srcset' ? m[2].split(',').map((x) => x.trim().split(' ')[0]) : [text(m[2])]
    for (const u of urls) {
      links++
      if (/^https?:\/\//.test(u)) { if (m[1] !== 'href') problems.push(`${f}: loads ${u} from another server`); continue }
      if (u.startsWith('data:')) continue
      const [path, hash] = u.split('#')
      if (path && !path.startsWith(`${BASE}/`)) { problems.push(`${f}: ${u} leaves the base`); continue }
      // The player adds .svg or .dark.svg
      const target = path ? (fileOf(path) ?? (m[1] === 'data-full' ? fileOf(`${path}.svg`) : null)) : f
      if (!target) problems.push(`${f}: ${u} is missing`)
      else if (hash && target.endsWith('.html') && !ids.get(target)!.has(decodeURIComponent(hash))) problems.push(`${f}: ${u} has no such place`)
    }
  }
  for (const m of s.matchAll(/<img\b[^>]*>/g)) if (!/ alt="[^"]+"/.test(m[0]) || !/ width="\d+" height="\d+"/.test(m[0])) problems.push(`${f}: an image without a description or size: ${m[0].slice(0, 120)}`)
  const heads = [...s.matchAll(/<h([1-6])\b/g)].map((m) => Number(m[1]))
  heads.forEach((h, i) => { if (i && h > heads[i - 1] + 1) problems.push(`${f}: h${heads[i - 1]} is followed by h${h}`) })
}
for (const m of readFileSync(join(root, 'sitemap.xml'), 'utf8').matchAll(/<loc>https:\/\/[^/]+([^<]*)<\/loc>/g)) if (!fileOf(m[1])) problems.push(`sitemap.xml: ${m[1]} is missing`)
const json = (f: string) => JSON.parse(readFileSync(join(root, 'search', f), 'utf8'))
const topics = Object.assign({}, ...readdirSync(join(root, 'search')).filter((f) => f !== 'pages.json').map(json)) as Record<string, { id: string }[]>
for (const { path } of json('pages.json') as { path: string }[]) {
  const f = join(root, `${path}.html`)
  if (!topics[path]) problems.push(`search: ${path} has no topics`)
  for (const t of topics[path] ?? []) if (!ids.get(f)?.has(t.id)) problems.push(`search: ${path}#${t.id} is missing`)
}
console.log(`${bodies.size} files, ${links} links, base "${BASE || '/'}": ${problems.length ? `${problems.length} problems` : 'no problem'}`)
if (problems.length) { console.error(problems.slice(0, 60).join('\n')); process.exit(1) }
