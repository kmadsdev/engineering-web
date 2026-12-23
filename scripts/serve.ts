// Serves dist/ the way GitHub Pages does: /a is a.html, a folder without a file is sent to /a/, everything else is 404.html.
import { existsSync, readFileSync, statSync } from 'node:fs'
import { createServer } from 'node:http'
import { extname, join, normalize } from 'node:path'
import { gzipSync } from 'node:zlib'

const TYPES: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml' }
const isFile = (f: string) => existsSync(f) && statSync(f).isFile()

export function serve(port: number, base = (process.env.SITE_BASE ?? '').replace(/\/+$/, ''), root = 'dist') {
  const server = createServer((req, res) => {
    const path = normalize(decodeURIComponent(new URL(req.url!, 'http://x').pathname))
    const rel = base && path.startsWith(base) ? path.slice(base.length) : base ? '/404-outside' : path
    const f = join(root, rel)
    let file = isFile(f) ? f : isFile(`${f}.html`) && !rel.endsWith('/') ? `${f}.html` : rel.endsWith('/') && isFile(join(f, 'index.html')) ? join(f, 'index.html') : ''
    if (!file && existsSync(join(f, 'index.html'))) { res.writeHead(301, { location: `${path}/` }).end(); return }
    const status = file ? 200 : 404
    file ||= join(root, '404.html')
    const type = TYPES[extname(file)] ?? 'text/plain; charset=utf-8'
    const zip = !/webp|woff2/.test(type)
    const data = readFileSync(file)
    res.writeHead(status, { 'content-type': type, 'cache-control': 'max-age=600', ...(zip ? { 'content-encoding': 'gzip' } : {}) }).end(zip ? gzipSync(data) : data)
  })
  return new Promise<{ url: string; close(): void }>((ok) => server.listen(port, '127.0.0.1', () => ok({ url: `http://127.0.0.1:${(server.address() as { port: number }).port}${base}`, close: () => server.close() })))
}
if (import.meta.main) console.log(`${(await serve(Number(process.env.PORT ?? 4173))).url}/`)
