// Reads the archive's Markdown dialect and turns a page into data. No file access here, so that the tests can feed it strings.
import { createHash } from 'node:crypto'
import MarkdownIt from 'markdown-it'
import type { Block, Depth, Group, Level, LinkRef, MotionStep, Section, TopicRow } from '../../src/types.ts'

export const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
export const plain = (html: string) => html.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim()
export const slugify = (s: string) => s.toLowerCase().replace(/<[^>]+>/g, '').replace(/&\w+;/g, ' ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')

/** Calls `line` for each line and says whether the line is inside a code fence. */
function eachLine(text: string, line: (s: string, inFence: boolean) => void) {
  let fence = ''
  for (const s of text.split('\n')) {
    const m = /^\s*(`{3,}|~{3,})/.exec(s)
    if (fence) {
      line(s, true)
      if (m && m[1].startsWith(fence) && s.trim() === m[1]) fence = ''
    } else if (m) { fence = m[1]; line(s, true) } else line(s, false)
  }
}

export function mermaidBlocks(text: string): string[] {
  return [...text.matchAll(/^[ ]*```mermaid\n([\s\S]*?)^[ ]*```/gm)].map((m) => m[1])
}
export const mermaidHash = (src: string) => createHash('sha256').update(src.trim()).digest('hex').slice(0, 16)

/** What the build knows about the site: where a link of the archive leads, and how a figure is drawn. */
export interface Env {
  /** Folder of the page in the archive, such as `system-design/caching-strategies/cache-aside`. */
  dir: string
  link(href: string): { href: string; kind: 'page' | 'program' | 'web' | 'anchor' } | null
  image(src: string, alt: string, caption: string): Block | string
  diagram(source: string, caption: string): string
  code(source: string, lang: string): string
}

export const OFFSITE = 'not on the site yet'

export function makeMarkdown(env: Env) {
  const md = new MarkdownIt({ html: true, linkify: false, typographer: false })
  const inlineLink = md.renderer.rules
  const stack: string[] = []
  inlineLink.link_open = (tokens, i) => {
    const href = String(tokens[i].attrGet('href') ?? '')
    const to = env.link(href)
    if (!to) { stack.push('</span>'); return `<span class="offsite" title="${OFFSITE}">` }
    const cite = /^#r\d+$/.test(href)
    if (cite) { stack.push('</a>'); return `<a class="cite" href="${esc(to.href)}">` }
    stack.push('</a>')
    return to.kind === 'web' ? `<a href="${esc(to.href)}" rel="noopener" class="web">` : `<a href="${esc(to.href)}"${to.kind === 'program' ? ' class="program"' : ''}>`
  }
  inlineLink.link_close = () => {
    const end = stack.pop()!
    return end === '</span>' ? `<span class="vh"> (${OFFSITE})</span></span>` : end
  }
  // A cell with a whole sentence gets room on a phone, and one with half a sentence gets some. Otherwise the other columns leave it one word per line
  inlineLink.td_open = (tokens, i, o, _, self) => {
    const words = (tokens[i + 1].children ?? []).reduce((n, t) => n + (t.type === 'text' || t.type === 'code_inline' ? t.content.length : 1), 0)
    if (words >= 30) tokens[i].attrJoin('class', words > 70 ? 'long' : 'mid')
    return self.renderToken(tokens, i, o)
  }
  // An address never breaks in the middle. The longest one, IPv6 written in full, fits on a phone. A short name with signs in it doesn't break either, a command only at its spaces, and a short expression not at all
  inlineLink.code_inline = (tokens, i) => {
    const s = tokens[i].content, name = (w: string) => /[^\w\s]/.test(w) && w.length > 1 && w.length <= 32
    if (/^(?=.*[.:].*[.:])[0-9a-f.:/]{7,43}$/i.test(s)) return `<code class="whole">${esc(s)}</code>`
    // A plain word of up to 12 signs stays whole too: in a narrow cell `Context` stood as “Contex” and “t”
    if (!/\s/.test(s)) return `<code${name(s) || (s.length > 1 && s.length <= 12) ? ' class="name"' : ''}>${esc(s)}</code>`
    // A short expression like `x > 0` or `& 0xff` reads as one thing too
    if (s.length <= 12) return `<code class="name">${esc(s)}</code>`
    return `<code>${oneFormula(s).split(/([ ]+)/).map((w) => (name(w) ? `<span class="name">${esc(w)}</span>` : esc(w))).join('')}</code>`
  }
  inlineLink.text = (tokens, i) => esc(oneFormula(tokens[i].content))
  inlineLink.fence = (tokens, i) => {
    const lang = tokens[i].info.trim().split(/\s+/)[0]
    return lang === 'mermaid' ? env.diagram(tokens[i].content, '') : env.code(tokens[i].content, lang)
  }
  inlineLink.table_open = (tokens, i) => {
    // The name of the frame that scrolls: its first two column heads
    const heads: string[] = []
    for (let k = i; k < tokens.length && tokens[k].type !== 'thead_close'; k++) if (tokens[k].type === 'inline' && tokens[k].content) heads.push(tokens[k].content.replace(/[*`_[\]]|\(.*?\)/g, ''))
    return `<div class="table-frame" role="region" tabindex="0" aria-label="${esc(`Table: ${heads.slice(0, 2).join(', ')}`)}"><table>\n`
  }
  inlineLink.table_close = () => '</table></div>\n'
  inlineLink.heading_open = (tokens, i) => { const n = Math.min(6, Number(tokens[i].tag[1]) + 1); return `<h${n}>` }
  inlineLink.heading_close = (tokens, i) => `</h${Math.min(6, Number(tokens[i].tag[1]) + 1)}>\n`
  return md
}

