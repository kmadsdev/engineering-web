import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import { darkColor, darkSvg } from '../scripts/lib/figures'
import { firstSentences, mermaidBlocks, groupSteps, makeMarkdown, motionSteps, parsePage, parseStart, plain, type Env } from '../scripts/lib/parse'
import { options } from '../src/quiz'
import { find, type Entry } from '../src/search'

const env: Env = {
  dir: 'system-design/a/b',
  link: (href) => (href.startsWith('#') ? { href, kind: 'anchor' } : /^https?:/.test(href) ? { href, kind: 'web' } : href.includes('system-design') || href.startsWith('../') && !href.startsWith('../../../') ? { href: `/x/${href.split('#')[1] ?? ''}`, kind: 'page' } : null),
  image: (src, alt, caption) => `<figure data-src="${src}" data-alt="${alt}">${caption}</figure>`,
  diagram: (_, caption) => `<figure class="diagram">${caption}</figure>`,
  code: (s, lang) => `<pre data-lang="${lang}">${s}</pre>`,
}
const html = (p: ReturnType<typeof parsePage>) => p.levels.flatMap((l) => l.sections.flatMap((s) => s.blocks.map((b) => (b.t === 'html' ? b.html : '')))).join('')

const PAGE = `<!-- AD-07.99 | deep | S -->
# Tea & Biscuits
\`AD-07.99\` [System Design](../../README.md) › Kitchen › Hot Drinks · about 12 minutes

A pot costs $5 and a cup $2. It's cheap. [[1]](#r1)

**Needs**: [Water](../water/README.md), [Fire](../../../physics/fire/README.md). **Leads to**: [Milk](../milk/README.md#mi-02).

## Topics
<!-- topics -->
<table><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <tr><td rowspan="2"><h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Pot & Cup</a></td><td>Why a pot</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Lid</a></td><td>Why a lid</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <tr><td rowspan="1"><h3>Reference</h3></td><td><code>RF-03</code></td><td><a href="#rf-03">What People Get Wrong</a></td><td>Three</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A kitchen.

<a id="id-01"></a>
## \`ID-01\` Pot & Cup
<!-- The Idea | A scene | Why a pot -->
It costs $5, and $6 with a lid.

![A pot \\[full\\]](./figures/pot.svg)
*Figure 1: The pot. By [me](https://example.org).*

\`\`\`python
# not a heading
## neither is this
\`\`\`

<a id="id-02"></a>
## \`ID-02\` Lid
See [Fire](../../../physics/fire/README.md#fi-01) and [Milk](../milk/README.md#mi-02).

<details><summary>Answer</summary>

**Yes**, with \`code\`.

\`\`\`text
$ boil
\`\`\`
</details>

# Reference
To look up.

<a id="rf-03"></a>
## \`RF-03\` What People Get Wrong
| What people say | What is true |
|---|---|
| "One" | first \\| second |
| "Two" | two |
| "Three" | three |
`
describe('the dialect of the archive', () => {
  const p = parsePage(PAGE, env)
  it('reads the head', () => {
    expect(p).toMatchObject({ code: 'AD-07.99', depth: 'deep', title: 'Tea & Biscuits', minutes: 12, crumbs: ['Kitchen', 'Hot Drinks'] })
    expect(p.needs).toEqual([{ title: 'Water', href: '/x/' }, { title: 'Fire', href: null }])
    expect(p.leads).toEqual([{ title: 'Milk', href: '/x/mi-02' }])
  })
  it('leaves dollars alone', () => { expect(p.intro).toContain('A pot costs $5 and a cup $2.'); expect(html(p)).toContain('It costs $5, and $6 with a lid.') })
  it('takes levels, topics and what they answer', () => {
    expect(p.levels.map((l) => [l.tab, l.number, l.minutes])).toEqual([['The idea', 1, 8], ['Reference', null, 2]])
    expect(p.levels[0].sections.map((s) => [s.id, s.title, s.answers, s.group])).toEqual([['id-01', 'Pot & Cup', 'Why a pot', 'The Idea'], ['id-02', 'Lid', 'Why a lid', 'The Idea']])
  })
  it('does not take a comment in code for a heading', () => expect(html(p)).toContain('## neither is this'))
  it('keeps the description of a picture and puts its caption below', () => expect(html(p)).toMatch(/data-alt="A pot \[full\]">Figure 1: The pot\. By <a href="https:\/\/example\.org"/))
  it('has no dead link to an area that is not on the site', () => { expect(html(p)).toContain('class="offsite" title="not on the site yet">Fire'); expect(html(p)).toContain('<a href="/x/mi-02">Milk</a>') })
  it('renders Markdown inside a box with an answer', () => expect(html(p)).toMatch(/<summary>Answer<\/summary>[\s\S]*<strong>Yes<\/strong>[\s\S]*\$ boil[\s\S]*<\/details>/))
  it('makes questions from the table of mistakes', () => expect(p.quiz).toEqual([{ says: '&quot;One&quot;', truth: 'first | second' }, { says: '&quot;Two&quot;', truth: 'two' }, { says: '&quot;Three&quot;', truth: 'three' }]))
  it('reads the table with three columns, under another heading, and as a list', () => {
    const quiz = (body: string) => parsePage(PAGE.slice(0, PAGE.indexOf('<!-- /topics -->') + 16) + '\n\n# Reference\n' + body, env).quiz.map((q) => [q.says, q.truth])
    const three = [['A', 'a'], ['B', 'b'], ['C', 'c']]
    expect(quiz('## `RF-01` Common Mistakes\n| People think | In truth | Where |\n|---|---|---|\n| A | a | x |\n| B | b | y |\n| C | c | z |\n\n| Other | table |\n|---|---|\n| D | d |')).toEqual(three)
    expect(quiz('## `RF-01` Common Misconceptions\n| People say | In fact |\n|---|---|\n| A | a |\n| B | b |\n| C | c |')).toEqual(three)
    expect(quiz('## `RF-01` What People Get Wrong\n- **A** a\n- **B** b\n- **C** c')).toEqual(three)
  })
})
describe('small helpers', () => {
  it('reads the steps of a slow motion', () => {
    const svg = '<g class="an a1"><text x="1">1 / 2</text><text class="m">0.0 ms</text><text>Ana asks.</text><text>And waits.</text></g><g><text x="1">2 / 2</text><text class="m">2.5 ms</text><text>Done &amp; over.</text></g>'
    expect(motionSteps(svg, [0, 4])).toEqual([{ at: 0, time: '0.0 ms', text: 'Ana asks. And waits.' }, { at: 4, time: '2.5 ms', text: 'Done & over.' }])
  })
  it('finds every slow motion of the archive complete', () => {
    const svg = readFileSync('content/system-design/caching-strategies/cache-aside/figures/race.svg', 'utf8')
    expect(motionSteps(svg, /data-starts="([^"]+)"/.exec(svg)![1].split(',').map(Number))).toHaveLength(8)
  })
  it('reads a slow motion without a counter in its captions', () => {
    const svg = readFileSync('content/data-structures-algorithms/graph-algorithms/shortest-paths/figures/slow-motion.svg', 'utf8')
    const steps = motionSteps(svg, /data-starts="([^"]+)"/.exec(svg)![1].split(',').map(Number))
    expect(steps).toHaveLength(9)
    expect(steps[8]).toEqual({ at: 40, time: 'minute 17', text: 'Hospital is circled at 17. It\'s the goal: done.' })
  })
  it('reads the reading path', () => {
    const s = parseStart('## Start here\n[A](x/a/README.md) → [B](x/b/README.md)\n```mermaid\n nAD_07_01 --> nAD_07_04\n```\n## Subjects')
    expect(s).toEqual({ order: ['x/a', 'x/b'], edges: [['AD-07.01', 'AD-07.04']] })
  })
  it('turns HTML into text', () => expect(plain('<b>a</b> &amp; &lt;b&gt;')).toBe('a & <b>'))
  it('cuts at the end of a sentence', () => expect(firstSentences('One. Two is 1.5 long. Three.', 22)).toBe('One. Two is 1.5 long.'))
  it('finds diagrams', () => expect(mermaidBlocks('a\n```mermaid\nflowchart LR\n```\n')).toEqual(['flowchart LR\n']))
  it('makes white dark and keeps white text on a colored box', () => {
    expect(darkColor('#fff')).toBe('#161d26')
    expect(darkSvg('<rect fill="#fff"/><text fill="#fff">a</text>')).toBe('<rect fill="#161d26"/><text fill="#ffffff">a</text>')
  })
  it('puts the right answer among three different ones', () => {
    for (let n = 3; n < 12; n++) for (let i = 0; i < n; i++) { const o = options(n, i); expect(o).toHaveLength(3); expect(new Set(o).size).toBe(3); expect(o).toContain(i); expect(Math.max(...o)).toBeLessThan(n) }
  })
  it('drops an anchor that has the name of the heading after it, and keeps others', () => {
    const p = parsePage(PAGE.replace('# Reference\n', '<a id="reference"></a>\n# Reference\n<a id="reference-machine"></a>\n## Reference machine\nA stove.\n\n<a id="other"></a>\n## Reference pot\nA pot.\n'), env)
    expect(JSON.stringify(p.levels)).not.toMatch(/<a id=\\"reference/)
    expect(JSON.stringify(p.levels)).toContain('<a id=\\"other')
  })
  it('finds a subject before its topics, and finished pages first', () => {
    const e = (title: string, depth: Entry['depth'], code: string): Entry => ({ path: `subjects/cloud/${title}`, title, code, depth, question: '', topics: [{ id: 'aa-01', title: `${title} basics`, answers: '' }] })
    const list = [e('Zones old', 'plan', 'NW-13.02'), e('Zones', 'deep', 'NW-13.03')]
    expect(find(list, 'zones')[0].title).toBe('Zones')
    expect(find(list, '13.02')[0].title).toBe('Zones old')
    expect(find(list, 'nothing')).toEqual([])
  })
  it('searches for words with signs in them', () => {
    const list: Entry[] = [{ path: 'subjects/system-design/cache-aside', title: 'Cache-Aside', code: 'AD-07.73', depth: 'deep', question: '', topics: [{ id: 'rr-10', title: 'Stale-Set Race', answers: '' }, { id: 'rr-11', title: 'Lease Tokens', answers: '' }] }]
    expect(find(list, 'stale-set race')[0].title).toBe('Stale-Set Race')
    expect(find(list, 'set')[0].title).toBe('Stale-Set Race')
    for (const q of ['c++', '(', '[a', 'a.b*', '\\', '-', '$^']) expect(() => find(list, q)).not.toThrow()
  })
  it('reads a slow motion that has one group for each step', () => {
    const svg = readFileSync('content/networking/routing/bgp-autonomous-systems/figures/slowmo.svg', 'utf8'), steps = groupSteps(svg)
    expect(steps).toHaveLength(11)
    expect(steps[0]).toEqual({ at: 0, time: '0 s', text: 'Arden announces Salt Bay to Brook and Fenn.' })
    expect(steps[4].time).toBe('1 hour later: 0 s')
    for (const [i, x] of steps.entries()) expect(x.at).toBeCloseTo((i * 37.4) / 11, 1)
  })
  it('keeps a short name with signs and a logarithm in one piece', () => {
    const md = makeMarkdown(env)
    for (const a of ['-O2', 'std::priority_queue', 'count(birds)']) expect(md.renderInline(`\`${a}\``), a).toContain('class="name"')
    expect(md.renderInline('`cc -O2 -o fast main`')).toBe('<code>cc <span class="name">-O2</span> <span class="name">-o</span> fast main</code>')
    for (const a of ['x > 0', '& 0xff', 'a - b', 'SELECT 1']) expect(md.renderInline(`\`${a}\``), a).toBe(`<code class="name">${a.replace('&', '&amp;').replace('>', '&gt;')}</code>`)
    // A plain word of up to 12 signs is one piece too, a longer one may break
    expect(md.renderInline('`Context`')).toBe('<code class="name">Context</code>')
    expect(md.renderInline('`compare_exchange_weak`')).toBe('<code>compare_exchange_weak</code>')
    for (const a of ['a', 'n', 'SELECT name FROM guests', `x.${'y'.repeat(40)}`]) expect(md.renderInline(`\`${a}\``), a).not.toContain('class=')
    expect(md.renderInline('About ⌊log₂ 11⌋ and n log n looks, in a log of a day')).toBe('About ⌊log₂\u00a011⌋ and n log\u00a0n looks, in a log of a day')
  })
  it('keeps an address in one piece, and nothing else', () => {
    const md = makeMarkdown(env), whole = (s: string) => md.renderInline(`\`${s}\``).includes('class="whole"')
    for (const a of ['10.20.7.192/26', '2001:0db8:0000:0000:00a0:0000:0000:0001', '02:00:5e:10:00:01', '192.0.2.1:443', 'fe80::1']) expect(whole(a), a).toBe(true)
    for (const a of ['ip route add', 'net.ipv4.tcp_wmem', '0.5', 'a', 'www.photos.example']) expect(whole(a), a).toBe(false)
  })
})
