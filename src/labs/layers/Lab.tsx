import { useState } from 'react'
import { Icon } from '../../ui'
import { fmt, Goals, Range, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { keeps, play, PROMISES, wrong, type Day, type Layer, type Order, type Promised, type Visit } from './model'

const FIRST: Order = ['login', 'cache', 'retry', 'limit', 'count']
const sec = (ms: number) => (ms < 1000 ? `${fmt(ms)} ms` : `${(ms / 1000).toFixed(2)} s`)
const job = (l: Layer, limit: number) => ({ count: 'notes each visit: did it work, and how long did it take?', login: 'checks who asks, and writes the child’s name on the question.', cache: 'keeps a copy of each page, and finds it again by the name of the question.', retry: 'asks again if nothing came, three times in all.', limit: `gives up after ${fmt(limit)} ms.` })[l]
const NAME: Record<Promised, string> = { private: 'Everybody sees only their own child.', recovers: 'After an error and a silence the page still comes.', patient: 'Nobody waits longer than 2.5 s.', truthful: 'The counter notes what the parents saw.', modest: 'One visit asks the login service only once.' }

/** What a person sees if the promise is broken. */
function harm(p: Promised, d: Day): string {
  const [one, , ines, stranger] = d.visits, reads = (v: Visit) => /fatou/.test(v.result), n = d.notes.length
  return {
    private: reads(ines) ? `Ines reads Fatou’s page${reads(stranger) ? ', and so does a stranger' : ''}.` : 'Ines doesn’t get Leo’s page.',
    recovers: `Gaspar gets no page at his first visit, after ${sec(one.ms)}.`,
    patient: `Gaspar waits ${sec(Math.max(...d.visits.map((v) => v.ms)))} for his photos.`,
    truthful: n === 5 ? 'It noted five visits, but not what the parents had.' : `It noted ${n} ${n === 1 ? 'visit' : 'visits'}. There were 5.`,
    modest: `It was asked ${Math.max(...d.visits.map((v) => v.asked))} times for one visit.`,
  }[p]
}
const THE: Record<Layer, string> = { count: 'the counter', login: 'the login', cache: 'the cache', retry: 'the retries', limit: 'the limit' }
const and = (l: readonly string[]) => new Intl.ListFormat('en-US').format(l)
const WHO = ['Gaspar opens “Today”. The server sends an error, then nothing, then the page.', 'Gaspar opens “Today” again.', 'Ines, Leo’s mother, opens “Today”.', 'A stranger without a login opens “Today”.', 'Gaspar opens the photos. The server stays silent.']
const sees = (v: Visit) => { const m = /page of \/(fatou|leo)/.exec(v.result); return m ? `${m[1] === 'leo' ? 'Leo’s' : 'Fatou’s'} page` : v.result === 'please log in' ? '“Please log in”' : 'no page' }

export default function FatousPage({ onSolved }: LabProps) {
  const { box } = usePart('all')
  const [done, tick] = useParts(4, () => onSolved('All layers did their job in every order. The order decides what each one gets to see. Only some pairs matter, and it pays to know which. And when no order is right, a value or a promise has to change, and no more swapping helps.'))
  const [order, setOrder] = useState<Order>(FIRST), [limit, setLimit] = useState(1000), [day, setDay] = useState<Day | null>(null), [moved, setMoved] = useState('')
  const [seen, setSeen] = useState<readonly string[]>([]), [claim, setClaim] = useState(false)
  const move = (i: number, by: number) => { const next = [...order], [x] = next.splice(i, 1); next.splice(i + by, 0, x); setOrder(next); setDay(null); setClaim(false); setMoved(`${x} is now layer ${i + by + 1} of 5.`) }
  const send = () => {
    const d = play(order, limit), n = keeps(d)
    setDay(d); setClaim(false); setMoved('')
    if (!done[2]) setSeen((s) => [...new Set([...s, n === 4 ? (d.kept.patient ? 'recovers' : 'patient') : '', order.join()].filter(Boolean))])
    if (/fatou/.test(d.visits[2].result)) tick(0)
    if (n >= 4) tick(1)
    if (n === 5) tick(3)
  }
  const slow = seen.includes('patient'), lost = seen.includes('recovers'), proven = slow && lost
  const say = () => { setClaim(true); if (proven) tick(2) }
  const n = day ? keeps(day) : 0, tried = seen.filter((s) => s.includes(',')).length
  // Each broken promise names the layers that stand wrong
  const why = (p: Promised): string => {
    const w = wrong(order, p)
    if (!w.length) return `The limit of ${fmt(limit)} ms ends even a visit that goes well: the login takes 20 ms, and the server 200.`
    return {
      private: 'The cache lies outside the login. There the question is only called “Today”, so the first copy is given to everybody.',
      truthful: `The counter lies inside ${and(w.map((l) => THE[l]))}. It sees only what ${w.length > 1 ? 'they let' : w[0] === 'retry' ? 'the retries let' : 'it lets'} through, and not the time that ${w.length > 1 || w[0] === 'retry' ? 'they take' : 'it takes'}.`,
      modest: 'The login lies inside the retries, so each new try asks it again.',
      recovers: `The limit lies outside the retries. The silence uses up all of its ${fmt(limit)} ms, and no time is left for another try.`,
      patient: `The limit lies inside the retries, so each of the three tries may take ${fmt(limit)} ms.`,
    }[p]
  }
  return (
    <div className="stack-lab" ref={box}>
      <Goals parts={[
        [done[0], 'Do some harm first: make Ines read Fatou’s page.'],
        [done[1], 'Keep four of the five promises.'],
        [done[2], 'Keep all five, or say that no order can.'],
        [done[3], 'Then change one value, and keep all five.'],
      ]} />
      <div className="stack-grid">
        <div>
          <p className="stack-end">A parent’s question comes in here</p>
          <ol className="stack" aria-label="Layers, from the outside to the inside">{order.map((l, i) => (
            <li key={l} style={{ '--in': i } as React.CSSProperties}><p><b>{l}</b> {job(l, limit)}</p>
              <span><button type="button" onClick={() => i && move(i, -1)} aria-disabled={!i} aria-label={`${l}: further out`}>↑</button><button type="button" onClick={() => i < 4 && move(i, 1)} aria-disabled={i === 4} aria-label={`${l}: further in`}>↓</button></span></li>
          ))}</ol>
          <p className="stack-end">The server with the notes about the children</p>
          {done[2] && <div className="stack-limit"><Range label="The limit gives up after" value={limit} min={100} max={1500} step={50} show={`${fmt(limit)} ms`} onChange={(v) => { setLimit(v); setDay(null); setClaim(false) }} /></div>}
          <div className="hero-row flat"><button type="button" className="button primary" onClick={send}>Send the five visits</button>{!done[2] && <button type="button" className="button" onClick={say}>No order can</button>}</div>
          <p className="vh" aria-live="polite">{moved}</p>
        </div>
        <div className={`verdict-box ${claim ? (proven ? 'ok' : 'bad') : day ? (n === 5 ? 'ok' : n < 4 ? 'bad' : '') : ''}`} role="status">
          {claim ? proven ? <><b>Right. The lab has tried all 120 orders, and none keeps five.</b> The limit has to lie inside the retries, or a silence leaves no time for another try. There Gaspar waits a second three times, and that’s too long. No order gives both. So change the value: how long should the limit wait?</>
            : <><b>How do you know?</b> {slow ? 'With the limit inside the retries, Gaspar waits too long. What happens if you put it outside?' : lost ? 'With the limit outside the retries, one silence ends the visit. What happens if you put it inside?' : 'Find an order first that keeps four. Then try to save the fifth promise.'}</>
            : !day ? <><b>{moved || limit !== 1000 ? 'Which promises does it keep now?' : 'The kindergarten’s app has a page “Today” for each parent.'}</b> {moved || limit !== 1000 ? 'Make a guess, and then send the five visits.' : 'Five layers lie around it, and each question goes through them from the outside to the inside. Move a layer with its arrows, and send the visits.'}</>
              : limit < 200 && n < 5 ? <><b>Now even a good answer is cut off.</b> The server needs 200 ms for a page.</>
                : n === 5 ? <><b>All five promises, with the limit at {fmt(limit)} ms.</b> The longest visit takes {sec(Math.max(...day.visits.map((v) => v.ms)))}. The price: a good answer that takes longer than {fmt(limit)} ms is thrown away, three times in a row. Three of the 120 orders do it.</>
                  : <><b>{n === 1 ? 'One promise' : `${n} promises`} kept, {5 - n} broken.</b> {n < 4 ? 'Each broken promise says which layers stand wrong.' : done[2] ? 'The broken promise says which layers stand wrong.' : proven ? 'You’ve now seen both places for the limit. Can any order keep all five?' : tried > 7 ? 'Look at the limit and the retries: which place of the limit saves which promise?' : 'The broken promise says which layers stand wrong. Can you save it too?'}</>}
        </div>
        <ul className="promises" aria-label="Promises">{PROMISES.map((p) => <li key={p} className={day ? (day.kept[p] ? 'ok' : 'bad') : undefined}><Icon name={day ? (day.kept[p] ? 'check' : 'cross') : 'box'} /><span><b>{NAME[p]}</b><small>{day ? (day.kept[p] ? 'Kept.' : <>{harm(p, day)} <i>{why(p)}</i></>) : 'Not tried in this order yet.'}</small></span></li>)}</ul>
      </div>
      <ol className="visits" aria-label="The five visits">{WHO.map((t, i) => { const v = day?.visits[i]; return <li key={t}><span>{t}</span><b className={v && ((i === 3 && sees(v) !== '“Please log in”') || (i === 2 && sees(v) !== 'Leo’s page') || (i < 2 && sees(v) === 'no page')) ? 'bad' : undefined}>{v ? `${sees(v)}, ${sec(v.ms)}` : 'not sent yet'}</b></li> })}</ol>
    </div>
  )
}
