import { useEffect, useRef, useState } from 'react'
import { Icon, Status } from '../../ui'
import { Goals, Pick } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { ask, BASE, call, deliver, leaders, MAJORITY, move, name, order, power, restless, solved, start, type Group, type Message } from './model'

const list = (x: string[]) => new Intl.ListFormat('en-US').format(x)
/** One message in the words of the page. */
function words(m: Message) {
  switch (m.kind) {
    case 'ask': return `“I want to lead term ${m.term}. My last line is ${m.last[1]}, from term ${m.last[0]}. Do you vote for me?”`
    case 'vote': return m.yes ? '“Yes, you have my vote.”' : '“No.”'
    case 'append': return m.entries.length ? `“I lead term ${m.term}. After line ${m.prev} comes ${m.entries.map((e, i) => `line ${m.prev + 1 + i}, ${e.what ? `${e.what}’s order` : 'empty'}`).join(', and ')}.”` : `“I still lead term ${m.term}.”`
    case 'got': return m.yes ? `“I have everything up to line ${m.have}.”` : m.have ? '“No. I lack the line before.”' : `“No. It’s term ${m.term} already.”`
  }
}
const step = (g: Group) => (g.way.length ? deliver(g) : call(g))
const busy = (g: Group) => g.way.length > 0 || restless(g)

