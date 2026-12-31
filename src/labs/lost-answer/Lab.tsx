import { useEffect, useRef, useState } from 'react'
import { Icon, Status } from '../../ui'
import { fmt, Pick, useCalm } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { doubles, MOMENTS, outcome, PRICE, type Moment, type Rules } from './model'

const STOPS = [['Ben', 'orders one cake'], ['The bakery', 'gets the order'], ['The book', 'says “started”'], ['The bank', 'is asked'], ['The bank', 'moves the money'], ['The book', 'says “done”'], ['The bakery', 'says “paid”'], ['Ben', 'hears “paid”']]
const euro = (x: number) => `${fmt(x, 2)} euros`
const times = (k: number) => ['not paid', 'paid once', 'paid twice'][k]

export default function LostAnswer({ onSolved }: LabProps) {
  const [r, setRules] = useState<Rules>({ word: false, bank: false })
  const [cut, setCut] = useState<Moment | null>(null)
  const [again, setAgain] = useState<boolean | null>(null)
  const [all, setAll] = useState(false)
  const [twice, setTwice] = useState(false)
  // On a phone the question stands below the screen when one of the first bolts is pressed
  const story = useRef<HTMLDivElement>(null), calm = useCalm()
  useEffect(() => { if (cut) story.current?.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' }) }, [cut, calm])
  const at = MOMENTS.findIndex((m) => m.id === cut)
  const o = cut && outcome(cut, r)
  const rules = (x: Rules) => { setRules(x); setAgain(null); setAll(false) }
  const choose = (m: Moment) => { setCut(m); setAgain(null); setAll(false) }
  const call = () => { setAgain(true); if (o!.paid > 1) setTwice(true) }
  const tryAll = () => {
    setAll(true)
    if (doubles(r)) setTwice(true)
    else if (twice) onSolved('Two books had to learn the word. The bakery’s book stops the easy repeats. But when it says “started”, it can’t say whether the money has moved. Only the bank knows that, so the bank must recognize the word too.')
  }
  const paid = o ? (again ? o.paid : o.paidFirst) : 0
  return (
    <div className="lost">
      <p className="note">Ben orders a birthday cake by phone and pays by card: {euro(PRICE)}. Seven things can go wrong on the way. Choose one.</p>
      <ol className="trip" aria-label="The way of one order">{STOPS.map(([who, does], i) => (
        <li key={i} className={!cut ? '' : i <= at || (cut === 'C' && i === 4) ? 'past' : 'never'}>
          <span className="trip-stop"><b>{who}</b><span>{does}</span></span>
          {i < 7 && <button type="button" className="cut" aria-pressed={cut === MOMENTS[i].id} onClick={() => choose(MOMENTS[i].id)}><span className="bolt" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M9.5 1 3 9h4.5L6.5 15 13 7H8.5z" /></svg></span><span>{MOMENTS[i].short}</span></button>}
        </li>))}</ol>
      <div className="lab-row">
        <Pick label="What Ben says" value={r.word ? 'word' : 'plain'} options={[['plain', 'Only his order'], ['word', 'His order and the word “mia-1”']]} onChange={(v) => rules({ word: v === 'word', bank: false })} />
        {r.word && <Pick label="Who recognizes the word" value={r.bank ? 'both' : 'bakery'} options={[['bakery', 'The bakery'], ['both', 'The bakery and the bank']]} onChange={(v) => rules({ word: true, bank: v === 'both' })} />}
      </div>
      {o ? <div className="lost-story" ref={story}>
        <p><b>{MOMENTS[at].says}</b> Ben hears nothing. What does he do?</p>
        <div className="hero-row flat"><button type="button" className="button" aria-pressed={again === true} onClick={call}>He calls again</button><button type="button" className="button" aria-pressed={again === false} onClick={() => setAgain(false)}>He leaves it</button></div>
      </div> : <p className="lost-story note">Press one of the lightning bolts. That’s the moment when it breaks.</p>}
      <div className="two-books">
        <section><LabHeading>What Ben knows</LabHeading>
          {!o ? <p className="note">Nothing has happened yet.</p> : again === null ? <p>Silence.</p> : !again ? <p>Silence. He doesn’t know whether Mia gets a cake.</p>
            : <ol>{o.atOnce === 'call later' ? <><li>“Somebody is working on it. Please call later.”</li><li>He calls later: “Paid.”</li></> : <li>“Paid.”{o.atOnce === 'repeated' && ' It’s the first answer, said once more.'}</li>}</ol>}
          {o && again && <p className="big-word">One cake, {euro(PRICE)}</p>}
        </section>
        <section className={paid > 1 ? 'bad' : ''}><LabHeading>What really happened</LabHeading>
          {!o ? <p className="note">Nothing has happened yet.</p> : <ol>
            <li>After the break the book says {o.book === 'nothing' ? 'nothing' : `“${o.book}”`}, and the bank has {o.paidFirst ? 'moved the money' : 'done nothing'}.</li>
            {again && <li>{!r.word ? 'The second call sounds like a new order, so the bank is asked for a new payment.'
              : o.book === 'done' ? 'The bakery finds the word with “done”. It repeats its answer and doesn’t ask the bank.'
                : o.book === 'nothing' ? 'The word isn’t in the book. The order is done from the start.'
                  : r.bank && o.paidFirst ? 'The next baker takes over and asks the bank once more. The bank knows the word and doesn’t move the money again.'
                    : o.paidFirst ? 'The next baker takes over. “Started” doesn’t say if the bank has paid, so he asks the bank, and it pays again.' : 'The next baker takes over and asks the bank, for the first time.'}</li>}
          </ol>}
          {o && <p className="big-word" role="status">{paid > 1 ? <Status kind="bad">Paid twice: {euro(PRICE * 2)}</Status> : paid ? <Status kind={again ? 'ok' : 'warn'}>Paid once{!again && ', and Ben doesn’t know'}</Status> : <Status kind="off">Not paid, no cake</Status>}</p>}
        </section>
      </div>
      <div className="every">
        <button type="button" className="button primary" onClick={tryAll}>Break all seven moments</button>
        {all ? <><ul>{MOMENTS.map((m) => { const k = outcome(m.id, r).paid; return <li key={m.id} className={k > 1 ? 'bad' : 'ok'}><Icon name={k > 1 ? 'cross' : 'check'} /><span>{m.short}</span><b>{times(k)}</b></li> })}</ul>
          <p className="note" role="status">{doubles(r) ? `Ben calls again each time. ${doubles(r)} of 7 moments make him pay twice. ${r.word ? 'Choose one of them above and let Ben call again, to see why.' : 'Now change what Ben says.'}` : 'Ben calls again each time, and no moment makes him pay twice.'}{!doubles(r) && !twice && ' Now take the word away and see what happens.'}</p></>
          : <span className="note">Ben calls again after each of them, with the rules above.</span>}
      </div>
    </div>
  )
}
