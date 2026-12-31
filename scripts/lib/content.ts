// content/ -> data for the pages, and the small files that the application is compiled with.
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync, copyFileSync } from 'node:fs'
import { basename, extname, join, posix } from 'node:path'
import type { AreaRef, GroupRef, OverviewPage, PageData, Program, SubjectPage, SubjectRef } from '../../src/types.ts'
import { AREAS } from '../../src/areas.ts'
import { darkSvg, readableWidth, svgSize } from './figures.ts'
import { makeHighlighter } from './highlight.ts'
import { SWIPE } from '../../src/types.ts'
import { esc, groupSteps, mermaidHash, motionSteps, parseIndex, parsePage, parseStart, type Env } from './parse.ts'

const C = 'content'
export const BASE = (process.env.SITE_BASE ?? '').replace(/\/+$/, '')
const read = (f: string) => readFileSync(join(C, f), 'utf8')

export interface OutFile { path: string; data: string | Buffer }
export interface Photo { title: string; author: string; licence: string; licenceUrl: string; page: string; changes: string; subject: string; href: string }

export async function loadContent() {
  const highlight = await makeHighlighter()
  const photos: Record<string, { w: number; h: number; widths: number[] }> = existsSync(join(C, 'photos.json')) ? JSON.parse(read('photos.json')) : {}
  const files: OutFile[] = []
  const areas: AreaRef[] = []
  const pages: PageData[] = []
  const credits: Photo[] = []
  const problems: string[] = []
  const known = new Set<string>()
  for (const a of AREAS) for (const r of parseIndex(read(`${a.slug}/README.md`))) if (existsSync(join(C, a.slug, r.path, 'README.md'))) known.add(`${a.slug}/${r.path}`)

  for (const a of AREAS) {
    const readme = read(`${a.slug}/README.md`)
    const index = parseIndex(readme)
    const groups: GroupRef[] = []
    const subjects: SubjectPage[] = []
    for (const r of index) {
      const dir = `${a.slug}/${r.path}`
      if (!known.has(dir)) { problems.push(`${dir}: in the index of the area, but it has no page`); continue }
      const page = await subjectPage(dir, a.slug, r.group, r.section)
      subjects.push(page)
      let g = groups.find((x) => x.name === r.group)
      if (!g) groups.push((g = { name: r.group, section: r.section, subjects: [] }))
      g.subjects.push({ path: r.path, code: page.code, title: page.title, depth: page.depth, minutes: page.depth === 'deep' ? page.minutes : null, topics: page.groups.reduce((n, x) => n + (x.topics?.length ?? 0), 0) } satisfies SubjectRef)
    }
    areas.push({ slug: a.slug, code: a.code, name: a.name, groups })
    const start = parseStart(readme)
    const at = (code: string) => start.order.findIndex((p) => index.find((r) => r.path === p)?.code === code)
    const overview: OverviewPage = {
      kind: 'overview', area: a.slug, path: `subjects/${a.slug}`, title: a.name, description: '',
      start: start.order.map((p, i) => ({ path: p, question: index.find((r) => r.path === p)?.question ?? '', needs: start.edges.filter(([, to]) => at(to) === i).map(([from]) => at(from)).filter((n) => n >= 0) })),
      questions: Object.fromEntries(index.map((r) => [r.path, r.question])),
      cases: subjects.filter((s) => s.depth === 'deep').flatMap((s) => s.levels.flatMap((l) => l.sections.filter((x) => x.code?.startsWith('RC')).map((x) => ({ title: x.title, answers: x.answers, subject: s.title, href: `${BASE}/${s.path}#${x.id}` })))),
    }
    pages.push(overview, ...subjects)
  }

  async function subjectPage(dir: string, area: string, group: string, section: string): Promise<SubjectPage> {
    const programs: Program[] = []
    const url = `${BASE}/subjects/${dir}`
    const listed = (d: string, deep = false): string[] => (existsSync(join(C, d)) ? readdirSync(join(C, d)).map((f) => posix.join(d, f)).flatMap((f) => (statSync(join(C, f)).isFile() ? (f.endsWith('/README.md') ? [] : [f]) : deep ? listed(f, true) : [])) : [])
    for (const f of [...listed(`${dir}/build`, true), ...listed(dir)]) {
      const text = read(f)
      const file = f.slice(dir.length + 1)
      programs.push({ file, name: file.replace(/^build\//, ''), bytes: Buffer.byteLength(text), lines: text.replace(/\n$/, '').split('\n').length, about: aboutProgram(text) })
      files.push({ path: `subjects/${f}`, data: text })
      files.push({ path: `code/${f}.txt`, data: highlight(text, extname(f).slice(1) === 'txt' ? 'text' : extname(f).slice(1)) })
    }
    const env: Env = {
      dir,
      link(href) {
        if (/^https?:|^mailto:/.test(href)) return { href, kind: 'web' }
        if (href.startsWith('#')) return { href, kind: 'anchor' }
        const [path, hash] = href.split('#')
        const target = posix.normalize(posix.join(dir, path))
        const folder = target.replace(/\/README\.md$/, '').replace(/\/$/, '')
        if (known.has(folder) || AREAS.some((a) => a.slug === folder)) return { href: `${BASE}/subjects/${folder}${hash ? `#${hash}` : ''}`, kind: 'page' }
        const file = target.startsWith(dir + '/') ? target.slice(dir.length + 1) : ''
        if (programs.some((p) => p.file === file)) return { href: `#${programId(file)}`, kind: 'program' }
        if (folder === `${dir}/build` && programs.length) return { href: '#programs', kind: 'program' }
        if (file.startsWith('figures/') && existsSync(join(C, target))) return { href: `${url}/${file}`, kind: 'web' }
        if (!/README\.md$/.test(target)) problems.push(`${dir}: nothing at ${href}`)
        return null
      },
      image(src, alt, caption) {
        const f = posix.normalize(posix.join(dir, src))
        if (photos[f]) {
          const p = photos[f]
          const name = basename(f).replace(/\.\w+$/, '')
          for (const w of p.widths) files.push({ path: `subjects/${dir}/figures/${name}.${w}.webp`, data: readFileSync(join(C, dir, 'figures', `${name}.${w}.webp`)) })
          const at = (w: number) => `${url}/figures/${name}.${w}.webp`
          return figure(`<img src="${at(p.widths[0])}" srcset="${p.widths.map((w) => `${at(w)} ${w}w`).join(', ')}" sizes="(max-width: 760px) 92vw, 720px" width="${p.w}" height="${p.h}" loading="lazy" decoding="async" alt="${esc(alt)}">`, caption, at(p.widths.at(-1)!), 'photo', ` style="--ar:${(p.w / p.h).toFixed(3)}"`)
        }
        if (!f.endsWith('.svg') || !existsSync(join(C, f))) { problems.push(`${dir}: no image ${src}`); return `<p class="lost">${esc(alt)}</p>` }
        const svg = read(f)
        const [w, h] = svgSize(svg)
        const name = basename(f, '.svg')
        files.push({ path: `subjects/${dir}/figures/${name}.svg`, data: svg }, { path: `subjects/${dir}/figures/${name}.dark.svg`, data: darkSvg(svg) })
        const starts = /data-starts="([^"]+)"/.exec(svg)?.[1].split(',').map(Number)
        const grouped = /data-kind="slowmo" data-steps="(\d+)"/.exec(svg)
        if (starts || grouped) {
          const steps = starts ? motionSteps(svg, starts) : groupSteps(svg), many = starts ? starts.length : Number(grouped![1])
          if (steps.length !== many || steps.some((s) => !Number.isFinite(s.at))) problems.push(`${dir}: ${name}.svg has ${many} steps, but texts for ${steps.length}`)
          return { t: 'motion', src: `${url}/figures/${name}`, w, h, need: readableWidth(svg), seconds: Number(/data-seconds="([^"]+)"/.exec(svg)?.[1]), steps, title: alt, caption }
        }
        return figure(drawing(`${url}/figures/${name}`, w, h, alt), caption, `${url}/figures/${name}`, 'drawing', need(svg))
      },
      diagram(source, caption) {
        const h = mermaidHash(source)
        if (!existsSync(join(C, `mermaid/${h}.light.svg`))) { problems.push(`${dir}: a diagram isn't drawn yet, run pnpm sync`); return `<pre><code>${esc(source)}</code></pre>` }
        const light = read(`mermaid/${h}.light.svg`)
        files.push({ path: `diagrams/${h}.svg`, data: light }, { path: `diagrams/${h}.dark.svg`, data: read(`mermaid/${h}.dark.svg`) })
        const [w, hh] = svgSize(light)
        return figure(drawing(`${BASE}/diagrams/${h}`, w, hh, diagramText(source)), caption, `${BASE}/diagrams/${h}`, 'diagram', need(light))
      },
      code: (source, lang) => codeBlock(highlight(source, lang), lang),
    }
    const p = parsePage(read(`${dir}/README.md`), env)
    if (existsSync(join(C, dir, 'figures/credits.tsv'))) for (const line of read(`${dir}/figures/credits.tsv`).trim().split('\n').slice(1)) {
      const [, title, author, licence, licenceUrl, page, , changes] = line.split('\t')
      credits.push({ title: title.replace(/^File:/, '').replace(/\.\w+$/, ''), author, licence, licenceUrl, page, changes: changes ?? '', subject: p.title, href: url })
    }
    return {
      kind: 'subject', area, path: `subjects/${dir}`, title: p.title, description: p.lead, code: p.code, depth: p.depth, minutes: p.minutes, group, section,
      intro: [{ t: 'html', html: p.intro }], needs: p.needs, needsNote: p.needsNote, leads: p.leads, levels: p.levels, groups: p.groups, programs, quiz: p.depth === 'deep' ? p.quiz : [],
    }
  }
  return { areas, pages, files, credits, problems, loose: repairAnchors(pages) }
}

/** A page of the archive can link to a topic that got another number since. The link then goes to the top of the page, and the build says so. */
function repairAnchors(pages: PageData[]): string[] {
  const places = new Map<string, Set<string>>()
  const htmls = (p: SubjectPage) => [...p.intro, ...p.levels.flatMap((l) => [...l.intro, ...l.sections.flatMap((s) => s.blocks)])]
  for (const p of pages) if (p.kind === 'subject') {
    const ids = new Set(['check', 'programs', ...p.levels.flatMap((l) => [l.id, ...l.sections.map((s) => s.id)]), ...p.groups.flatMap((g) => g.topics!.map((t) => t.code.toLowerCase())), ...p.programs.map((x) => programId(x.file))])
    for (const b of htmls(p)) if (b.t === 'html') for (const m of b.html.matchAll(/ id="([^"]+)"/g)) ids.add(m[1])
    places.set(`${BASE}/${p.path}`, ids)
  }
  const loose: string[] = []
  for (const p of pages) if (p.kind === 'subject') {
    const own = `${BASE}/${p.path}`
    const fix = (s: string) => s.replace(/href="([^"#]*)#([^"]+)"/g, (all, path: string, id: string) => {
      const ids = places.get(path || own)
      if (!ids || ids.has(id)) return all
      // The archive's own heading is "Level 3: Under the hood", and here the level has only its name
      const level = id.replace(/^level-\d-/, '')
      if (ids.has(level)) return `href="${path}#${level}"`
      loose.push(`${p.path}: ${path || 'the page itself'} has no place #${id}`)
      return `href="${path || own}"`
    })
    for (const b of htmls(p)) if (b.t === 'html') b.html = fix(b.html); else b.caption = fix(b.caption)
    for (const r of [...p.needs, ...p.leads]) if (r.href) r.href = fix(`href="${r.href}"`).slice(6, -1)
    for (const q of p.quiz) { q.says = fix(q.says); q.truth = fix(q.truth) }
  }
  return loose
}

export const programId = (file: string) => 'file-' + file.toLowerCase().replace(/[^a-z0-9]+/g, '-')

function aboutProgram(text: string): string {
  const m = /^(?:#!.*\n)?\s*(?:"""|'''|# |-- |\/\/ |\/\* ?)\s*([\s\S]*?)(?:"""|'''|\*\/|\n)/.exec(text)
  const s = (m?.[1] ?? '').replace(/\s+/g, ' ').trim()
  return s.split(/(?<=[.:]) Run:|(?<=\.)\s/)[0].slice(0, 160)
}
const HINT = `<p class="fig-hint" aria-hidden="true">${SWIPE}</p>`
const drawing = (src: string, w: number, h: number, alt: string) =>
  ['light', 'dark'].map((m) => `<img class="for-${m}" src="${src}${m === 'dark' ? '.dark' : ''}.svg" width="${w}" height="${h}" loading="lazy" decoding="async" alt="${esc(alt)}">`).join('')
const need = (svg: string) => ` style="--w:${svgSize(svg)[0]}px;--need:${readableWidth(svg)}px"`
const figure = (inner: string, caption: string, full: string, kind: string, style = '') =>
  `<figure class="fig ${kind}"${style}><div class="fig-frame"><div class="fig-scroll">${inner}</div>${kind === 'photo' ? '' : HINT}</div><div class="fig-foot">${caption ? `<figcaption>${caption}</figcaption>` : ''}<button type="button" class="fig-open" data-full="${full}" data-kind="${kind}" aria-label="Open this picture in full size"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M9 2h5v5M14 2 9 7M7 14H2V9M2 14l5-5"/></svg></button></div></figure>\n`
const codeBlock = (html: string, lang: string) =>
  `<div class="code"><div class="code-head"><span>${!lang || lang === 'text' ? 'text' : esc(lang)}</span><button type="button" data-copy>Copy</button></div><pre tabindex="0"><code>${html}</code></pre></div>\n`

/** A diagram as text, for somebody who can't see it: its labels in the order of the source. */
function diagramText(source: string): string {
  const kind = /^\s*(\w+)/.exec(source)?.[1] ?? ''
  const clean = (s: string) => s.replace(/<br\s*\/?>/g, ' ').replace(/#amp;/g, '&').replace(/#(\w+);/g, ' ').replace(/["|]/g, '').trim()
  if (kind === 'sequenceDiagram') {
    const names = new Map([...source.matchAll(/^\s*(?:participant|actor)\s+(\w+)\s+as\s+(.+)$/gm)].map((m) => [m[1], clean(m[2])]))
    const n = (s: string) => names.get(s) ?? s
    return 'Sequence. ' + [...source.matchAll(/^\s*(\w+)\s*-[->x)]+[+-]?\s*(\w+)\s*:\s*(.+)$/gm)].map((m) => `${n(m[1])} to ${n(m[2])}: ${clean(m[3])}`).join('. ')
  }
  const labels = [...source.matchAll(/[[({]+"([^"]+)"[\])}]+/g)].map((m) => clean(m[1]))
  return `Diagram${labels.length ? ` with ${[...new Set(labels)].join(', ')}` : ''}`
}

/** Files that the application is compiled with: the list of all subjects, the design values, the font. */
export function writeGenerated(areas: AreaRef[]) {
  mkdirSync('src/generated', { recursive: true })
  mkdirSync('public/fonts', { recursive: true })
  const put = (f: string, s: string) => { if (!existsSync(f) || readFileSync(f, 'utf8') !== s) writeFileSync(f, s) }
  // [code, path, title, depth, minutes, topics] keeps the list small: it's part of every visit
  put('src/generated/site.json', JSON.stringify(areas.map((a) => [a.slug, a.code, a.name, a.groups.map((g) => [g.name, g.section, g.subjects.map((s) => [s.path, s.code.replace(a.code + '.', ''), s.title, s.depth[0], s.minutes ?? 0, s.topics])])])))
  copyFileSync('node_modules/@fontsource-variable/open-sans/files/open-sans-latin-wght-normal.woff2', 'public/fonts/open-sans.woff2')
  put('src/generated/tokens.css', tokensCss())
}

const COLORS = [
  'background-layout-main', 'background-container-content', 'background-cell-shaded', 'background-item-selected', 'background-button-normal-hover', 'background-button-normal-active',
  'background-button-primary-default', 'background-button-primary-hover', 'background-dropdown-item-hover', 'background-input-default', 'background-popover', 'background-control-disabled',
  'background-status-error', 'background-status-info', 'background-status-success', 'background-status-warning', 'background-code-view',
  'border-divider-default', 'border-divider-secondary', 'border-input-default', 'border-item-focused', 'border-button-normal-default', 'border-button-normal-disabled',
  'border-status-error', 'border-status-info', 'border-status-success', 'border-status-warning', 'text-accent',
  'text-body-default', 'text-body-secondary', 'text-breadcrumb-current', 'text-button-primary-default', 'text-button-normal-hover', 'text-counter', 'text-form-secondary', 'text-heading-default', 'text-heading-secondary',
  'text-interactive-default', 'text-interactive-disabled', 'text-link-default', 'text-link-hover', 'text-status-error', 'text-status-info', 'text-status-success', 'text-status-warning', 'text-status-inactive',
  'charts-palette-categorical-1', 'charts-palette-categorical-2', 'charts-palette-categorical-3', 'charts-palette-categorical-4', 'charts-palette-categorical-5',
]
const SIZES = ['border-radius-container', 'border-radius-button', 'border-radius-input', 'border-radius-item', 'border-radius-badge', 'border-radius-flashbar', 'space-container-horizontal']

function tokensCss(): string {
  const { tokens } = JSON.parse(readFileSync('node_modules/@cloudscape-design/design-tokens/index-visual-refresh.json', 'utf8')) as { tokens: Record<string, { $value: any }> }
  const color = (k: string, mode: 'light' | 'dark') => { const v = tokens[`color-${k}`]?.$value; if (!v) throw new Error(`No design value color-${k}`); return typeof v === 'string' ? v : v[mode] }
  const size = (k: string) => { const v = tokens[k].$value; return typeof v === 'string' ? v : v.comfortable }
  const block = (mode: 'light' | 'dark') => COLORS.map((k) => `--${k}:${color(k, mode)}`).join(';')
  return `/* Made by scripts/lib/content.ts from @cloudscape-design/design-tokens (Apache-2.0) */\n:root{${block('light')};${SIZES.map((k) => `--${k}:${size(k)}`).join(';')}}\n[data-theme=dark]{${block('dark')}}\n`
}