/** "log₂ n" stays on one line: the sign and what it's taken of belong together. */
const oneFormula = (s: string) => s.replace(/\b(log[₀-₉]+|ln|log(?= [a-zA-Z](?![a-zA-Z]))) (?=\S)/g, '$1\u00a0')

const IMAGE = /^!\[((?:[^\]\\]|\\.)*)\]\(([^)\s]+)\)\s*$/
const CAPTION = /^\*(Figure .*)\*\s*$/

/** Markdown of one section -> pieces of HTML and slow motions, in order. */
export function toBlocks(md: ReturnType<typeof makeMarkdown>, env: Env, text: string): Block[] {
  const blocks: Block[] = []
  let buf: string[] = []
  const html = (s: string) => {
    const last = blocks.at(-1)
    if (last?.t === 'html') last.html += s
    else if (s.trim()) blocks.push({ t: 'html', html: s })
  }
  const flush = () => { if (buf.some((l) => l.trim())) html(md.render(buf.join('\n'))); buf = [] }
  const lines: [string, boolean][] = []
  eachLine(text, (s, f) => lines.push([s, f]))
  const captionAfter = (i: number): [string, number] => {
    let k = i + 1
    while (k < lines.length && !lines[k][0].trim()) k++
    const m = k < lines.length && !lines[k][1] ? CAPTION.exec(lines[k][0].trim()) : null
    return m ? [md.renderInline(m[1]), k] : ['', i]
  }
  // Inside <details> everything stays one piece, because the pieces of a box can't be cut apart.
  let depth = 0
  for (let i = 0; i < lines.length; i++) {
    const [s, inFence] = lines[i]
    if (!inFence) {
      depth += (s.match(/<details/g) ?? []).length - (s.match(/<\/details>/g) ?? []).length
      const m = IMAGE.exec(s.trim())
      if (m && !depth) {
        flush()
        const [caption, end] = captionAfter(i)
        const fig = env.image(m[2], md.utils.unescapeMd(m[1]), caption)
        if (typeof fig === 'string') html(fig); else blocks.push(fig)
        i = end
        continue
      }
      buf.push(s)
      continue
    }
    if (!depth && /^```mermaid\s*$/.test(s)) {
      flush()
      const body: string[] = []
      while (lines[++i][0].trim() !== '```') body.push(lines[i][0])
      const [caption, end] = captionAfter(i)
      html(env.diagram(body.join('\n') + '\n', caption))
      i = end
      continue
    }
    buf.push(s)
  }
  flush()
  return blocks
}

