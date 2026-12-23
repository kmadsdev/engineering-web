import { useEffect, useRef, useState } from 'react'
import { Icon, Status } from '../../ui'
import { Pick } from '../kit'
import type { LabProps } from '../registry'
import { allOrders, ANA, clara, next, over, play, START, wrong, type Rules, type Step, type Who, type World } from './model'

const SAY: Record<Step, string> = { look: 'Look into the cache', read: 'Read the price in the database', store: 'Store the price in the cache', commit: 'Change the price to 49', delete: 'Delete the copy' }
const SHORT: Record<Step, string> = { look: 'look', read: 'read', store: 'store', commit: '49', delete: 'delete' }

export default function Race({ onSolved }: LabProps) {
  const [rules, setRules] = useState<Rules>({ token: false, early: false })
  const [order, setOrder] = useState<Who[]>([])
  const [all, setAll] = useState(false)
  const box = useRef<HTMLDivElement>(null)
  // The button of a finished step disappears. Somebody who uses the keyboard goes on with the next one
  useEffect(() => { if (order.length && document.activeElement === document.body) (box.current!.querySelector<HTMLElement>('.step.now') ?? box.current!.querySelector<HTMLElement>('.race-log button:enabled'))?.focus({ preventScroll: true }) }, [order])
  const w = order.reduce((x: World, who) => play(x, who, rules), START)
  const change = (r: Rules) => { setRules(r); setOrder([]) }
  const go = (who: Who) => {
    const next = [...order, who]
    setOrder(next)
    const end = next.reduce((x: World, y) => play(x, y, rules), START)
    if (over(end) && wrong(end) && !rules.token && !rules.early) onSolved('Ana read 59 before the change and stored it after the delete. The delete came too early to help, and nothing comes later to correct it. Now turn the lease token on and try the same order.')
  }
  const orders = allOrders(rules)
  const bad = orders.filter((o) => o.wrong).length
  const Actor = ({ who, name, job, steps }: { who: Who; name: string; job: string; steps: Step[] }) => {
    const done = order.filter((o) => o === who).length
    const now = next(w, who, rules)
    return (
      <div className={`actor ${who}`}>
        <p className="actor-name"><b>{name}</b><span>{job}</span></p>
        <ol>{steps.map((s, i) => <li key={s}>{i === done && now ? <button type="button" className="step now" onClick={() => go(who)}><span className="tab-n">{i + 1}</span>{SAY[s]}</button> : <span className={`step ${i < done ? 'done' : 'later'}`}>{i < done ? <Icon name="check" /> : <span className="tab-n">{i + 1}</span>}{SAY[s]}</span>}</li>)}</ol>
        {who === 'ana' && <p className="carry">{w.ana !== null && !w.log.some((l) => l.step === 'store') ? <>carries <b className="tag">{w.ana}</b></> : 'carries nothing'}{rules.token && <> {w.slip === 'out' && <>and token <b className="tag">7001</b></>}{w.slip === 'gone' && <s>token 7001</s>}</>}</p>}
      </div>
    )
  }
  return (
    <div className="race" ref={box}>
      <div className="lab-row">
        <Pick label="Rule of the cache" value={rules.token ? 'token' : 'plain'} options={[['plain', 'Store everything'], ['token', 'Lease token']]} onChange={(v) => change({ ...rules, token: v === 'token' })} />
        <Pick label="Clara’s order" value={rules.early ? 'early' : 'right'} options={[['right', 'Change, then delete'], ['early', 'Delete, then change']]} onChange={(v) => change({ ...rules, early: v === 'early' })} />
      </div>
      <p className="note">You decide who does the next step. Nobody has asked for the red shoe yet, so the cache is empty.</p>
      <div className="race-stage">
        <Actor who="ana" name="Ana’s request" job="wants the price of the red shoe" steps={ANA} />
        <div className="stores">
          <div className={`store${over(w) && wrong(w) ? ' bad' : ''}`}><span>Cache</span><b>{w.cache ?? 'empty'}</b>{rules.token && w.slip === 'out' && <span className="slip">token 7001 is out</span>}</div>
          <div className="store db"><span>Database</span><b>{w.database}</b></div>
        </div>
        <Actor who="clara" name="Clara’s request" job="changes the price from 59 to 49" steps={clara(rules)} />
      </div>
      <div className="race-log">
        <ol aria-live="polite">{w.log.map((l, i) => <li key={i} className={l.who}><span className="num">{i + 1}</span>{l.text}</li>)}{!w.log.length && <li className="note">Your steps appear here.</li>}</ol>
        <div className="actions"><button type="button" className="button small" disabled={!order.length} onClick={() => setOrder(order.slice(0, -1))}>One step back</button><button type="button" className="button small" disabled={!order.length} onClick={() => setOrder([])}>Start again</button></div>
      </div>
      {over(w) && <div className={`verdict-box ${wrong(w) ? 'bad' : 'ok'}`} role="status">{wrong(w)
        ? <><Status kind="bad">The cache is wrong</Status><p>It says {w.cache}, the database {w.database}. Every shopper from now on gets {w.cache}, until the copy expires.{rules.early && ' With the delete before the change, this is easy to hit.'}{rules.token && ' The token didn’t help: the delete was over before Ana got it, so it was still valid.'}</p></>
        : <><Status kind="ok">The cache is right</Status><p>{w.refused ? 'The late store was refused. The cache is empty, and the next shopper fetches 49.' : w.cache === null ? 'It’s empty. The next shopper fetches 49.' : `It says ${w.cache}, and so does the database.`} {!rules.token && !rules.early && 'Try another order.'}</p></>}</div>}
      <details className="orders" open={all} onToggle={(e) => setAll(e.currentTarget.open)}><summary>Show every order that can happen ({orders.length})</summary>
        <p>{bad === 0 ? `None of the ${orders.length} orders leaves a wrong price.` : `${bad} of the ${orders.length} orders ${bad === 1 ? 'leaves' : 'leave'} a wrong price.`} Choose one to see its steps.{bad === 1 && !rules.token && ' One of ten doesn’t mean one time in ten: the change has to fall into about a millisecond.'}</p>
        <ul>{orders.map((o, i) => { let a = 0, c = 0; return <li key={i}><button type="button" onClick={() => setOrder(o.order)} aria-pressed={o.order.join() === order.join()}>{o.order.map((who, k) => <span key={k} className={`chip ${who}`}>{SHORT[who === 'ana' ? ANA[a++] : clara(rules)[c++]]}</span>)}<Status kind={o.wrong ? 'bad' : 'ok'}>{o.wrong ? 'wrong' : 'right'}</Status></button></li> })}</ul>
        <p className="note"><span className="chip ana">Ana</span> <span className="chip clara">Clara</span></p></details>
    </div>
  )
}
