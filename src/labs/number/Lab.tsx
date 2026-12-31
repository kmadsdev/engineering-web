import { useState } from 'react'
import { Status } from '../../ui'
import { fmt, Goals, Pick, Range, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { address, call, clock, good, GOOD_FOR, GUESTS, H, knows, MOVES, OFFICES, plan, start, tell, write, wrong, type Desk, type Note, type Office } from './model'

const NAME = { capital: 'The capital', Lipa: 'Lipa', Oldtown: 'Oldtown' } as const
const SAID = {
  capital: '“We don’t know any Zoran. But Lipa has its own office. Its number is 2.”',
  Lipa: '“We don’t know him either. But Oldtown has its own register. Its number is 53.”',
  Oldtown: (house: string) => `“Zoran? Mill Lane ${house}. That’s good for two hours.”`,
}
const took = (s: number) => (s < 60 ? `${s} seconds` : `${Math.floor(s / 60)} minutes and ${s % 60} seconds`)
const until = (t: number) => (t === 4 * H ? 'midnight' : t > 20 * H ? `tomorrow, ${clock(t)}` : clock(t))
const line = (n: Note) => (n.about === 'Zoran' ? <>Zoran: <b>Mill Lane {n.says}</b></> : <>{n.about}’s office: <b>number {n.says}</b></>)
const calls = (n: number) => (n === 0 ? 'no call' : n === 1 ? 'one call' : `${n} calls`)

function Plan({ onDone }: { onDone(): void }) {
  const [cut, setCut] = useState(2.5 * H)
  const [short, setShort] = useState<'long' | 'ten' | 'one'>('long')
  const secs = { long: GOOD_FOR, ten: 600, one: 60 }[short], p = plan(cut, secs), changed = short !== 'long' && cut < MOVES
  useSettled(p.minutes <= 1, onDone)
  const end = 5.4 * H, at = (from: number, to: number) => ({ left: `${(from / end) * 100}%`, width: `${((to - from) / end) * 100}%` })
  const note = (from: number, to: number) => <>{from < MOVES && <i className="l-a" style={at(from, Math.min(to, MOVES))}>12</i>}{to > MOVES && <i className="l-bad" style={at(MOVES, to)}>{to - MOVES > 1200 ? '12, wrong' : ''}</i>}</>
  return (
    <section className="move-plan">
      <LabHeading>Now you are the register in Oldtown</LabHeading>
      <p className="note">In the afternoon Zoran tells you that he moves at eleven tonight. Until then your line says No. 12, good for two hours, and porters everywhere copy it. You can’t call them, because you don’t know who they are. But you can change how long your line is good, and when.</p>
      <div className="late-set">
        <Range label="Change the line at" value={cut} min={0} max={MOVES} step={600} show={clock(cut)} onChange={setCut} />
        <Pick label="From then on it’s good for" value={short} options={[['long', 'two hours'], ['ten', '10 minutes'], ['one', '1 minute']]} onChange={setShort} />
      </div>
      <div className="lanes" role="img" aria-label={`Notes that say No. 12 can live until ${clock(p.until)}. Zoran moves at eleven.`}>
        <p>The register</p><div className="lane"><i className="l-a" style={at(0, changed ? cut : MOVES)}>{!changed || cut > H * 0.6 ? '12, for 2 hours' : ''}</i>{changed && <i className="l-b" style={at(cut, MOVES)}>{MOVES - cut > H * 0.9 ? '12, shorter' : ''}</i>}<i className="l-good" style={at(MOVES, end)}>30</i></div>
        {changed && <><p>Note from just before the change</p><div className="lane">{note(cut, p.old)}</div></>}
        <p>Note from just before eleven</p><div className="lane">{note(MOVES - 60, p.late)}</div>
        <p /><div className="lane-times">{[[0, '8 p.m.'], [MOVES, '11 p.m.'], [5 * H, '1 a.m.']].map(([t, s]) => <span key={s} style={{ left: `${(Number(t) / end) * 100}%` }}>{s}</span>)}</div>
      </div>
      <p className={`verdict-box ${p.minutes <= 1 ? 'ok' : 'bad'}`} role="status">{p.minutes <= 1
        ? <><b>After {clock(p.until)} nobody goes to No. 12 any more.</b> One minute is the shortest line you have, and with it a move is known almost at once. The price: until the move, one busy hostel may call you up to {fmt(p.calls)} times, not once or twice.{cut < H ? ' Change it later and you get fewer calls. Nine o’clock is early enough.' : ' Nine o’clock is the latest time that works: a note from just before nine is good until just before eleven.'}</>
        : <><b>Until {clock(p.until)} a porter can still send people to No. 12.</b> {!changed ? 'Somebody copied your line just before eleven, and it was good for two hours.' : p.old > p.late ? `Somebody copied the old line just before ${clock(cut)}, and that note is good for two hours. Your change came too late for it.` : 'The old notes are all gone. But the short line is still copied just before eleven, and it could be shorter.'}</>}</p>
    </section>)
}

export default function AskYourWay({ onSolved }: LabProps) {
  const [d, set] = useState<Desk>(start)
  const [done, setDone] = useState({ found: false, book: false, wrong: false, plan: false })
  const n = d.served.length, guest = GUESTS[n], a = address(d), last = d.served[n - 1]
  const go = () => {
    if (!guest) return set(start())
    const g = tell(d), s = g.served[n]
    set(g)
    setDone({ ...done, found: true, book: done.book || (n === 1 && !s.calls), wrong: done.wrong || wrong(s) })
  }
  const all = done.book && done.wrong
  const planned = () => { if (done.plan) return; setDone({ ...done, plan: true }); onSolved('Nobody can take a note back, so whoever wants to move first shortens the time, waits until the old notes have run out, and then moves. Your browser finds the number behind a name in the same way, in thousandths of a second.') }
  const status = d.lacks ? <><b>You don’t have the number of {d.lacks}.</b> {d.lacks === 'Lipa' ? 'Lipa is a province. The capital knows the offices of all provinces.' : 'Oldtown is a town in Lipa. Lipa’s office knows its towns.'}</>
    : d.heard ? <><b>{NAME[d.heard.from]}, after {took(OFFICES[d.heard.from].secs)}:</b> {d.heard.from === 'Oldtown' ? SAID.Oldtown(d.heard.says) : SAID[d.heard.from]}</>
      : !guest ? <><b>The evening is over.</b> {d.served.some(wrong) ? `Your note was right for one hour and wrong for the next. When it had run out, ${last.calls === 1 ? 'one call was enough, because the number of Oldtown was still in your notebook' : 'you asked again and got the new address'}.` : 'You never sent anybody to the wrong door.'}{!done.wrong ? ' But a porter who calls every time doesn’t need a notebook. Play once more, write the address down, and trust your note.' : !done.book ? ' Play once more, and write the address down for Tobiah.' : ' Now go on below.'}</>
        : !last ? <>You’ve never heard of Zoran, and you don’t know Oldtown. But you know one number by heart.</>
          : wrong(last) ? <><b>Nobody opens at No. {last.house}.</b> Zoran moved at eleven and told the register at once. You heard nothing, and your note was still good. You made no mistake, and neither did he.</>
            : n === 1 ? <><b>Asta is on her way after {calls(last.calls)}.</b> Ten minutes later Tobiah comes in and asks for the same Zoran.{!good(d, 'Zoran') && ' You didn’t write the address down.'}</>
              : n === 2 ? <><b>Tobiah is on his way after {calls(last.calls)}.</b> {last.calls ? 'With the address in your notebook you wouldn’t need any. ' : 'One look, two seconds. '}Now it’s half past eleven, and somebody else asks for Zoran.</>
                : <><b>Right, at the price of {calls(last.calls)}.</b> Zoran moved at eleven, and you asked the register again although {good(d, 'Zoran') ? 'you had a note' : 'it costs time'}.</>
  return (
    <div className="porter">
      <p className="note">You are Florin, the night porter of a hostel. Guests ask you where people live. Your notebook is empty.</p>
      <Goals parts={[
        [done.found, 'Find out where Zoran lives.'],
        [done.book, 'Tell the second guest without a call.'],
        [done.wrong, 'Zoran moves at eleven. Send somebody to his old door, with a note that’s still good.'],
        [done.plan, 'Be the register, and plan the move so that this happens for one minute at most.'],
      ]} />
      <div className="porter-grid">
        <div>
          <div className="guest-says"><b>{clock(d.now)}</b><p>{guest ? <><b>{guest.who}:</b> “Where does Zoran live, the violin maker in Oldtown, in Lipa?”</> : 'All guests are on their way.'}</p></div>
          <div className="phones" role="group" aria-label="Whom do you call?">{(['capital', 'Lipa', 'Oldtown'] as const).map((o: Office) => <button key={o} type="button" className={`button${knows(d, o) ? '' : ' dim'}`} aria-disabled={!guest || undefined} onClick={() => guest && set(call(d, o))}><b>Call {o === 'capital' ? 'the capital' : o}</b><small>{o === 'capital' ? 'number 1, by heart' : knows(d, o) ? `number ${OFFICES[o].number}` : 'number unknown'}</small></button>)}</div>
          <p className={`verdict-box ${d.lacks || (!d.heard && last && wrong(last)) ? 'bad' : 'info'}`} role="status">{status}</p>
          <div className="hero-row flat">
            <button type="button" className="button" aria-disabled={!d.heard || d.heard.written || undefined} onClick={() => set(write(d))}>{d.heard?.written ? 'Written down' : 'Write it down'}</button>
            <button type="button" className="button primary" aria-disabled={(!!guest && !a) || undefined} onClick={() => (!guest || a) && go()}>{!guest ? 'Play the evening again' : a ? `Say: Mill Lane ${a.house}` : 'Give the address'}</button>
            {n > 0 && guest && <button type="button" className="button quiet" onClick={() => set(start())}>Start again</button>}
          </div>
        </div>
        <div className="book"><LabHeading>Your notebook</LabHeading>
          {d.notes.length ? <ul>{d.notes.map((x) => <li key={x.about} className={x.until > d.now ? '' : 'over'}><span>{line(x)}</span><small>{x.until > d.now ? `good until ${until(x.until)}` : `over since ${until(x.until)}`}</small></li>)}</ul> : <p className="note">Empty. What you don’t write down is gone with the next guest.</p>}
          {n > 0 && <ol className="log" aria-label="Guests so far">{d.served.map((s, i) => <li key={i}><span>{GUESTS[i].who}<small>{calls(s.calls)}</small></span><Status kind={wrong(s) ? 'bad' : 'ok'}>No. {s.house}</Status></li>)}</ol>}
        </div>
      </div>
      {all && <Plan onDone={planned} />}
    </div>
  )
}
