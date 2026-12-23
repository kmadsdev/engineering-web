import { useState } from 'react'
import { Status } from '../../ui'
import { Fact, fmt, Range } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { estimate, FIXED, NAMES, PRACA, RANGE, tornado, type Inputs } from './model'

/** Sliders in steps of a tenth of a factor of ten, because a guess is wrong by a factor and not by an amount. */
const LIMITS: Record<keyof Inputs, [number, number]> = { users: [1e4, 1e9], opens: [1, 100], peak: [1, 20], cpu: [0.5, 100], kb: [1, 2000], kbIn: [0.2, 100] }
const round = (v: number) => Number(v.toPrecision(2))
const short = (x: number) => (x >= 1e9 ? `${fmt(x / 1e9, x < 1e10 ? 1 : 0)} billion` : x >= 1e6 ? `${fmt(x / 1e6, x < 1e7 ? 1 : 0)} million` : fmt(x))
const UNIT: Record<keyof Inputs, (v: number) => string> = { users: short, opens: (v) => fmt(v, v < 10 && v % 1 ? 1 : 0), peak: (v) => `× ${fmt(v, 2)}`, cpu: (v) => `${fmt(v, v < 10 && v % 1 ? 1 : 0)} ms`, kb: (v) => (v >= 1000 ? `${fmt(v / 1000, 1)} MB` : `${fmt(v, v < 10 && v % 1 ? 1 : 0)} KB`), kbIn: (v) => `${fmt(v, v < 10 && v % 1 ? 1 : 0)} KB` }
const size = (gb: number) => (gb >= 1e6 ? `${fmt(gb / 1e6, 1)} PB` : gb >= 1000 ? `${fmt(gb / 1000, gb < 1e5 ? 1 : 0)} TB` : `${fmt(gb, gb < 10 ? 1 : 0)} GB`)
const ORDER: (keyof Inputs)[] = ['users', 'opens', 'peak', 'cpu', 'kb', 'kbIn']

