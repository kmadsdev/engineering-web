// Copies the areas of src/areas.ts from the archive into content/. The archive is the only source of what a reader sees.
// Run: pnpm sync   (ARCHIVE_DIR says where the archive is, default ../../..)
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { basename, dirname, extname, join, relative, resolve } from 'node:path'
import { AREAS } from '../src/areas.ts'
import { mermaidBlocks, mermaidHash } from './lib/parse.ts'

const archive = resolve(process.env.ARCHIVE_DIR ?? '../../..')
const out = resolve('content')
const PROGRAMS = new Set(['.py', '.sql', '.sh', '.txt', '.c', '.cpp', '.h', '.csv', '.json', '.js', '.mjs', '.ts', '.html', '.conf', '.yaml', '.tsv', '.svg', '.lua', '.go', '.java', '.md'])
const PHOTOS = new Set(['.jpg', '.jpeg', '.png'])
const PHOTO_WIDTHS = [720, 1152]

function walk(dir: string): string[] {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
    e.name.startsWith('.') || e.name === '__pycache__' || e.name === 'tmp' ? [] : e.isDirectory() ? walk(join(dir, e.name)) : [join(dir, e.name)])
}

if (!existsSync(join(archive, 'map.yaml'))) throw new Error(`No archive at ${archive}: set ARCHIVE_DIR`)

const before = new Map<string, number>()
if (existsSync(out)) for (const f of walk(out)) before.set(relative(out, f), statSync(f).size)

const keep = new Set<string>()
const write = (rel: string, data: string | Buffer) => {
  keep.add(rel)
  const to = join(out, rel)
  if (existsSync(to) && readFileSync(to).equals(Buffer.from(data))) return
  mkdirSync(dirname(to), { recursive: true })
  writeFileSync(to, data)
}

const diagrams = new Map<string, string>()
const photos: { from: string; rel: string }[] = []
const depths: Record<string, number> = {}
const oddFiles: string[] = []

for (const area of AREAS) {
  for (const file of walk(join(archive, area.slug))) {
    const rel = relative(archive, file)
    const ext = extname(file)
    if (basename(file) === 'draw.py' || ext === '.yaml') continue
    if (PHOTOS.has(ext)) photos.push({ from: file, rel })
    else if (PROGRAMS.has(ext)) write(rel, readFileSync(file))
    else oddFiles.push(rel)
    if (basename(file) === 'README.md') {
      const text = readFileSync(file, 'utf8')
      const depth = /^<!-- \S+ \| (\w+)/.exec(text)?.[1]
      if (depth) depths[depth] = (depths[depth] ?? 0) + 1
      if (rel.split('/').length > 2) for (const m of mermaidBlocks(text)) diagrams.set(mermaidHash(m), m)
    }
  }
}

// Photos become WebP in two widths. A photo is only converted again if its file changed.
if (photos.length) {
  const { default: sharp } = await import('sharp')
  const stampFile = join(out, 'photos.json')
  const stamps: Record<string, { from: string; w: number; h: number; widths: number[] }> = existsSync(stampFile) ? JSON.parse(readFileSync(stampFile, 'utf8')) : {}
  const { createHash } = await import('node:crypto')
  const next: typeof stamps = {}
  for (const p of photos) {
    const data = readFileSync(p.from)
    const from = createHash('sha256').update(data).digest('hex').slice(0, 16)
    const base = p.rel.replace(/\.\w+$/, '')
    const old = stamps[p.rel]
    if (old?.from === from && old.widths.every((w) => existsSync(join(out, `${base}.${w}.webp`)))) {
      next[p.rel] = old
      old.widths.forEach((w) => keep.add(`${base}.${w}.webp`))
      continue
    }
    const meta = await sharp(data).metadata()
    const widths = PHOTO_WIDTHS.filter((w) => w < meta.width).concat(meta.width <= 1152 ? [meta.width] : [])
    const list = [...new Set(widths)]
    for (const w of list) write(`${base}.${w}.webp`, await sharp(data).resize(w).webp({ quality: 74, effort: 6 }).toBuffer())
    next[p.rel] = { from, w: meta.width, h: meta.height, widths: list }
  }
  write('photos.json', JSON.stringify(Object.fromEntries(Object.entries(next).sort()), null, 1) + '\n')
}

// Mermaid diagrams become SVG, one light and one dark, with the version of Mermaid that the archive uses.
const missing = [...diagrams].filter(([h]) => !existsSync(join(out, `mermaid/${h}.dark.svg`)) || !existsSync(join(out, `mermaid/${h}.light.svg`)))
if (missing.length) {
  const lib = resolve('node_modules/mermaid/dist/mermaid.min.js')
  const { chromium } = await import('playwright-core')
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN })
  const { mermaidTheme } = await import('./lib/figures.ts')
  try {
    for (const mode of ['light', 'dark'] as const) {
      const page = await browser.newPage()
      await page.setContent('<!doctype html><body></body>')
      await page.addScriptTag({ path: lib })
      for (const [hash, text] of missing) {
        const svg = await page.evaluate(async ([id, src, config]) => {
          const m = (globalThis as any).mermaid
          m.initialize(config)
          return (await m.render(id, src)).svg as string
        }, [`m${hash}`, text, mermaidTheme(mode)] as const)
        // An image has no width of its own if it says 100 %. It gets the size of its viewBox.
        const [, , w, h] = /viewBox="([^"]+)"/.exec(svg)![1].split(/\s+/).map(Number)
        write(`mermaid/${hash}.${mode}.svg`, svg.replace(/<svg([^>]*)>/, (_, a: string) =>
          `<svg${a.replace(/ (width|height|style)="[^"]*"/g, '')} width="${Math.ceil(w)}" height="${Math.ceil(h)}">`).replace(/<br>/g, '<br/>'))
      }
      await page.close()
    }
  } finally { await browser.close() }
}
for (const h of diagrams.keys()) { keep.add(`mermaid/${h}.light.svg`); keep.add(`mermaid/${h}.dark.svg`) }

for (const f of before.keys()) if (!keep.has(f)) rmSync(join(out, f))
const added = [...keep].filter((f) => !before.has(f)).length
const gone = [...before.keys()].filter((f) => !keep.has(f)).length
console.log(`content/: ${keep.size} files, ${added} new, ${gone} removed. Pages: ${JSON.stringify(depths)}. ${diagrams.size} diagrams, ${missing.length} drawn now. ${photos.length} photos.`)
if (oddFiles.length) console.log(`Not copied, unknown kind: ${oddFiles.join(', ')}`)
