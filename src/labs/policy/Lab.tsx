import { useState } from 'react'
import { Icon, Status } from '../../ui'
import { useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { CALLERS, CHECKS, decide, FIRST, RULES, type Rule } from './model'

const KIND = { yes: 'Yes', never: 'Never', limit: 'Limit' } as const

export default function Policy({ onSolved }: LabProps) {
  const [r, set] = useState(FIRST)
  const answers = CALLERS.map((c) => decide(c, r))
  const [shop, thief] = answers
  useSettled(shop.allow && !thief.allow, () => onSolved('The keys are real, so the thief passes the first check like the shop. What the thief doesn’t have is the way: the request doesn’t come through the shop’s private door. A “never” that asks for the way makes stolen keys worthless, and everything that says yes can stay.'))
  const hint = r.AWSRevokeOlderSessions && !shop.allow && !thief.allow ? 'The thief has the shop’s own keys, so this stops both. The shop comes back when its servers have new keys. The hole stays for the next thief.'
    : !shop.allow && !thief.allow ? 'Both are out. Whoever takes a yes away takes it from the shop too, because the two use the same role.' : shop.allow && thief.allow ? 'Both get the file. The two requests carry the same name.' : ''
  return (
    <div className="policy">
      <p className="note">The program <code>checkout</code> of a ticket shop reads the seat map of a hall. The file is in a storage bucket of another account. Its keys were handed out at 08:40, and somebody copied them. Turn sentences on and off, and see who gets the file.</p>
      <p className="short" aria-hidden="true"><b>Shop</b> {shop.allow ? <Status kind="ok">gets it</Status> : <Status kind="bad">refused</Status>} <b>Thief</b> {thief.allow ? <Status kind="bad">gets it</Status> : <Status kind="ok">refused</Status>}</p>
      <div className="rules">{RULES.map((x) => (
        <label key={x.id} className={`rule ${x.kind}${r[x.id] ? ' on' : ''}`}><input type="checkbox" role="switch" checked={r[x.id]} onChange={() => set({ ...r, [x.id]: !r[x.id as Rule] })} />
          <span><b><i>{KIND[x.kind]}</i> {x.says}</b><small>{x.where} · <code>{x.id}</code></small></span></label>
      ))}</div>
      <div className="answers">{CALLERS.map((c, i) => { const a = answers[i]; return (
        <section key={c.id} className={a.allow ? 'yes' : 'no'}>
          <LabHeading>{c.name}</LabHeading><p className="note">{c.what}</p>
          <p role="status">{a.allow ? <Status kind="ok">Gets the file</Status> : <Status kind="bad">Refused at check {a.stop}</Status>}</p>
          <ol>{CHECKS.map((q, k) => { const n = k + 1, st = n < a.stop ? 'pass' : n === a.stop ? 'stop' : 'later'; return <li key={q} className={st}><span className="tick">{st === 'later' ? '·' : <Icon name={st === 'pass' ? 'check' : 'cross'} size={14} />}</span><span>{q}{n === a.stop && <b> {a.by === 'no yes' ? 'Nobody says yes.' : a.by === 'not inside' ? 'No.' : <><code>{a.by}</code> fits.</>}</b>}{st === 'later' && <span className="vh"> (not asked)</span>}</span></li> })}</ol>
        </section>) })}</div>
      {hint && <p className="verdict-box info" role="status">{hint}</p>}
      <p className="note">The file is also locked with a key, and that key asks the same questions once more. The lab leaves this out.</p>
    </div>
  )
}