/** The generated table of topics: levels, groups and rows. */
export function parseTopics(html: string): { levels: { title: string; audience: string; minutes: number | null }[]; rows: (TopicRow & { group: string; level: number })[]; groups: Group[] } {
  const levels: { title: string; audience: string; minutes: number | null }[] = []
  const rows: (TopicRow & { group: string; level: number })[] = []
  const groups: Group[] = []
  let group = ''
  for (const tr of html.matchAll(/<tr>([\s\S]*?)<\/tr>/g)) {
    const level = /<td colspan="\d+"[^>]*><b>([\s\S]*?)<\/b>([\s\S]*?)<\/td>/.exec(tr[1])
    if (level) {
      const rest = plain(level[2])
      const minutes = /about (\d+) minutes?/.exec(rest)
      levels.push({ title: plain(level[1]), audience: rest.replace(/·?\s*about \d+ minutes?/, '').replace(/^\s*·\s*/, '').trim(), minutes: minutes ? Number(minutes[1]) : null })
      continue
    }
    const h3 = /<h3>([\s\S]*?)<\/h3>/.exec(tr[1])
    if (h3) { group = plain(h3[1]); groups.push({ name: group, sub: plain(/<h8>([\s\S]*?)<\/h8>/.exec(tr[1])?.[1] ?? '') }) }
    const code = /<code>([^<]+)<\/code><\/td>\s*<td[^>]*>([\s\S]*?)<\/td>\s*<td[^>]*>([\s\S]*?)<\/td>/.exec(tr[1])
    if (code) rows.push({ code: code[1], title: plain(code[2]), answers: plain(code[3]), group, level: Math.max(0, levels.length - 1), written: /href="#/.test(code[2]) })
  }
  return { levels, rows, groups }
}

export interface ParsedPage {
  code: string; depth: Depth; weight: string; title: string; minutes: number | null
  crumbs: string[]; intro: string; lead: string; needs: LinkRef[]; needsNote: string; leads: LinkRef[]
  levels: Level[]; groups: Group[]; quiz: { says: string; truth: string }[]
}

/** `**Needs**: [A](x), [B](y). **Leads to**: ...` as two lists. */
function parseNeeds(md: ReturnType<typeof makeMarkdown>, env: Env, line: string) {
  const [needs, leads = ''] = line.split(/\*\*Leads to\*\*:?/)
  const refs = (s: string): LinkRef[] => [...s.matchAll(/\[((?:[^\]\\]|\\.)+)\]\(([^)]+)\)/g)].map((m) => ({ title: plain(md.renderInline(m[1])), href: env.link(m[2])?.href ?? null }))
  const text = needs.replace(/\*\*Needs\*\*:?/, '').trim()
  const bare = text.replace(/\[((?:[^\]\\]|\\.)+)\]\([^)]+\)/g, '').replace(/[\s,.]|and/g, '')
  return { needs: refs(text), leads: refs(leads), needsNote: bare ? md.renderInline(text) : '' }
}

