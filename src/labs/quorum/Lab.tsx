import { useState } from 'react'
import { Icon } from '../../ui'
import { Fact, fmt, Goals, Range, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { ask, MINUTES, NAMES, stops, type Setting } from './model'

const year = (share: number) => { const m = share * MINUTES; return m >= 600 ? `${fmt(m / 60)} hours` : m >= 1 ? `${fmt(m)} minutes` : 'under a minute' }

export default function Quorum({ onSolved }: LabProps) {
  const [x, set] = useState<Setting>({ n: 3, w: 2, r: 2, off: [] })
  const [at, setAt] = useState(0)
  const { n, w, r, off } = x, a = ask(x), sum = w + r, stopped = !a.writes || !a.reads
  const on = [sum === n && a.misses > 0, sum > n && a.sets.length > 0 && !a.misses, sum > n && off.length === 2][at]
  useSettled(!!on, () => {
    setAt(at + 1)
    if (at === 2) onSolved(`${stopped ? 'If every reader has to meet the new note, more machines have to answer, and with two of them down there aren’t enough.' : 'Everything goes on although two machines are down. The price is more machines, and more answers to wait for.'} And W + R > N is a promise about finished writes only. While Ferran is still on his way, one reader can see 18:00 and the next one 17:00 again.`)
  })
  const change = (y: Partial<Setting>) => { const z = { ...x, ...y }; set({ ...z, w: Math.min(z.w, z.n), r: Math.min(z.r, z.n), off: z.off.filter((i) => i < z.n) }) }
  const flip = (i: number) => change({ off: off.includes(i) ? off.filter((o) => o !== i) : [...off, i] })
  return (
    <div className="many">
      <p className="note">Several machines keep the same note: training on Thursday at 17:00. Ferran changes it to 18:00 and goes home when enough machines have stored it. Then Ulla asks some machines and believes the newest note she gets. Press a machine to switch it off.</p>
      <Goals parts={[
        [at > 0, 'Make W + R exactly N, and find readers who see 17:00.'],
        [at > 1, 'Make that impossible.'],
        [at > 2, 'Switch two machines off, and see what your choice costs.'],
      ]} />
      <div className="late-set">
        <Range label="Machines (N)" value={n} min={3} max={6} show={`${n}`} onChange={(v) => change({ n: v })} />
        <Range label="Ferran waits for (W)" value={w} min={1} max={n} show={`${w}`} onChange={(v) => change({ w: v })} />
        <Range label="Ulla asks (R)" value={r} min={1} max={n} show={`${r}`} onChange={(v) => change({ r: v })} />
      </div>
      <div className="nodes">{Array.from({ length: n }, (_, i) => { const dead = off.includes(i), fresh = a.fresh.includes(i); return (
        <button key={i} type="button" className={`node-box${dead ? ' dead' : fresh ? ' note-new' : ' note-old'}`} aria-pressed={dead} onClick={() => flip(i)} aria-label={`Machine ${NAMES[i]}, ${dead ? 'off, switch it on' : `says ${fresh ? '18:00' : '17:00'}, switch it off`}`}><b>{NAMES[i]}</b><span>{dead ? '–' : fresh ? '18:00' : '17:00'}</span><small>{dead ? 'off' : fresh ? 'note 8' : 'note 7, old'}</small></button>) })}</div>
      <p className={`verdict-box ${a.misses || stopped ? 'bad' : 'ok'}`} role="status"><b>{w} + {r} = {sum}, {sum > n ? `more than ${n}` : sum === n ? `exactly ${n}` : `less than ${n}`}.</b> {
        !a.writes ? `Ferran needs ${w} ${w === 1 ? 'machine' : 'machines'}, and ${a.up.length ? `only ${a.up.length} ${a.up.length === 1 ? 'is' : 'are'}` : 'none is'} on. His app shows an error.${a.up.length ? ` But ${a.up.length === 1 ? 'that machine has' : `those ${a.up.length} have`} stored 18:00, and nobody takes it back${a.reads ? ', so Ulla reads a note that was reported as failed' : ''}. The error means “unknown”, not “no”.` : ''}${a.reads ? '' : ` Ulla needs ${r} ${r === 1 ? 'machine' : 'machines'} and gets no answer.`}`
          : !a.reads ? `Ulla needs ${r} machines, and only ${a.up.length} ${a.up.length === 1 ? 'is' : 'are'} on. She gets no answer.`
            : a.misses ? `${a.misses} of ${a.sets.length} ways to ask ${r === 1 ? 'one machine' : `${r} machines`} ${a.misses === 1 ? 'misses' : 'miss'} the new note, and nothing tells Ulla.`
              : sum > n ? `Whichever machines Ulla asks, at least ${sum - n} ${sum - n === 1 ? 'has' : 'have'} the new note.` : 'Nobody misses it at the moment, but only because the machines with the old note are off.'}{
        sum > n && 2 * w <= n && a.writes ? ' But two writers could each reach other machines and never notice. That takes a W of more than half.' : ''}</p>
      {a.sets.length > 0 && <div className="asks"><LabHeading>Every way in which Ulla can ask</LabHeading>
        <ul>{a.sets.map((s) => <li key={s.who.join()} className={s.old ? 'bad' : ''}><Icon name={s.old ? 'cross' : 'check'} /><b>{s.who.map((i) => NAMES[i]).join(' ')}</b><span>{s.old ? '17:00' : '18:00'}</span></li>)}</ul></div>}
      <dl className="lab-facts">
        <Fact name="Writing" state={a.writes ? 'ok' : 'bad'} note={`stops for ${year(stops(n, w))} a year`}>{a.writes ? 'works' : 'stops'}</Fact>
        <Fact name="Reading" state={a.reads ? 'ok' : 'bad'} note={`stops for ${year(stops(n, r))} a year`}>{a.reads ? 'works' : 'stops'}</Fact>
      </dl>
      <p className="note after">The times are for machines that are each down 1 % of the time, as on the page.{a.writes && <> The new note lies on exactly the {w === 1 ? 'one machine' : `${w} machines`} that Ferran waited for. Often the others get it a moment later, and that’s why nobody notices the mistake in a test.</>}</p>
    </div>
  )
}
