import { useMemo, useState, type MouseEvent } from 'react'
import { Status } from '../../ui'
import { Fact, fmt, Goals, Pick, Range, useSettled, useWide } from '../kit'
import type { LabProps } from '../registry'
import { at, DESIGNS, losses, PACKETS, picture, PICTURES, run, TOTAL, type Design } from './model'

const NAME: Record<Design, string> = { one: 'One line for all', six: 'Six lines', streams: 'Streams' }
const SAYS: Record<Design, string> = {
  one: 'One connection. The phone hands the packets out in their order, whichever picture they belong to.',
  six: 'Six connections, one for each picture. Only packets of the same picture wait for each other.',
  streams: 'One connection, but each packet says which picture it belongs to. Only packets of the same picture wait for each other.',
}
const ms = (x: number) => `${fmt(x, x % 1 ? 1 : 0)} ms`
const EACH = TOTAL / PICTURES, END = 310

export default function OneCarIsMissing({ onSolved }: LabProps) {
  const [design, setDesign] = useState<Design>('one')
  const [from, setFrom] = useState(0)
  const [many, setMany] = useState(1)
  const [time, setTime] = useState(END)
  const [step, setStep] = useState(0)
  const [seen, setSeen] = useState<readonly Design[]>([])
  const [box, wide] = useWide()
  const runs = useMemo(() => { const lost = losses(from, many); return Object.fromEntries(DESIGNS.map((d) => [d, run(d, lost)])) as Record<Design, ReturnType<typeof run>> }, [from, many])
  const lost = losses(from, many), r = runs[design], now = at(r, time), lates = DESIGNS.map((d) => runs[d].late.length)
  const last = Math.max(END, ...DESIGNS.flatMap((d) => runs[d].done)), max = Math.ceil(last / 10) * 10 + 10, t = Math.min(time, max)
  const same = lates[0] > 0 && lates.every((x) => x === lates[0])
  const lose = (n: number, k = many) => { setFrom(n); setMany(k); setSeen([design]); setTime((x) => Math.min(x, END)) }
  const show = (d: Design) => { setDesign(d); if (from) setSeen([...new Set([...seen, d])]) }
  useSettled(step === 0 && design === 'one' && r.late.length === PICTURES && many === 1, () => { setStep(1); setSeen(['one']) })
  useSettled(step === 1 && lates[0] === PICTURES && seen.length === 3, () => setStep(2))
  useSettled(step === 2 && same, () => { setStep(3); onSolved(lates[0] === PICTURES
    ? 'Every picture lost a packet of its own, so each one waits for itself, and no design can take that away. Lines of their own only help against waiting for somebody else.'
    : 'Nobody stands behind the last packets, so nobody waits for nothing. Lines of their own only help against waiting for somebody else.') })
  const cell = (n: number) => ({ x: Math.floor((n - 1) / PICTURES), y: picture(n) - 1 })
  const tap = (e: MouseEvent<SVGSVGElement>) => { const b = e.currentTarget.getBoundingClientRect(); const x = Math.min(EACH - 1, Math.max(0, Math.floor(((e.clientX - b.left) / b.width) * EACH))), y = Math.min(PICTURES - 1, Math.max(0, Math.floor(((e.clientY - b.top) / b.height) * PICTURES))); lose(x * PICTURES + y + 1) }
  const kind = (n: number) => (r.handed[n] <= t ? 'c-given' : r.arrived[n] <= t ? 'c-held' : lost.has(n) ? 'c-lost' : 'c-way')
  const paths = useMemo(() => { const out: Record<string, string> = {}; for (const n of PACKETS) { const { x, y } = cell(n), k = kind(n); out[k] = `${out[k] ?? ''}M${x * 10 + 1} ${y * 34 + 5}h8v24h-8z` } return out }, [runs, design, t])
  const others = r.late.filter((p) => ![...lost].some((n) => picture(n) === p)).length
  return (
    <div className="cars" ref={box}>
      <p className="note">A page with six pictures comes to a phone in {TOTAL} small packets: one of picture 1, one of picture 2, and so on, in turn. It’s the ferry with cars from six groups. A lost packet is sent again, and that takes time.</p>
      <Goals parts={[
        [step > 0, 'One line for all: lose a single packet so that all six pictures are late.'],
        [step > 1, 'Look at the same loss with the other two designs.'],
        [step > 2, 'Find a loss that makes just as many pictures late in all three designs.'],
      ]} />
      <div className="late-set cars-set">
        <Pick label="How the packets wait" value={design} options={DESIGNS.map((d) => [d, NAME[d]] as const)} onChange={show} />
        <Range label="Packet that gets lost" value={from} min={0} max={TOTAL} show={from ? `${from}, picture ${picture(from)}` : 'none'} onChange={(n) => lose(n)} />
        <Range label="Lost in a row" value={many} min={1} max={12} show={many === 1 ? 'one' : String(many)} onChange={(k) => lose(from, k)} />
      </div>
      <p className="note cars-says">{SAYS[design]}</p>
      <div className="cars-deck">
        <ol className="cars-names" aria-label={`The pictures at ${ms(t)}`}>{r.done.map((_, i) => <li key={i}><b>{wide ? `Picture ${i + 1}` : i + 1}</b></li>)}</ol>
        <svg viewBox={`0 0 ${EACH * 10} ${PICTURES * 34}`} preserveAspectRatio="none" onClick={tap} aria-hidden="true">{Object.entries(paths).map(([k, d]) => <path key={k} className={k} d={d} />)}{[...lost].map((n) => { const { x, y } = cell(n); return <rect key={n} className="c-ring" x={x * 10 - 2} y={y * 34 + 1} width="14" height="32" rx="3" /> })}</svg>
        <ol className="cars-done" aria-hidden="true">{r.done.map((d, i) => <li key={i}>{d <= t ? <Status kind="ok">{wide ? ms(d) : 'ready'}</Status> : <Status kind={r.late.includes(i + 1) ? 'bad' : 'off'}>{wide ? (r.late.includes(i + 1) ? `waits until ${ms(d)}` : 'on its way') : 'waits'}</Status>}</li>)}</ol>
      </div>
      <p className="legend cars-key"><span><i className="c-given" />the browser has it</span><span><i className="c-held" />in the phone, but held back</span><span><i className="c-lost" />lost</span><span><i className="c-way" />on its way</span></p>
      <Range label="Moment" value={t} min={100} max={max} show={ms(t)} onChange={setTime} hint={`At ${END} ms the last packet arrives. Until then the lost one is all that’s missing.`} />
      <p className={`verdict-box ${!from ? 'info' : r.late.length > 1 ? 'bad' : r.late.length ? 'info' : 'ok'}`} role="status">{!from ? <>Nothing is lost, and all six pictures are there after {ms(END)}. Lose a packet: move the slider, or press on a small box in the picture.</>
        : !r.late.length ? <><b>No picture is late in the end.</b> The packet was so early that its copy is there at {ms(Math.max(...[...lost].map((n) => r.arrived[n])))}, before the last packets come. In between {design === 'one' ? 'everything' : 'its own picture'} stood still. Lose a later one.</>
        : <><b>{r.late.length === 1 ? `Only picture ${r.late[0]} is late.` : `${r.late.length === 6 ? 'All six' : r.late.length} pictures are late.`}</b> {others > 0 ? `${['One of them has', 'Two of them have', 'Three of them have', 'Four of them have', 'Five of them have'][others - 1]} lost nothing and ${others === 1 ? 'stands' : 'stand'} behind a packet of somebody else.` : r.late.length === 1 ? 'It waits for its own packet. All others go on.' : 'Each of them waits for a packet of its own.'}{step === 2 && !same && ' Not the same in all three yet. Who stands behind a packet at the very end? And what if every picture loses one?'}</>}{step === 1 && from > 0 && (lates[0] < PICTURES ? <> With one line for all, this loss makes {lates[0] ? `only ${lates[0]}` : 'no'} {lates[0] === 1 ? 'picture' : 'pictures'} late, so there’s nothing to compare. Lose a packet in the middle, such as {TOTAL / 2}.</> : seen.length < 3 && ` Now look at the same loss with “${NAME[DESIGNS.find((d) => !seen.includes(d))!]}”.`)}</p>
      <dl className="lab-facts">
        {DESIGNS.map((d, i) => { const open = step > 1 || seen.includes(d); return <Fact key={d} name={NAME[d]} state={!from || !open ? undefined : lates[i] > 1 ? 'bad' : 'ok'} note={!from ? 'nothing lost' : open ? `${runs[d].waited} packets had to wait, the last picture is there at ${ms(Math.max(...runs[d].done))}` : 'choose it above'}>{!from ? '0 late' : open ? `${lates[i]} late` : '?'}</Fact> })}
        <Fact name={`Ready at ${ms(t)}`} note={`${now.held} packets held back`}>{now.pictures} of 6</Fact>
      </dl>
    </div>
  )
}
