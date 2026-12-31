import { useState } from 'react'
import { Status } from '../../ui'
import { Pick } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { BEFORE, flip, next, PEOPLE, prevented, SEATS, start, tickets, total, twice, type Ferry, type Side } from './model'

const OFFICE = { harbor: ['Maren', 'in the harbor'], island: ['Tadeo', 'on the island'] } as const
const list = (x: string[]) => new Intl.ListFormat('en-US').format(x)
const cap = (s: string) => s[0].toUpperCase() + s.slice(1)

export default function CutTheLine({ onSolved }: LabProps) {
  const [f, set] = useState<Ferry>(start)
  const [seen, setSeen] = useState(false)
  const n = f.came.length, coming = PEOPLE[n], both = twice(f), last = f.came[n - 1]
  const refused = PEOPLE.filter((_, i) => { const c = f.came[i]; return c && 'no' in c && c.no === 'refused' }).map((p) => p.who)
  const go = () => {
    const g = next(f)
    set(g)
    if (twice(g).length) setSeen(true)
    else if (seen && prevented(g)) onSolved(g.sells.harbor || g.sells.island
      ? `No seat is promised twice, because only one side went on. The price: the other side sent people home without knowing whether it had to. Nobody can build a way around that. You only choose before the storm which side goes on.`
      : 'No seat is promised twice, because nobody sold anything. All five went home, and three seats stay empty. Try it once more and let one side go on: that’s also safe, and fewer people go home.')
  }
  // The storm goes on: a new round keeps the line as it is, so the rules that were just chosen get their test
  const again = () => set({ ...start(f.sells), cut: f.cut })
  const Office = ({ side }: { side: Side }) => (
    <section className={`office${f.cut && !f.sells[side] ? ' shut' : ''}`}>
      <LabHeading>{OFFICE[side][0]} <small>{OFFICE[side][1]}</small></LabHeading>
      <p className="note">This list says {BEFORE + f.lists[side].length} of {SEATS} sold.</p>
      <ol className="seats" aria-label={`The last three seats on ${OFFICE[side][0]}’s list`}>{[38, 39, 40].map((s) => { const t = f.lists[side].filter((x) => x.seat === s); return <li key={s} className={!t.length ? '' : both.includes(s) ? 'bad' : 'taken'}><b>{s}</b><span>{t.length ? t.map((x) => PEOPLE[x.who].who).join(' and ') : 'free'}</span></li> })}</ol>
    </section>)
  return (
    <div className="ferry">
      <p className="note">A ferry with {SEATS} seats, and two offices that sell them. Before each sale they call each other, so both lists say the same. {BEFORE} seats are sold. Five more people will come.</p>
      <div className="offices">
        {Office({ side: 'harbor' })}
        <div className={`cable${f.cut ? ' torn' : ''}`}>
          <svg viewBox="0 0 120 40" preserveAspectRatio="none" aria-hidden="true">{f.cut ? <><path d="M2 20h38l6 7" /><path d="M118 20H80l-6-7" /></> : <path d="M2 20h116" />}</svg>
          <button type="button" className="button" onClick={() => set(flip(f))}>{f.cut ? 'Mend the line' : 'Cut the line'}</button><span>{f.cut ? 'They can’t hear each other' : 'They hear each other'}</span></div>
        {Office({ side: 'island' })}
      </div>
      <div className="office-rules">{(['harbor', 'island'] as const).map((s) => <Pick key={s} label={`In the storm, ${OFFICE[s][0]}`} value={f.sells[s] ? 'on' : 'no'} options={[['on', 'sells on'], ['no', 'refuses']]} onChange={(v) => set({ ...f, sells: { ...f.sells, [s]: v === 'on' } })} />)}</div>
      <div className="hero-row flat">{coming ? <button type="button" className="button primary" onClick={go}>Next: {coming.who}, at {OFFICE[coming.side][0]}’s</button> : <button type="button" className="button primary" onClick={again}>Start again with these rules</button>}
        {n > 0 && coming && <button type="button" className="button" onClick={again}>Start again</button>}</div>
      <p className={`verdict-box ${both.length ? 'bad' : refused.length ? 'ok' : 'info'}`} role="status">{
        both.length ? <><b>{both.length === 1 ? `Seat ${both[0]} is` : `Seats ${list(both.map(String))} are`} promised twice.</b> {total(f) > SEATS ? `${total(f)} tickets for ${SEATS} seats. ` : ''}{f.cut ? 'Each list is in order. Only the two together show the mistake.'
          : total(f) > SEATS ? `Now both can see it. ${cap(list(tickets(f).slice(SEATS - BEFORE).map((t) => PEOPLE[t.who].who)))} bought last and get Monday’s boat and a voucher.` : 'Now both can see it, and somebody has to move to another seat.'}{!coming && ' Now choose rules that prevent it.'}</>
          : !n ? (f.cut ? 'Nothing has changed on the lists. But from now on, nobody hears what the other one sells.' : 'Cut the line in the middle, then let people come.')
            : <>{last && 'no' in last ? (last.no === 'refused' ? `${cap(PEOPLE[n - 1].who)} is sent away: “I can’t sell anything until the line works again.”` : `${cap(PEOPLE[n - 1].who)} is sent away: the list says that the ferry is full.`) : `${cap(PEOPLE[n - 1].who)} has a seat${last.cut ? '. The other office doesn’t know it' : ', and both lists know it'}.`}
              {!coming && ` ${total(f)} tickets, and no seat is promised twice.${refused.length ? ` Refused without knowing: ${list(refused)}.` : ''}${!f.came.some((c) => c.cut) ? ' Now cut the line first.' : !seen ? ' Now let both sell on, and look what happens.' : !prevented(f) ? ' But the line wasn’t cut for both offices. Cut it before the first customer.' : ''}`}</>}
      </p>
      <ol className="came" aria-label="Who has come">{PEOPLE.map((p, i) => { const c = f.came[i]; return <li key={p.who} className={c ? '' : 'later'}><span><b>{cap(p.who)}</b><small>{p.when}, {OFFICE[p.side][0]}</small></span>{c ? 'seat' in c ? <Status kind={both.includes(c.seat) ? 'bad' : 'ok'}>Seat {c.seat}</Status> : <Status kind={c.no === 'refused' ? 'warn' : 'off'}>{c.no === 'refused' ? 'Sent away' : 'Sold out'}</Status> : <span className="note">later</span>}</li> })}</ol>
    </div>
  )
}
