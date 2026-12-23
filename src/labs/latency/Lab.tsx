import { useState } from 'react'
import { Status } from '../../ui'
import { fmt, Pick, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { FEELS, FIRST, human, LADDER, request, show, showHuman, type Choice } from './model'

const KIND = { trip: 1, work: 3, queue: 2, transfer: 5 } as const
const KINDS = { trip: 'Trip', work: 'Work', queue: 'Waiting in line', transfer: 'Many bytes' } as const

export default function Latency({ onSolved }: LabProps) {
  const [slow, setSlow] = useState(false)
  const [scale, setScale] = useState<'log' | 'true'>('log')
  const [c, set] = useState<Choice>(FIRST)
  const r = request(c)
  const max = LADDER.at(-1)!.ns
  const width = (ns: number) => (scale === 'log' ? (Math.log10(ns) + 0.3) / (Math.log10(max) + 0.3) : ns / max) * 100
  const [tried, setTried] = useState(0)
  const pick = (x: Partial<Choice>) => { set({ ...c, ...x }); setTried(tried + 1) }
  useSettled(r.total < FEELS, () => onSolved(`${fmt(r.total, 1)} ms, so Lia feels no delay. Only the place of the servers could do that. With the servers in Virginia the way alone takes 138 ms, whatever you change in the program.`))
  const line = Math.max(r.total, 160)
  let sum = 0
  return (
    <div className="latency">
      <LabHeading>One scale for every wait</LabHeading>
      <div className="lab-row">
        <Pick label="Scale" value={scale} options={[['log', 'Each step × 10'], ['true', 'True to size']]} onChange={setScale} />
        <Pick label="Time" value={slow ? 'human' : 'real'} options={[['real', 'Real'], ['human', 'If the first took 1 second']]} onChange={(v) => setSlow(v === 'human')} />
      </div>
      <ol className="ladder">{LADDER.map((x) => <li key={x.name}><span>{x.name}</span><div className="tor-track"><i style={{ left: 0, width: `${Math.max(0.15, width(x.ns))}%` }} /></div><b>{slow ? showHuman(human(x.ns)) : show(x.ns)}</b></li>)}</ol>
      <p className="note">{scale === 'true' ? 'True to size only the last rows can be seen. That’s why the other scale exists: each step to the right is ten times as long.' : slow ? 'If the nearest memory took one second, an answer from another continent would take almost six years.' : 'The first row is 180 million times as fast as the last.'}</p>

      <LabHeading>Build a request</LabHeading>
      <p>Lia is in Brazil and opens her feed. Change how the app works until the answer is there in under {FEELS} ms. Below that, a person feels no delay.</p>
      <div className="lab-row">
        <Pick label="Servers" value={c.place} options={[['virginia', 'Virginia'], ['saopaulo', 'São Paulo']]} onChange={(place) => pick({ place })} />
        <Pick label="20 posts from the cache" value={c.posts} options={[['single', '60 questions'], ['batch', 'One question']]} onChange={(posts) => pick({ posts })} />
        <Pick label="Five more services" value={c.calls} options={[['none', 'None'], ['row', 'In a row'], ['side', 'At once']]} onChange={(calls) => pick({ calls })} />
        <Pick label="Program" value={c.work} options={[['full', 'As it is'], ['half', 'Twice as fast']]} onChange={(work) => pick({ work })} />
        <Pick label="Answer" value={c.answer} options={[['plain', '40 KB'], ['packed', 'Packed to 10 KB']]} onChange={(answer) => pick({ answer })} />
      </div>
      <div className="total" aria-live="polite"><b>{fmt(r.total, 2)} ms</b>{r.total < FEELS ? <Status kind="ok">no delay to feel</Status> : <Status kind="bad">{fmt(r.total - FEELS, 1)} ms too much</Status>}</div>
      <div className="waterfall">
        <span className="wf-limit" style={{ '--x': FEELS / line } as React.CSSProperties}><small>{FEELS} ms</small></span>
        {r.parts.map((p) => { const from = sum; sum += p.ms; return <div key={p.name}><span>{p.name}</span><div className="wf-track"><i style={{ left: `${(from / line) * 100}%`, width: `${Math.max(0.3, (p.ms / line) * 100)}%`, '--c': `var(--charts-palette-categorical-${KIND[p.kind]})` } as React.CSSProperties} /></div><b>{fmt(p.ms, 2)}</b></div> })}
      </div>
      <ul className="legend">{(Object.keys(KINDS) as (keyof typeof KINDS)[]).map((k) => <li key={k} style={{ '--c': `var(--charts-palette-categorical-${KIND[k]})` } as React.CSSProperties}><i />{KINDS[k]}</li>)}</ul>
      {tried >= 3 && r.total >= FEELS && <p className="verdict-box info"><Status kind="info">Look at the longest bar</Status> <span>All the others together are shorter than what you have to save.</span></p>}
    </div>
  )
}
