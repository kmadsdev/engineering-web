import { useState } from 'react'
import { Status } from '../../ui'
import { Fact, fmt, Range, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { CLUSTER, enough, loads, nodeOf, slotOf } from './model'

export default function LoseANode({ onSolved }: LabProps) {
  const [nodes, setNodes] = useState(6)
  const [dead, setDead] = useState<number[]>([])
  const [guard, setGuard] = useState(false)
  const [key, setKey] = useState('sku:88121')
  const come = loads(nodes, dead.length)
  const over = come > CLUSTER.limit + 0.001
  const refused = Math.max(0, come - CLUSTER.limit)
  const slot = slotOf(key), home = nodeOf(slot, nodes)
  useSettled(nodes === enough && dead.length === 1 && !over, () => onSolved(`With ${enough} nodes the loss of one brings exactly 12,000 loads a second, and that’s all the database can do. The data is the same 120 GB. It only lies on more and smaller nodes, so each loss hurts less. A real cluster takes some more, because ${enough} leave no reserve.`))
  const resize = (n: number) => { setNodes(n); setDead(dead.filter((d) => d < n)) }
  const kill = (i: number) => setDead(dead.includes(i) ? dead.filter((d) => d !== i) : [...dead, i])
  const top = Math.max(CLUSTER.limit * 1.6, come)
  return (
    <div className="losing">
      <p className="note">A web shop keeps {CLUSTER.gb} GB of copies in a cache of several nodes. {fmt(CLUSTER.reads)} questions a second come, and 99 of 100 are answered there. The nodes have no second copy in this lab. Press a node to switch it off.</p>
      <div className="lab-row"><Range label="Nodes" value={nodes} min={3} max={24} show={`${nodes}, with ${fmt(CLUSTER.gb / nodes, CLUSTER.gb % nodes ? 1 : 0)} GB each`} onChange={resize} /></div>
      <div className="nodes">{Array.from({ length: nodes }, (_, i) => <button key={i} type="button" className={`node-box${dead.includes(i) ? ' dead' : ''}${i === home ? ' home' : ''}`} aria-pressed={dead.includes(i)} onClick={() => kill(i)} aria-label={`Node ${i + 1}, ${dead.includes(i) ? 'off, switch it on' : 'on, switch it off'}`}><b>{i + 1}</b><small>{dead.includes(i) ? 'off' : `${fmt(CLUSTER.reads / nodes)}/s`}</small></button>)}</div>
      <div className={`gauge${over ? ' over' : ''}`} role="img" aria-label={`${fmt(come)} loads a second for a database that can do ${fmt(CLUSTER.limit)}`}><i style={{ width: `${(come / top) * 100}%` }} /><u style={{ left: `${(CLUSTER.limit / top) * 100}%` }}><small>the database can do {fmt(CLUSTER.limit)}</small></u></div>
      <dl className="lab-facts" aria-live="polite">
        <Fact name="Loads at the database" state={over ? 'bad' : 'ok'} note={dead.length ? `${fmt((CLUSTER.reads * dead.length) / nodes)} for the ${dead.length === 1 ? 'node that’s' : 'nodes that are'} gone, ${fmt(CLUSTER.reads * (1 - dead.length / nodes) * CLUSTER.miss)} usual misses` : 'the usual misses'}>{fmt(come)}/s</Fact>
        <Fact name="Database" state={over && !guard ? 'bad' : over ? 'warn' : 'ok'} note={over ? (guard ? 'takes what it can and no more' : `the line grows by ${fmt(refused)} every second`) : `${fmt((come / CLUSTER.limit) * 100)} % busy`}>{over ? (guard ? 'at its limit' : 'gives up') : 'keeps up'}</Fact>
        <Fact name="Shoppers" state={over ? (guard ? 'warn' : 'bad') : 'ok'} note={over ? (guard ? 'get an old page or an error' : 'soon nearly everybody waits too long') : 'everybody gets an answer'}>{over ? (guard ? `${fmt((refused / CLUSTER.reads) * 100, 1)} of 100 lose` : 'all suffer') : 'served'}</Fact>
      </dl>
      <div className="lab-row"><button type="button" className="button" aria-pressed={guard} onClick={() => setGuard(!guard)}>{guard ? 'Remove the limit at the database' : 'Put a limit in front of the database'}</button>{dead.length > 0 && <button type="button" className="button quiet" onClick={() => setDead([])}>Switch all nodes on</button>}</div>
      <div className="keyfind"><LabHeading>Where does a copy live?</LabHeading>
        <label>Name of the copy <input type="text" value={key} maxLength={60} spellCheck={false} onChange={(e) => setKey(e.target.value)} /></label>
        <p aria-live="polite">It gets number <b>{fmt(slot)}</b> of {fmt(CLUSTER.slots)}, so it lives on <b>node {home + 1}</b>. {dead.includes(home) ? <Status kind="bad">That node is off: ask the database</Status> : <Status kind="ok">That node answers</Status>}</p>
        <p className="note">The number comes from the name alone (CRC16), so every program finds the node without asking anybody.</p></div>
    </div>
  )
}
