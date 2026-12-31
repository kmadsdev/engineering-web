import { useState, type ReactNode } from 'react'
import { Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { broken, call, order, orders, out, over, says, START, type Call, type Way, type Ways, type Who } from './model'

type Part = 'old' | 'again' | 'sentence' | 'line' | 'mixed'
const NAMES = ['Yannis', 'Aylin'], GUESTS = ['Caspar', 'Ngozi'], PLACES = ['Counter in the North', 'Counter in the South']
const WAYS: Record<Part, Ways> = { old: ['old', 'old'], again: ['again', 'again'], sentence: ['sentence', 'sentence'], line: ['line', 'line'], mixed: ['sentence', 'old'] }
const TABS = [['old', 'The old way'], ['again', 'Look again'], ['sentence', 'One sentence'], ['line', 'Stay on the line'], ['mixed', 'Only Yannis learns']] as const
const ALL = Object.fromEntries(TABS.map(([p]) => [p, orders(WAYS[p])])) as Record<Part, ReturnType<typeof orders>>
const isSafe = (p: Part) => !ALL[p].some(broken)

/** What a teller says, before the call and in the list of calls. */
const words = (say: Call['say'], way: Way) => ({
  ask: way === 'line' ? '“Don’t hang up. How much is on number 7?”' : '“How much is on number 7?”', more: '“I’m asking again: how much is on number 7?”',
  now: '“Number 7 now has 20.”', take: '“Take 80 from number 7, if there are 80.”', busy: 'hears the busy tone and has to try again.',
})[say]
const answer = (c: Call) => c.say === 'busy' ? '' : c.say === 'now' ? ' Volker writes 20.' : c.say === 'take' ? (c.yes ? ' Volker looks, writes 20 and says “Yes.”' : ' Volker looks and says “No.”') : ` “${c.hears}.”`

const INTRO: Record<Part, ReactNode> = {
  old: <><b>Caspar and Ngozi share account number 7, with 100 in it.</b> Each wants to surprise the other, and asks for 80. A teller asks Volker first, then counts the money and reports. You decide who calls next. Can both get their 80?</>,
  again: <><b>The bank says: look again before you pay.</b> So each teller asks a second time, just before the report. Can you still get both paid?</>,
  sentence: <><b>Now nobody asks “how much?” any more.</b> Volker looks and writes in the same call. Can you still get both paid?</>,
  line: <><b>Here a teller asks, and doesn’t hang up until the report is made.</b> Volker has only one telephone. Can you still get both paid?</>,
  mixed: <><b>Yannis has learned the one sentence. Aylin still works in the old way.</b> Can you still get both paid?</>,
}
const BROKE: Record<Part, ReactNode> = {
  old: <>When each teller heard “100”, it was true. When they acted on it, it could be old already. {ALL.old.filter(broken).length} of the {ALL.old.length} possible orders end like this.</>,
  again: <>The second look is a look too, and there’s a gap behind it. {ALL.again.filter(broken).length} of the {ALL.again.length} orders end like this. In a real bank it happens less often than before, because the gap is short. But it happens.</>,
  sentence: null, line: null,
  mixed: <>Volker checked for Yannis, and that was right. Then Aylin reported a number from before, and nobody checked it. It’s {ALL.mixed.filter(broken).length} of {ALL.mixed.length} orders, and one is enough.</>,
}
const HOLDS: Partial<Record<Part, ReactNode>> = {
  sentence: <><b>Right, nobody can.</b> Two calls have only two orders, and both pay 80 once. Looking and writing are one step now, so nothing fits in between.</>,
  line: <><b>Right, nobody can.</b> Whoever calls in between hears the busy tone. The price: while one teller counts notes, nobody in the whole bank can ask Volker anything.</>,
}

export default function BreakTheBank({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<Part>('old')
  const [done, tick] = useParts(5, () => onSolved('A check is a sentence about the past. It helps only if nothing can happen between the look and the act: in one step, or behind one lock. And a cure is worth something only if everybody uses it.'))
  const [bank, setBank] = useState(START), [claim, setClaim] = useState(false)
  const [tried, setTried] = useState<Record<Part, readonly string[]>>({ old: [], again: [], sentence: [], line: [], mixed: [] }), [busy, setBusy] = useState(false)
  const ways = WAYS[part], at = TABS.findIndex(([p]) => p === part), end = over(bank), bad = broken(bank), last = bank.calls.at(-1), all = ALL[part], seen = tried[part]
  const again = () => { setBank(START); setClaim(false) }
  const open = (p: Part) => { setPart(p); again() }
  const ring = (who: Who) => {
    if (bank.done[who]) return
    const b = call(bank, who, ways)
    setBank(b); setClaim(false)
    if (b.calls.at(-1)!.say === 'busy') setBusy(true)
    if (!over(b)) return
    if (!seen.includes(order(b))) setTried({ ...tried, [part]: [...seen, order(b)] })
    if (broken(b)) tick(at)
  }
  // Only somebody who has seen every order may say that none of them is bad
  const proven = isSafe(part) && seen.length === all.length && (part !== 'line' || busy)
  const say = () => { setClaim(true); if (proven) tick(at) }
  const winner = bank.paid[0] ? 0 : 1
  const teller = (who: Who) => {
    const next = says(bank, who, ways), slip = bank.slip[who], her = who ? 'her' : 'his'
    return (
      <div className="teller">
        <p><b>{NAMES[who]}</b><small>{PLACES[who]}</small></p>
        <p className="teller-guest">{bank.paid[who] ? <><b className="notes">80</b> {GUESTS[who]} has the money.</> : bank.done[who] ? <>“No.” {GUESTS[who]} gets nothing.</> : <>{GUESTS[who]} waits for 80.</>}</p>
        <p className="teller-slip">{slip === null ? `Nothing on ${her} slip` : <>On {her} slip: <b>{slip}</b></>}</p>
        <p className="teller-next">{next ? <><small>Next:</small> {words(next, ways[who])}</> : 'Has no more calls to make.'}</p>
        <button type="button" className="button primary" onClick={() => ring(who)} aria-disabled={!next}>{NAMES[who]} calls</button>
      </div>
    )
  }
  return (
    <div className="bank" ref={box}>
      <Goals parts={[
        [done[0], 'The old way: get 160 out of an account with 100.'],
        ...(['“Look again before you pay”', '“Take 80, if there are 80”', '“Stay on the line”', 'Only Yannis uses the one sentence'].map((t, i) => [done[i + 1], `${t}: break it, or say that nobody can.`] as const)),
      ]} />
      <Pick label="How the tellers work" value={part} options={TABS} onChange={open} />
      <div className="bank-hall">
        <div className="volker"><p><b>Volker</b><small>Head office, one telephone</small></p>
          <p className="bank-card"><small>Number 7</small>{bank.card !== 100 && <s>100</s>}<b>{bank.card}</b></p>
          <p className="bank-out">Paid out: <b className={bad ? 'bad' : undefined}>{out(bank)}</b></p></div>
        {teller(0)}{teller(1)}
      </div>
      <div className={`verdict-box ${claim ? (proven ? 'ok' : 'bad') : end ? (bad || isSafe(part) ? 'ok' : '') : ''}`} role="status">
        {claim ? proven ? HOLDS[part]
          : isSafe(part) ? <><b>How do you know?</b> {seen.length < all.length ? `One order that goes well proves nothing: the old way goes well in ${ALL.old.length - ALL.old.filter(broken).length} of its ${ALL.old.length} orders. Here you’ve seen ${seen.length} of the ${all.length} orders in which the calls can come. Try the ${seen.length ? 'other one' : 'orders'} first.` : 'Nobody has called yet while the other one was on the line. Try that first.'}</>
            : bad ? <><b>But you’ve just done it.</b> 160 is paid out.</> : <><b>Somebody can.</b> You’ve seen {seen.length} of the {all.length} orders in which the calls can come. Let one teller call between the last look and the report of the other one.</>
          : !last ? INTRO[part]
            : end ? bad ? <><b>160 out of an account with 100, and the card says 20.</b> {BROKE[part]}</>
              : <><b>Only {GUESTS[winner]} gets 80, and that’s right.</b> {isSafe(part) ? seen.length < all.length || (part === 'line' && !busy) ? part === 'line' && seen.length === all.length ? 'Now call once while the other one is on the line.' : 'Does another order break it?' : 'You’ve seen every order. What do you say: can somebody break it?' : `${NAMES[winner]} was finished before ${NAMES[1 - winner]} looked for the last time. Start again, and call in between.`}</>
              : last.say === 'busy' ? <><b>Beep, beep, beep.</b> {NAMES[bank.line!]} is still on the line, so {NAMES[last.who]} has to wait.</>
                : <><b>{NAMES[last.who]}:</b> {words(last.say, ways[last.who])}{answer(last)} {last.say === 'now' || last.say === 'take' ? '' : last.yes ? 'That’s enough.' : 'That’s too little.'}</>}
      </div>
      <div className="hero-row flat">
        <button type="button" className="button" onClick={again} aria-disabled={!bank.calls.length && !claim}>Start again</button>
        {part !== 'old' && <button type="button" className="button" onClick={say}>Nobody can break this</button>}
        {done[at] && at < 4 && <button type="button" className="button" onClick={() => { again(); next(TABS[at + 1][0]) }}>Next: {at === 3 ? 'only Yannis learns' : TABS[at + 1][1].toLowerCase()}</button>}
      </div>
      <div className="bank-tried"><span>Orders you’ve seen: {seen.length} of {all.length}</span><i aria-hidden="true">{all.map((o) => <u key={order(o)} className={seen.includes(order(o)) ? (broken(o) ? 'bad' : 'ok') : undefined} />)}</i></div>
      <ol className="bank-calls" aria-label="Calls">{bank.calls.map((c, i) => <li key={i}><b>{NAMES[c.who]}</b> {words(c.say, ways[c.who])}{answer(c)}</li>)}</ol>
    </div>
  )
}