export default function Leader({ onSolved }: LabProps) {
  const [g, set] = useState<Group>(start)
  const [runs, setRuns] = useState(false)
  const count = useRef(0)
  const lead = leaders(g), m = g.way[0], cut = g.servers.filter((s) => s.side).length
  const go = (next: Group) => {
    set(next)
    if (next.check && solved(next) && !solved(g)) onSolved('Two machines can believe that they lead, but a confirmation needs three of five, and only one of them can reach three. An order that three have can’t get lost: a new leader needs three votes, and one of the voters has the order and refuses everybody who lacks it.')
  }
  useEffect(() => {
    if (!runs) return
    if (!busy(g) || count.current > 80) { setRuns(false); return }
    const t = setTimeout(() => { count.current++; go(step(g)) }, 650)
    return () => clearTimeout(t)
  })
  const toEnd = () => { let x = g; for (let i = 0; i < 200 && busy(x); i++) x = step(x); setRuns(false); go(x) }
  return (
    <div className="vote">
      <p className="note">Five machines keep the same list of orders. S1 leads, in period 7, called term 7. Lines up to {BASE} are the same everywhere. A new line counts when the leader knows that {MAJORITY} of 5 have it. Nothing moves until you say so.</p>
      <Goals parts={[
        [g.seen.two, 'Cut S1 off, and let another machine ask for votes, until two believe that they lead.'],
        [g.seen.only, 'Send an order to each of the two, and see which one is confirmed.'],
        [g.seen.lost, 'Connect S1 again, and see its order disappear.'],
        [g.seen.refused, 'Try to lose a confirmed order: cut one machine off, get an order confirmed, connect the machine and let it ask for votes at once.'],
      ]} />
      <div className="machines">{g.servers.map((s, i) => {
        const leads = s.on && s.role === 'leader', old = s.log.length - 3
        return (
          <section key={i} className={`machine${leads ? ' leads' : ''}${s.on ? '' : ' dead'}${s.side ? ' away' : ''}${m && (m.from === i || m.to === i) ? ' talks' : ''}`}>
            <LabHeading>{name(i)} <span className="machine-term">{s.on ? `term ${s.term}` : 'off'}</span></LabHeading>
            <p className="machine-role">{!s.on ? <Status kind="off">Off. Its disk keeps the list</Status> : leads ? <b className="crown">Leads</b> : s.role === 'candidate' ? `Asks for votes: has ${s.votes.length} of ${MAJORITY}` : 'Follows'}{s.on && s.side ? <span className="machine-cut">cut off</span> : null}</p>
            <ol className="lines" aria-label={`The last lines of ${name(i)}`}>
              <li className="sure"><b>{old > 0 ? BASE + old : BASE}</b><span>all before</span></li>
              {s.log.map((e, k) => k >= old && <li key={k} className={BASE + 1 + k <= s.commit ? 'sure' : ''}><b>{BASE + 1 + k}</b><span>{e.what || 'empty'}</span><small>term {e.term}</small></li>)}
            </ol>
            <div className="machine-do">
              <button type="button" className="button" disabled={!s.on} onClick={() => go(leads ? order(g, i) : ask(g, i))} aria-label={leads ? `Send an order to ${name(i)}` : `${name(i)}: ask for votes`}>{leads ? 'Send an order' : 'Ask for votes'}</button>
              <button type="button" className="button quiet" onClick={() => go(move(g, i))} aria-label={`${s.side ? 'Connect' : 'Cut off'} ${name(i)}`}>{s.side ? 'Connect' : 'Cut off'}</button>
              <button type="button" className="button quiet" onClick={() => go(power(g, i))} aria-label={`Switch ${name(i)} ${s.on ? 'off' : 'on'}`}>{s.on ? 'Switch off' : 'Switch on'}</button>
            </div>
          </section>)
      })}</div>
      <div className="post-bar">
        {g.says[0] && <p className="post-last">{g.says[0]}</p>}
        <p className="post-next">{m ? <><b>{name(m.from)} to {name(m.to)}:</b> {words(m)} {g.way.length > 1 && <span className="note">{g.way.length - 1} more on the way</span>}</> : !lead.length ? 'Nobody leads. Let one machine ask for votes.' : restless(g) ? `No message is on the way. ${list(lead.map(name))} can call the others.` : 'All is quiet. Send an order, cut a machine off, or let one ask for votes.'}</p>
        <div className="hero-row flat">
          {/* A button that switched itself off would drop the keyboard's focus, so these three only say that they're off */}
          <button type="button" className="button primary" aria-disabled={!m && !lead.length} onClick={() => (m || lead.length) && go(step(g))}>{m || !lead.length ? 'Next message' : lead.length > 1 ? 'The leaders call' : 'The leader calls'}</button>
          <button type="button" className="button" aria-disabled={!busy(g) && !runs} onClick={() => { if (!busy(g) && !runs) return; count.current = 0; setRuns(!runs) }}><Icon name={runs ? 'pause' : 'play'} /> {runs ? 'Stop' : 'Let it run'}</button>
          <button type="button" className="button quiet" aria-disabled={!busy(g)} onClick={() => busy(g) && toEnd()}>To the end</button>
        </div>
      </div>
      <div className="vote-foot">
        <section><LabHeading>What has just happened</LabHeading>
          <ol className="vote-log" role="log">{g.says.length ? g.says.slice(0, 5).map((t, i) => <li key={g.says.length + t + i} className={i ? 'note' : ''}>{t}</li>) : <li className="note">Nothing yet.</li>}</ol></section>
        <section><LabHeading>The orders</LabHeading>
          {g.orders.length ? <ul className="vote-orders">{g.orders.slice(-5).map((o) => <li key={o.what}><b>{o.what}</b> <Status kind={o.gone ? 'bad' : o.confirmed ? 'ok' : 'warn'}>{o.gone ? (o.confirmed ? 'Confirmed, and lost!' : 'Lost. Nobody was told yes') : o.confirmed ? 'Confirmed' : 'No answer yet'}</Status></li>)}</ul> : <p className="note">Send one to the machine that leads.</p>}</section>
      </div>
      <div className="lab-row"><Pick label="Who gets a vote" value={g.check ? 'rule' : 'any'} options={[['rule', 'Only a list that isn’t older than mine'], ['any', 'Anybody who asks']]} onChange={(v) => { setRuns(false); set(start(v === 'rule')) }} />
        <button type="button" className="button" onClick={() => { setRuns(false); set(start(g.check)) }}>Start again</button>
        {!g.check && <p className="note lab-says">{g.seen.broken ? <Status kind="bad">A confirmed order is gone, and no machine reports an error. That’s why the rule exists.</Status> : 'The rule is off, and everything starts again. The way of the fourth step now loses a confirmed order. This doesn’t count for the task.'}</p>}</div>
      {cut > 1 && <p className="note">The {cut} machines that are cut off hear each other.</p>}
    </div>
  )
}
