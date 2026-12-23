import { useState } from 'react'
import { Status } from '../../ui'
import { Fact, fmt, Stepper, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { evaluate, leader, NAMES, PRESETS, refusedInFailover, REGION, spareCost, survivesAny, totalVcpu, type Plan } from './model'

const set3 = (a: [number, number, number], i: number, v: number) => a.map((x, k) => (k === i ? v : x)) as [number, number, number]

export default function Zones({ onSolved }: LabProps) {
  const [p, setP] = useState<Plan>(PRESETS[0].plan)
  const [down, setDown] = useState([false, false, false])
  const r = evaluate(p, down)
  const dark = down.filter(Boolean).length
  const any = survivesAny(p)
  const lead = leader(p)
  const copies = p.copies.reduce((a, b) => a + b, 0)
  const tight = totalVcpu(p) <= 30_001
  useSettled(any && dark === 1 && r.works, () => onSolved(tight
    ? 'Your plan survives the loss of any one zone, with 30,000 vCPU for a need of 20,000. That’s the least that three zones allow: the spare half costs $350,400 a month if it runs all day.'
    : `Your plan survives the loss of any one zone. It has ${fmt(totalVcpu(p))} vCPU. Can you do it with 30,000?`))
  const newLeader = p.copies.findIndex((c, i) => c > 0 && !down[i])
  return (
    <div className="zones">
      <p className="note">Marola sells tickets. At three in the afternoon it needs {fmt(REGION.peak)} vCPU, the unit in which clouds sell computing power. An order counts when more than half of the copies of the orders database have it.</p>
      <div className="lab-row presets"><span className="field-label">Start from</span>{PRESETS.map((x) => <button key={x.name} type="button" className="button small" onClick={() => { setP(x.plan); setDown([false, false, false]) }}>{x.name}</button>)}</div>
      <div className="zone-row">
        {NAMES.map((name, i) => (
          <section key={name} className={`zone${down[i] ? ' down' : ''}`} aria-label={`Zone ${name}`}>
            <header><LabHeading>Zone {name}</LabHeading>{down[i] ? <Status kind="bad">Under water</Status> : <Status kind="ok">Running</Status>}</header>
            <div className="racks" aria-hidden="true">{Array.from({ length: 6 }, (_, k) => <span key={k} className={k < p.parts[i] ? 'rack on' : 'rack'}><i /><i /><i /></span>)}</div>
            <div className="zone-line"><span>Servers<small>{fmt(p.parts[i] * REGION.part)} vCPU</small></span><Stepper label={`Servers in zone ${name}`} value={p.parts[i]} min={0} max={6} onChange={(v) => setP({ ...p, parts: set3(p.parts, i, v) })} /></div>
            <div className="disks" aria-hidden="true">{Array.from({ length: 3 }, (_, k) => <span key={k} className={k < p.copies[i] ? 'disk on' : 'disk'}>{k === 0 && !down[i] && i === (down[lead] && r.orders === 'pause' ? newLeader : lead) ? 'leader' : ''}</span>)}</div>
            <div className="zone-line"><span>Orders database<small>{p.copies[i] === 1 ? '1 copy' : `${p.copies[i]} copies`}</small></span><Stepper label={`Copies in zone ${name}`} value={p.copies[i]} min={copies === 1 && p.copies[i] === 1 ? 1 : 0} max={copies >= 3 ? p.copies[i] : 3} onChange={(v) => setP({ ...p, copies: set3(p.copies, i, v) })} /></div>
            <button type="button" className={`button${down[i] ? '' : ' danger'}`} aria-pressed={down[i]} onClick={() => setDown(down.map((d, k) => (k === i ? !d : d)))}>{down[i] ? `Bring zone ${name} back` : `Flood zone ${name}`}</button>
            {down[i] && <p className="zone-says"><Status kind={r.enough ? 'ok' : 'bad'}>{r.enough ? 'The website works' : r.vcpu ? 'Too few servers are left' : 'The website is down'}</Status><Status kind={r.orders === 'stop' ? 'bad' : 'ok'}>{r.orders === 'stop' ? 'No new orders' : r.orders === 'pause' ? 'Orders again after 3 s' : 'Orders go on'}</Status></p>}
          </section>
        ))}
      </div>
      <dl className="lab-facts" aria-live="polite">
        <Fact name="Website" state={r.enough ? 'ok' : 'bad'} note={r.vcpu === 0 ? 'no server is left' : r.enough ? `${fmt(r.vcpu)} vCPU for a need of ${fmt(REGION.peak)}` : `${fmt(REGION.peak)} vCPU of work on ${fmt(r.vcpu)}. Waiting requests pile up`}>{r.vcpu === 0 ? 'Down' : r.enough ? 'Works' : `${fmt(r.load * 100)} % load`}</Fact>
        <Fact name="New orders" state={r.orders === 'go' ? 'ok' : r.orders === 'pause' ? 'warn' : 'bad'} note={r.orders === 'go' ? `${r.copiesLeft} of ${r.copiesAll} ${r.copiesAll === 1 ? 'copy' : 'copies'} up${dark ? ', and the leader is one of them' : ''}` : r.orders === 'pause' ? `then zone ${NAMES[newLeader]} leads. About ${refusedInFailover} orders are refused, and people click again` : `${r.copiesLeft} of ${r.copiesAll} copies up. ${r.copiesLeft ? 'That’s not more than half, so the rest can’t know if it’s alone' : 'Nobody can write down an order'}`}>{r.orders === 'go' ? 'Go on' : r.orders === 'pause' ? '3 s pause' : 'Stopped'}</Fact>
        <Fact name="Confirmed orders" state={r.safe ? 'ok' : r.copiesLeft ? 'warn' : 'bad'} note={r.copiesLeft ? (dark ? (r.safe ? 'every confirmed order is in a copy that’s left' : 'the copy that’s left may miss the last ones') : 'nothing has happened') : 'all copies are under water. What’s left is the backup of last night'}>{r.safe ? 'Safe' : r.copiesLeft ? 'Not sure' : 'Out of reach'}</Fact>
        <Fact name="Back in" state={r.works ? 'ok' : 'bad'} note={r.works ? (dark ? 'without a person' : 'no zone is lost') : 'until the water is gone, or somebody rebuilds it elsewhere'}>{!dark ? 'no loss' : r.works ? (r.orders === 'pause' ? '3 s' : '0 s') : 'hours or more'}</Fact>
        <Fact name="Spare servers cost" note={`${fmt(totalVcpu(p))} vCPU in all, running all day`}>${fmt(spareCost(p))} a month</Fact>
      </dl>
      <p className={`verdict-box ${any ? 'ok' : 'bad'}`}>{any ? <Status kind="ok">Survives the loss of any one zone</Status> : <Status kind="bad">Doesn’t survive every loss</Status>} <span>{NAMES.map((z, i) => { const x = evaluate(p, [0, 1, 2].map((k) => k === i)); return `Without ${z}: ${x.works ? 'goes on' : !x.enough && x.orders === 'stop' ? 'too few servers, and no orders' : !x.enough ? 'too few servers' : 'no orders'}.` }).join(' ')}</span></p>
    </div>
  )
}