export default function Estimator({ onSolved }: LabProps) {
  const [i, set] = useState(PRACA)
  const [guess, setGuess] = useState<keyof Inputs | null>(null)
  const e = estimate(i)
  const bars = tornado(i)
  const most = Math.max(...bars.map((b) => b.high))
  const start = ORDER.every((k) => i[k] === PRACA[k])
  const pick = (k: keyof Inputs) => {
    setGuess(k)
    if (k === bars[0].key) onSolved(`${NAMES[k]} moves this bill by $${fmt(bars[0].high - bars[0].low)}: from $${fmt(bars[0].low)} to $${fmt(bars[0].high)}. ${start ? 'The size of the answer comes second, and that one can be weighed today. So measure it first.' : 'With other inputs another guess may come first, so ask again after every change.'}`)
  }
  const rate = (x: number) => fmt(x, x < 10 ? 1 : 0)
  const change = (k: keyof Inputs, v: number) => { set({ ...i, [k]: v }); setGuess(null) }
  return (
    <div className="lab-grid est">
      <div className="lab-controls first">
        <p className="note">Praça is an invented app in which people read a feed of posts. The values are those of the page.</p>
        {ORDER.map((k) => { const [lo, hi] = LIMITS[k]; return <Range key={k} label={NAMES[k]} value={Math.log10(i[k])} min={Math.log10(lo)} max={Math.log10(hi)} step={0.01} show={UNIT[k](i[k])} onChange={(v) => change(k, Math.min(hi, Math.max(lo, round(10 ** v))))} /> })}
        <button type="button" className="button small" onClick={() => { set(PRACA); setGuess(null) }} disabled={start}>Back to Praça</button>
      </div>
      <div className="lab-stage">
        <dl className="lab-facts">
          <Fact name="A month" note={`${(e.total / i.users) * 100 < 0.01 ? 'less than 0.01' : fmt((e.total / i.users) * 100, 2)} cents a user`}><span className="big-money">${fmt(e.total)}</span></Fact>
          <Fact name="At the peak" note={`${rate(e.avg)}/s on average`}>{rate(e.peak)}/s</Fact>
          <Fact name="Machines" note="with a spare zone">{fmt(e.machines)}</Fact>
          <Fact name="Disk after a year" note={`${size(e.postsGb)} of posts`}>{size(e.diskGb)}</Fact>
        </dl>
        <div className="table-frame envelope" role="region" tabIndex={0} aria-label="The calculation"><table><tbody>
          <tr><td>{short(i.users)} users × {UNIT.opens(i.opens)} opens</td><td>{short(e.aDay)} a day</td></tr>
          <tr><td>/ 86,400 seconds in a day</td><td>{rate(e.avg)}/s</td></tr>
          <tr><td>× {fmt(i.peak, 2)} in the busiest hour</td><td>{rate(e.peak)}/s</td></tr>
          <tr><td>× {UNIT.cpu(i.cpu)} of a processor</td><td>{fmt(e.busy, e.busy < 10 ? 1 : 0)} busy vCPUs</td></tr>
          <tr><td>/ {fmt(FIXED.target * 100)} % allowed, / 2 zones, / {FIXED.perMachine} per machine, rounded up, × 3 zones</td><td>{fmt(e.machines)} machines</td></tr>
          <tr><td>{rate(e.peak)}/s × {UNIT.kb(i.kb)} × 8 bits</td><td>{e.gbit < 1 ? `${fmt(e.gbit * 1000, e.gbit < 0.01 ? 1 : 0)} Mbit/s` : `${fmt(e.gbit, 2)} Gbit/s`}</td></tr>
          <tr><td>{rate(e.avg)}/s × {UNIT.kb(i.kb)} × one month</td><td>{size(e.outGb)} out</td></tr>
          <tr><td>10 million posts × {UNIT.kbIn(i.kbIn)} × 365 days</td><td>{size(e.postsGb)}</td></tr>
          <tr><td>× 1.4 for indexes, × 3 copies, / 70 % full</td><td>{size(e.diskGb)} of disk</td></tr>
        </tbody></table></div>
        <div className="split-bar" role="img" aria-label={`Machines $${fmt(e.compute)}, disks $${fmt(e.disks)}, data to the internet $${fmt(e.out)}`}>
          {([['Machines', e.compute, 1], ['Disks', e.disks, 4], ['Data out', e.out, 5]] as const).map(([name, v, c]) => <div key={name} style={{ flexGrow: Math.max(v / e.total, 0.02), '--c': `var(--charts-palette-categorical-${c})` } as React.CSSProperties} />)}
        </div>
        <ul className="legend">{([['Machines', e.compute, 1], ['Disks', e.disks, 4], ['Data to the internet', e.out, 5]] as const).map(([name, v, c]) => <li key={name} style={{ '--c': `var(--charts-palette-categorical-${c})` } as React.CSSProperties}><i />{name} <b>${fmt(v)}</b></li>)}</ul>
      </div>
      <div className="replay">
        <LabHeading>Which guess moves the bill most?</LabHeading>
        <p>Nobody knows these six values for sure. Each may be wrong by the factor behind its name. Which one would you measure first?</p>
        <div className="guesses">{ORDER.map((k) => <button key={k} type="button" className="button" aria-pressed={guess === k} onClick={() => pick(k)}>{NAMES[k]} <small>× or / {RANGE[k]}</small></button>)}</div>
        {guess && <>
          <p role="status">{guess === bars[0].key ? <Status kind="ok">{NAMES[guess]} moves it most</Status> : <Status kind="warn">{NAMES[guess]} comes {['', 'second', 'third', 'fourth', 'fifth', 'last'][bars.findIndex((b) => b.key === guess)]}. Look at the bars and choose again.</Status>}</p>
          <div className="tornado">{bars.map((b) => <div key={b.key} className={b.key === guess ? 'mine' : ''}><span>{NAMES[b.key]}</span><div className="tor-track"><i style={{ left: `${(b.low / most) * 100}%`, width: `${((b.high - b.low) / most) * 100}%` }} /><u style={{ left: `${(e.total / most) * 100}%` }} /></div><small>${fmt(b.low)} to ${fmt(b.high)}</small></div>)}</div>
        </>}
      </div>
    </div>
  )
}
