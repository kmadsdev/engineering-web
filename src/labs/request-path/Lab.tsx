import { useEffect, useState } from 'react'
import { Icon, Status } from '../../ui'
import { Fact, fmt, Pick, Range, useCalm, useSettled, useWide } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { lowestHit, run, SHOP, TRIPS, type Setting } from './model'

type Node = 'shoppers' | 'balancer' | 'program' | 'cache' | 'database'
type Box = [x: number, y: number, w: number, h: number]
const WIDE: Record<Node, Box> = { shoppers: [8, 118, 124, 86], balancer: [178, 118, 124, 86], program: [348, 92, 164, 138], cache: [610, 14, 202, 108], database: [610, 170, 202, 142] }
const TALL: Record<Node, Box> = { shoppers: [8, 8, 158, 78], balancer: [194, 8, 158, 78], program: [76, 126, 208, 122], cache: [8, 306, 154, 126], database: [186, 306, 166, 168] }
const NAMES: Record<Node, string> = { shoppers: 'Shoppers', balancer: 'Load balancer', program: 'Programs', cache: 'Cache', database: 'Database' }

export default function RequestPath({ onSolved }: LabProps) {
  const [s, set] = useState<Setting>({ reads: 100_000, hit: 0.99, programs: 24, cache: true })
  const [box, wide] = useWide()
  const calm = useCalm()
  const r = run(s)
  const low = lowestHit(s.reads)
  const point = Math.round(s.hit * 100)
  useSettled(s.cache && r.programBusy <= 1 && low > 0 && (point === low || point === low - 1), () => onSolved(
    `At ${fmt(s.reads)} questions a second the database keeps up down to ${low} % hits. One point below it, people are refused. Each point is worth ${fmt(s.reads / 100)} questions a second to the database, so watch the misses and not the ratio.`))

  // One request, step by step
  const [kind, setKind] = useState<'hit' | 'miss'>('miss')
  const trips = TRIPS[s.cache ? kind : 'off']
  const [at, setAt] = useState(-1)
  const [playing, setPlaying] = useState(false)
  useEffect(() => { setAt(-1); setPlaying(false) }, [kind, s.cache])
  useEffect(() => {
    if (!playing) return
    const t = setTimeout(() => { if (at + 1 >= trips.length) setPlaying(false); else setAt(at + 1) }, at < 0 ? 100 : 900 + trips[at].ms * 900)
    return () => clearTimeout(t)
  }, [playing, at, trips])
  const hop = at >= 0 ? trips[at] : null
  const clock = trips.slice(0, at + 1).reduce((n, t) => n + t.ms, 0)

  const B = wide ? WIDE : TALL
  const [vw, vh] = wide ? [820, 326] : [360, 486]
  const line = (a: Node, b: Node) => {
    const [ax, ay, aw, ah] = B[a], [bx, by, bw, bh] = B[b]
    if (!wide && (b === 'program' || a === 'program')) {
      const x0 = a === 'program' ? ax + aw / 2 + (b === 'cache' ? -40 : 40) : ax + aw / 2, x1 = b === 'program' ? bx + bw / 2 + 40 : bx + bw / 2
      return `M${x0} ${ay + ah}C${x0} ${(ay + ah + by) / 2} ${x1} ${(ay + ah + by) / 2} ${x1} ${by}`
    }
    const y0 = ay + ah / 2 + (a === 'program' ? (b === 'cache' ? -26 : 26) : 0), y1 = by + bh / 2, m = (ax + aw + bx) / 2
    return `M${ax + aw} ${y0}C${m} ${y0} ${m} ${y1} ${bx} ${y1}`
  }
  const edges: { a: Node; b: Node; rate: number; text: string; bad?: boolean }[] = [
    { a: 'shoppers', b: 'balancer', rate: s.reads, text: '' }, { a: 'balancer', b: 'program', rate: r.inside, text: '', bad: r.programBusy > 1 },
    ...(s.cache ? [{ a: 'program' as Node, b: 'cache' as Node, rate: r.inside, text: '' }] : []), { a: 'program', b: 'database', rate: r.misses, text: '', bad: r.full },
  ]
  const lit = (n: Node) => hop && (hop.from === n || hop.to === n)
  /** What this one shopper has waited for a box until now. */
  const spent = (n: Node) => trips.slice(0, at + 1).reduce((sum, t) => sum + (t.to === n ? t.ms : 0), 0)
  const N = ({ id, lines, bad, children }: { id: Node; lines: string[]; bad?: boolean; children?: React.ReactNode }) => {
    const [x, y, w, h] = B[id]
    return <g className={`node${bad ? ' bad' : ''}${lit(id) ? ' lit' : ''}`} transform={`translate(${x} ${y})`}><rect width={w} height={h} rx="10" /><text x="12" y="22" className="t">{NAMES[id]}</text>{lines.map((l, i) => <text key={i} x="12" y={41 + i * 17}>{l}</text>)}{children}{spent(id) > 0 && <g className="spent" transform={`translate(${w - 76} -11)`}><rect width="66" height="22" rx="11" /><text x="33" y="15.5">{fmt(spent(id), 2)} ms</text></g>}</g>
  }
  const cores = Math.round(Math.min(SHOP.cores, r.cores))
  return (
    <div className="lab-grid path" ref={box}>
      <div className="lab-stage">
        <svg className="net" viewBox={`0 0 ${vw} ${vh}`} role="img" aria-label={`${fmt(s.reads)} questions a second. ${fmt(r.misses)} of them go to the database, which can answer ${fmt(SHOP.limit)}. ${r.refused ? `${fmt(r.refused)} are refused.` : 'Nobody is refused.'}`}>
          {edges.map((e) => { const on = hop && hop.from === e.a && hop.to === e.b; const d = line(e.a, e.b)
            return <g key={e.a + e.b} className={`edge${e.bad ? ' bad' : ''}${on ? ' lit' : ''}`}><path d={d} style={{ strokeWidth: 1.5 + 7 * Math.sqrt(Math.min(1, e.rate / 200_000)) }} />{e.rate > 0 && !calm && !hop && <path className="flow" d={d} style={{ animationDuration: `${Math.max(0.35, 2.4 - 0.5 * Math.log10(e.rate))}s` }} />}{on && <circle r="7" className="ball"><animateMotion key={at} dur={calm ? '0.01s' : `${0.5 + hop.ms * 0.5}s`} path={d} keyPoints="0;1;0" keyTimes="0;.5;1" calcMode="linear" fill="freeze" /></circle>}</g> })}
          <N id="shoppers" lines={[`${fmt(s.reads)}/s`, 'ask for a price']} />
          <N id="balancer" lines={['gives each one', 'to a program']} />
          <N id="program" bad={r.programBusy > 1} lines={[`${s.programs} copies, ${fmt(r.programBusy * 100)} % busy`]}>{Array.from({ length: s.programs }, (_, i) => <rect key={i} className="cell on" x={12 + (i % 10) * (wide ? 14 : 18)} y={52 + Math.floor(i / 10) * 16} width="11" height="12" rx="2" />)}</N>
          <g className={s.cache ? '' : 'off'}><N id="cache" lines={s.cache ? [`${point} of 100 answered`, `${fmt(r.hits)}/s`] : ['switched off']} />{s.cache && <g transform={`translate(${B.cache[0] + 12} ${B.cache[1] + 78})`}><rect className="bar" width={B.cache[2] - 24} height="8" rx="4" /><rect className="bar-on ok" width={(B.cache[2] - 24) * s.hit} height="8" rx="4" /></g>}</g>
          <N id="database" bad={r.full} lines={[`${fmt(r.misses)}/s come`, `needs ${fmt(r.cores, r.cores < 10 ? 1 : 0)} cores, has 24`]}>{Array.from({ length: SHOP.cores }, (_, i) => <rect key={i} className={`cell${i < cores ? (r.full ? ' hot' : ' on') : ''}`} x={12 + (i % (wide ? 12 : 8)) * (wide ? 15 : 18)} y={(wide ? 70 : 72) + Math.floor(i / (wide ? 12 : 8)) * 17} width="12" height="13" rx="2" />)}
            <text x="12" y={wide ? 124 : 144} className="verdict">{r.full ? 'gives up' : r.busy === 1 ? 'at its limit' : r.busy > 0.8 ? 'nearly full' : 'keeps up'}</text></N>
        </svg>
        <dl className="lab-facts">
          <Fact name="Sent away" state={r.refused ? 'bad' : 'ok'} note={r.refused ? `${fmt(r.refused)} a second` : 'everybody gets an answer'}>{fmt(r.refusedShare * 100, r.refused && r.refusedShare < 0.1 ? 1 : 0)} of 100</Fact>
          <Fact name="Wait on average" note={r.mean === null ? 'for those who get in. The database is full, so each waits for a free core' : `a miss ${fmt(r.missTime + r.wait!, 2)} ms`}>{r.mean === null ? 'long' : `${fmt(r.mean, 2)} ms`}</Fact>
          <Fact name="Database" state={r.full ? 'bad' : r.busy > 0.8 ? 'warn' : 'ok'} note="of its 24 cores">{fmt(r.busy * 100)} %</Fact>
        </dl>
      </div>
      <div className="lab-controls">
        <Range label="Hits in the cache" value={point} min={0} max={100} show={s.cache ? `${point} %` : 'cache is off'} onChange={(v) => set({ ...s, cache: true, hit: v / 100 })} />
        <Range label="Questions a second" value={s.reads / 1000} min={5} max={200} step={5} show={fmt(s.reads)} onChange={(v) => set({ ...s, reads: v * 1000 })} />
        <Range label="Copies of the program" value={s.programs} min={2} max={40} show={String(s.programs)} hint="Each answers 5,000 a second. That number is chosen for this lab." onChange={(v) => set({ ...s, programs: v })} />
        <div className="hero-row flat"><button type="button" className="button" aria-pressed={!s.cache} onClick={() => set({ ...s, cache: !s.cache })}>{s.cache ? 'Switch the cache off' : 'Switch the cache on'}</button><button type="button" className="button quiet" onClick={() => set({ reads: 100_000, hit: 0.99, programs: 24, cache: true })}>Start again</button></div>
        <p className="lab-says" aria-live="polite">{r.full ? <><Status kind="bad">The database gives up.</Status> {fmt(r.misses)} questions a second reach it, and it can answer {fmt(SHOP.limit)}. The shop sends the rest away, so that the line doesn’t grow without end.</> : r.programBusy > 1 ? <><Status kind="bad">Too few copies of the program.</Status> They can’t take all the questions. Add copies.</> : <Status kind="ok">Everybody is served.</Status>}</p>
      </div>
      <div className="replay">
        <LabHeading>Follow one shopper</LabHeading>
        <div className="replay-bar">
          {s.cache && <Pick label="The price is" value={kind} options={[['miss', 'not in the cache'], ['hit', 'in the cache']]} onChange={setKind} />}
          <div className="motion-buttons">
            <button type="button" className="round" aria-label="One step back" disabled={at < 0} onClick={() => { setPlaying(false); setAt(at - 1) }}><Icon name="prev" /></button>
            <button type="button" className="button primary" onClick={() => { if (!playing && at + 1 >= trips.length) setAt(-1); setPlaying(!playing) }}><Icon name={playing ? 'pause' : 'play'} />{playing ? 'Pause' : 'Play'}</button>
            <button type="button" className="round" aria-label="One step forward" disabled={at + 1 >= trips.length} onClick={() => { setPlaying(false); setAt(at + 1) }}><Icon name="next" /></button>
          </div>
        </div>
        <ol className="hops">{trips.map((t, i) => <li key={i}><button type="button" aria-current={i === at ? 'step' : undefined} data-past={i < at ? '' : undefined} onClick={() => { setPlaying(false); setAt(i) }}><b>{t.label}</b><span>to the {t.to}</span><code>{fmt(t.ms, 2)} ms</code></button></li>)}
          <li className="sum"><span>so far</span><code>{fmt(clock, 2)} ms</code></li></ol>
        <div className="inspect" aria-live="polite">{hop ? <><pre>{hop.carries}</pre><p>{hop.why}</p></> : <p className="note">Press Play, or choose a step to see what it carries.</p>}</div>
      </div>
    </div>
  )
}
