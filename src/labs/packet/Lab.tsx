import { useEffect, useState } from 'react'
import { Icon, Status } from '../../ui'
import { fmt, Pick, useCalm, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { CLIENTS, dropped, FIRST, walk, type Client, type Place, type Rules } from './model'

const WHERE: Record<Place, string> = { gate: 'Gate of the subnet', door: 'Door of the database', program: 'Database' }
const AT: Record<Place, number> = { gate: 1, door: 2, program: 3 }
const RESULT = { connected: ['ok', 'Connected'], refused: ['warn', 'Refused at once'], silence: ['bad', 'Silence, then gives up after 2 s'] } as const

export default function Packet({ onSolved }: LabProps) {
  const [r, setR] = useState<Rules>(FIRST)
  const [who, setWho] = useState<Client['id']>('linux')
  const client = CLIENTS.find((c) => c.id === who)!
  const w = walk(client, r)
  const [at, setAt] = useState(-1)
  const [playing, setPlaying] = useState(false)
  const calm = useCalm()
  const results = CLIENTS.map((c) => walk(c, r).result)
  const set = (x: Partial<Rules>) => { setR({ ...r, ...x }); setAt(-1); setPlaying(false) }
  useEffect(() => {
    if (!playing) return
    if (calm) { setAt(w.stops.length - 1); setPlaying(false); return }
    const t = setTimeout(() => { if (at + 1 >= w.stops.length) setPlaying(false); else setAt(at + 1) }, at < 0 ? 100 : 1100)
    return () => clearTimeout(t)
  }, [playing, at, calm, w.stops.length])
  useSettled(results.every((x) => x === 'connected'), () => onSolved('The gate forgets every packet, so the way out needs its own line. And the answer doesn’t go to port 5432. It goes to the port that the client picked. Linux and Windows pick from different ranges, so the line has to cover 1024 to 65535. The door needs nothing for the way out, because it writes a notebook.'))
  const stop = at >= 0 ? w.stops[at] : null
  const ended = at === w.stops.length - 1
  const pos = stop ? (ended && w.result !== 'silence' ? 0 : AT[stop.place]) : 0
  const cover = dropped(client.picks, r.gateOut)
  return (
    <div className="packet">
      <p className="note">Two computers want to talk to the orders database on port 5432. A packet passes the gate of the subnet (a network ACL) and the door of the machine (a security group), on the way in and on the way out. The filters on the side of the two computers are open.</p>
      <div className="lab-row">
        <Pick label="Who asks" value={who} options={[['linux', 'Checkout (Linux)'], ['windows', 'Office (Windows)']]} onChange={(v) => { setWho(v); setAt(-1); setPlaying(false) }} />
        <button type="button" className="button primary" onClick={() => { if (playing) { setPlaying(false); return } if (ended) setAt(-1); setPlaying(true) }}><Icon name={playing ? 'pause' : 'play'} />{playing ? 'Pause' : 'Send a packet'}</button>
        <button type="button" className="button" disabled={ended} onClick={() => { setPlaying(false); setAt(at + 1) }}>One step</button>
      </div>
      <div className="track">
        {[client.id === 'linux' ? 'Checkout' : 'Office', 'Gate', 'Door', 'Database'].map((n, i) => <div key={n} className={`post${pos === i && at >= 0 ? (stop && !stop.ok ? ' bad' : ' here') : ''}`}><b>{n}</b><small>{i === 0 ? `${client.address}, port ${client.port}` : i === 1 ? 'network ACL' : i === 2 ? 'security group' : '10.40.96.15, port 5432'}</small></div>)}
        {at >= 0 && <span className={`parcel${stop && !stop.ok ? ' bad' : ''}`} style={{ '--p': pos } as React.CSSProperties}>{stop!.way === 'in' && stop!.place !== 'program' ? 'question' : 'answer'}</span>}
      </div>
      {client.id === 'windows' && <p className="note">The office computer and its port {client.port} are made up for this lab. The page gives only the range that Windows picks from.</p>}
      <ol className="walk" aria-live="polite">{w.stops.slice(0, at + 1).map((s, i) => <li key={i}>{s.ok ? <Status kind="ok">{WHERE[s.place]}, way {s.way}</Status> : <Status kind="bad">{WHERE[s.place]}, way {s.way}</Status>}<span>{s.says}</span></li>)}{at < 0 && <li className="note">Send a packet to see where it stops.</li>}</ol>
      {ended && <p className={`verdict-box ${w.result === 'connected' ? 'ok' : w.result === 'refused' ? 'info' : 'bad'}`} role="status"><Status kind={RESULT[w.result][0]}>{RESULT[w.result][1]}</Status> <span>{w.result === 'refused' ? 'A quick no means that the packets go through, and only the program is missing.' : w.result === 'silence' && w.answer ? 'The database says that it answered, and the client says that nobody did. Both are right.' : w.result === 'silence' ? 'A filter never says no. It says nothing.' : ''}</span></p>}
      <LabHeading>The rules</LabHeading>
      <div className="packet-rules">
        <Pick label="Gate, way in" value={r.gateIn ? 'yes' : 'no'} options={[['no', 'No line'], ['yes', 'Port 5432']]} onChange={(v) => set({ gateIn: v === 'yes' })} />
        <Pick label="Door, way in" value={r.door ? 'yes' : 'no'} options={[['no', 'Nobody'], ['yes', 'Port 5432']]} onChange={(v) => set({ door: v === 'yes' })} />
        <Pick label="Database program" value={r.program ? 'yes' : 'no'} options={[['no', 'Stopped'], ['yes', 'Running']]} onChange={(v) => set({ program: v === 'yes' })} />
        <Pick label="Gate, way out" value={r.gateOut} options={[['none', 'No line'], ['linux', '32768 to 60999'], ['all', '1024 to 65535']]} onChange={(v) => set({ gateOut: v })} />
      </div>
      <div className="answers two">{CLIENTS.map((c, i) => <section key={c.id} className={results[i] === 'connected' ? 'yes' : 'no'}><LabHeading>{c.name}</LabHeading><p><Status kind={RESULT[results[i]][0]}>{RESULT[results[i]][1]}</Status></p></section>)}</div>
      <LabHeading>What the flow log of the database says</LabHeading>
      <div className="table-frame" role="region" tabIndex={0} aria-label="Flow log"><table className="grid log"><thead><tr><th>From</th><th>Port</th><th>To</th><th>Port</th><th>Verdict</th></tr></thead><tbody>
        <tr><td>{client.address}</td><td>{client.port}</td><td>10.40.96.15</td><td>5432</td><td><Status kind={w.question === 'ACCEPT' ? 'ok' : 'bad'}>{w.question}</Status></td></tr>
        {w.answer && <tr><td>10.40.96.15</td><td>5432</td><td>{client.address}</td><td>{client.port}</td><td><Status kind={w.answer === 'ACCEPT' ? 'ok' : 'bad'}>{w.answer}</Status></td></tr>}
      </tbody></table></div>
      {r.gateOut !== 'none' && cover > 0 && <p className="note">Windows picks a port from 49152 to 65535. With this line {fmt(cover * 100, 1)} % of its connections get no answer.</p>}
    </div>
  )
}
