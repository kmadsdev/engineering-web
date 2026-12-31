// Colors for code, made while the site is built. A reader downloads no highlighter.
import { createCssVariablesTheme, createHighlighter } from 'shiki'
import { esc } from './parse.ts'

const LANGS = ['python', 'sql', 'json', 'bash', 'c', 'cpp', 'ini', 'lua', 'nginx', 'javascript', 'typescript', 'yaml', 'http', 'go', 'java', 'hcl', 'html', 'css', 'toml', 'diff', 'swift', 'csharp', 'objective-c', 'rust']
const ALIAS: Record<string, string> = { py: 'python', sh: 'bash', shell: 'bash', conf: 'ini', js: 'javascript', ts: 'typescript', yml: 'yaml', h: 'c', cs: 'csharp', rs: 'rust', objc: 'objective-c' }

export async function makeHighlighter() {
  const theme = createCssVariablesTheme({ name: 'console', variablePrefix: '--c-', fontStyle: false })
  const shiki = await createHighlighter({ themes: [theme], langs: LANGS })
  return (source: string, lang: string): string => {
    const name = ALIAS[lang] ?? lang
    const text = source.replace(/\n$/, '')
    if (!LANGS.includes(name)) return text.split('\n').map((l) => (l.startsWith('$ ') ? `<span class="cmd">${esc(l)}</span>` : esc(l))).join('\n')
    const html = shiki.codeToHtml(text, { lang: name, theme: 'console' })
    return html.replace(/^<pre[^>]*><code>|<\/code><\/pre>$/g, '').replaceAll('<span class="line">', '').replace(/<\/span>(?=\n|$)/g, '')
      .replace(/<span style="color:var\(--c-foreground\)">([^<]*)<\/span>/g, '$1')
      .replace(/ style="color:var\(--c-token-([a-z-]+)\)"/g, (_, t: string) => ` class="k-${t}"`)
  }
}