export function parsePage(source: string, env: Env): ParsedPage {
  const md = makeMarkdown(env)
  const text = source.replace(/\r\n/g, '\n')
  const first = /^<!-- (\S+) \| (plan|base|deep) \| (\w) -->/.exec(text)
  if (!first) throw new Error(`${env.dir}: line 1 has no code, depth and weight`)
  const title = /^# (.+)$/m.exec(text)![1].trim()
  const crumbLine = /^`[A-Z]+-[\d.]+` .*$/m.exec(text)?.[0] ?? ''
  const crumbs = crumbLine.split('›').slice(1).map((s) => plain(s.split('·')[0].replace(/[`*]/g, '')))
  const minutes = Number(/about (\d+) minutes/.exec(crumbLine)?.[1]) || null

  const start = text.indexOf('<!-- topics -->')
  const end = text.indexOf('<!-- /topics -->')
  if (start < 0 || end < 0) throw new Error(`${env.dir}: no table of topics`)
  const topics = parseTopics(text.slice(start, end))
  const byCode = new Map(topics.rows.map((r) => [r.code, r]))

  // Head: sentence, needs and leads
  const headText = text.slice(text.indexOf(crumbLine) + crumbLine.length, text.lastIndexOf('## Topics', start))
  const paragraphs = headText.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean).filter((p) => !/^> This is the plan/.test(p))
  const needsLine = paragraphs.find((p) => p.startsWith('**Needs**') || p.startsWith('**Leads to**')) ?? ''
  const introText = paragraphs.filter((p) => p !== needsLine).join('\n\n')

  // Body: levels are `# ` and sections `## `, outside of code
  interface RawSection { head: string; lines: string[] }
  const rawLevels: { title: string; intro: string[]; sections: RawSection[] }[] = []
  const anchor = /^<a id="[^"]+"><\/a>\s*$/
  // The same for an anchor with the name that the heading after it gets anyway
  const ownAnchor = (head: string) => {
    const lines = rawLevels.at(-1)?.sections.at(-1)?.lines ?? rawLevels.at(-1)?.intro, i = lines?.findLastIndex((x) => x.trim()) ?? -1
    if (i >= 0 && lines![i].trim() === `<a id="${slugify(head.replace(/^#+ (Level \d+:\s*)?/, ''))}"></a>`) lines!.splice(i, 1)
  }
  eachLine(text.slice(end + '<!-- /topics -->'.length), (s, inFence) => {
    if (!inFence && /^##? /.test(s)) ownAnchor(s)
    if (!inFence && /^# /.test(s)) { rawLevels.push({ title: s.slice(2).trim(), intro: [], sections: [] }); return }
    if (!rawLevels.length) { if (!s.trim() || anchor.test(s)) return; rawLevels.push({ title: '', intro: [], sections: [] }) }
    const level = rawLevels.at(-1)!
    if (!inFence && /^## /.test(s)) { level.sections.push({ head: s.slice(3).trim(), lines: [] }); return }
    const section = level.sections.at(-1)
    // The anchor in front of a topic belongs to the topic after it. The site makes its own.
    if (!inFence && anchor.test(s) && /^<a id="[a-z]{2}-\d+">/.test(s)) return
    ;(section ? section.lines : level.intro).push(s)
  })

  const everything = rawLevels.flatMap((l) => l.sections)
  const named = everything.filter((s) => /People Get Wrong|Mistakes|Misconceptions/i.test(s.head)).flatMap((s) => wrongIdeas(s.lines, true))
  const quiz = (named.length ? named : everything.flatMap((s) => wrongIdeas(s.lines, false))).map(([says, truth]) => ({ says: md.renderInline(says), truth: md.renderInline(truth) }))
  const levels: Level[] = rawLevels.map((l, li) => {
    const info = topics.levels.find((t) => t.title === l.title)
    return {
      id: l.title ? slugify(l.title.replace(/^Level \d+:\s*/, '')) : 'text',
      title: l.title, tab: l.title.replace(/^Level \d+:\s*/, ''),
      number: Number(/^Level (\d+)/.exec(l.title)?.[1]) || null,
      audience: info?.audience ?? '', minutes: info?.minutes ?? null,
      intro: toBlocks(md, env, l.intro.join('\n')),
      sections: l.sections.map((s): Section => {
        const m = /^`([A-Z]{2}-\d+)`\s+(.*)$/.exec(s.head)
        const body = s.lines.join('\n').replace(/^<!--[^\n]*-->\s*$/gm, (c) => (/^<!-- (no |deepen)/.test(c) || m ? '' : c)).trim()
        const row = m ? byCode.get(m[1]) : undefined
        const titleHtml = md.renderInline(m ? m[2] : s.head)
        return {
          id: m ? m[1].toLowerCase() : slugify(plain(titleHtml)), code: m?.[1] ?? null, title: plain(titleHtml), titleHtml,
          answers: row?.answers ?? '', group: row?.group ?? '', blocks: toBlocks(md, env, body), level: li,
        }
      }),
    }
  })

  return {
    code: first[1], depth: first[2] as Depth, weight: first[3], title: plain(md.renderInline(title)), minutes, crumbs,
    intro: md.render(introText), lead: firstSentences(plain(md.renderInline(introText.split('\n\n')[0].replace(/\[\[\d+\]\]\(#r\d+\)/g, '')))),
    ...parseNeeds(md, env, needsLine), levels, groups: topics.groups.map((g) => ({ ...g, topics: topics.rows.filter((r) => r.group === g.name) })), quiz: quiz.length >= 3 ? quiz : [],
  }
}

/** The table of wrong ideas and what's true instead: [idea, truth]. It has another heading on some pages, and sometimes a third column with a link. One page has a list instead. */
function wrongIdeas(lines: string[], named: boolean): [string, string][] {
  const rows = lines.map((l) => /^\|(.+)\|\s*$/.exec(l)?.[1].split(/(?<!\\)\|/).map((c) => c.trim().replace(/\\\|/g, '|')))
  const head = rows.findIndex((r, i) => r && r.length <= 3 && (named || /^(What )?people (say|think|believe)/i.test(r[0])) && /^:?-+:?$/.test(rows[i + 1]?.[0] ?? ''))
  if (head < 0) return named ? lines.flatMap((l): [string, string][] => { const m = /^- \*\*(.+?)\*\* (.+)$/.exec(l); return m ? [[m[1], m[2]]] : [] }) : []
  const body = rows.slice(head + 2)
  const end = body.findIndex((r) => !r)
  return (end < 0 ? body : body.slice(0, end)).map((r) => [r![0], r![1]])
}

/** The start of a paragraph for the description of a page, cut at the end of a sentence. */
export function firstSentences(s: string, max = 200): string {
  const parts = s.match(/\S.*?[.!?]+(?=\s|$)/g) ?? [s]
  let out = parts[0].trim()
  for (const p of parts.slice(1)) { if ((out + ' ' + p.trim()).length > max) break; out += ' ' + p.trim() }
  return out
}

/** The steps of a slow motion. Each caption in the drawing is "3 / 8", its time and one or more lines. The `<desc>` has them too, but not in every file. */
export function motionSteps(svg: string, starts: number[]): MotionStep[] {
  const steps: MotionStep[] = []
  for (const m of svg.matchAll(/<text[^>]*>(\d+) \/ (\d+)<\/text><text[^>]*>([^<]*)<\/text>((?:<text[^>]*>[^<]*<\/text>)*)/g)) {
    const n = Number(m[1])
    if (Number(m[2]) !== starts.length || steps[n - 1]) continue
    steps[n - 1] = { at: starts[n - 1], time: plain(m[3]), text: plain(m[4].replace(/<\/text>/g, ' ')) }
  }
  if (steps.length) return steps.filter(Boolean)
  // Some drawings leave the counter out. There the last two texts of a step's group are its time and its caption.
  return [...svg.matchAll(/<g class="f f(\d+)">(.*?)<\/g>/gs)].flatMap(([, n, group]) => {
    const texts = [...group.matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((t) => t[1])
    return texts.length < 2 ? [] : [{ at: starts[Number(n)], time: plain(texts.at(-2)!), text: plain(texts.at(-1)!) }]
  })
}

/** A second kind of slow motion has one group for each step, and a keyframe rule that shows it. The first two texts of a group are its time and its caption. */
export function groupSteps(svg: string): MotionStep[] {
  const seconds = Number(/\.k0\{animation:k0 ([\d.]+)s/.exec(svg)?.[1])
  return [...svg.matchAll(/<g class="s k(\d+)[^"]*"><text[^>]*>([^<]*)<\/text><text[^>]*>([^<]*)<\/text>/g)].map(([, n, time, text]) =>
    ({ at: (Number(new RegExp(`@keyframes k${n}\\{.*?([\\d.]+)%\\{opacity:1\\}`).exec(svg)?.[1]) / 100) * seconds, time: plain(time), text: plain(text) }))
}

/** Order of reading and the arrows of "Start here" in the index of an area. */
export function parseStart(readme: string): { order: string[]; edges: [string, string][] } {
  const part = readme.slice(readme.indexOf('## Start here'), readme.indexOf('## Subjects'))
  const list = part.slice(0, part.indexOf('```'))
  const order = [...list.matchAll(/\]\(([^)]+)\/README\.md\)/g)].map((m) => m[1])
  const id = (s: string) => s.replace(/^n/, '').replace(/_(\d+)$/, '.$1').replace(/_/g, '-')
  const edges = [...part.matchAll(/^\s*(\w+) --> (\w+)\s*$/gm)].map((m): [string, string] => [id(m[1]), id(m[2])])
  return { order, edges }
}

/** The subjects of an area, from the table that the archive writes. */
export function parseIndex(readme: string) {
  const rows: { path: string; code: string; title: string; question: string; group: string; section: string }[] = []
  let group = '', section = ''
  for (const tr of readme.slice(readme.indexOf('## Subjects')).matchAll(/<tr>([\s\S]*?)<\/tr>/g)) {
    const h3 = /<h3>([\s\S]*?)<\/h3>/.exec(tr[1])
    if (h3) { group = plain(h3[1]); section = plain(/<h8>([\s\S]*?)<\/h8>/.exec(tr[1])?.[1] ?? '') }
    const m = /<code>([^<]+)<\/code><\/td>\s*<td><a href="([^"]+)\/README\.md">([\s\S]*?)<\/a><\/td>\s*<td>([\s\S]*?)<\/td>/.exec(tr[1])
    if (m) rows.push({ code: m[1], path: m[2], title: plain(m[3]), question: plain(m[4]), group, section })
  }
  return rows
}
