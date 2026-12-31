import { useState } from 'react'
import { Status } from '../../ui'
import { Pick, useSettled } from '../kit'
import type { LabProps } from '../registry'
import { BROWSERS, carries, FIRST, header, REQUESTS, wrongIn, type Browser, type SameSite } from './model'

const SHORT: Record<string, string> = { own: 'Sami', link: 'the link', form: 'the form', picture: 'the picture', wifi: 'the café', shop: 'the shop', script: 'the script' }
const list = (x: string[]) => new Intl.ListFormat('en-US').format(x)
const Switch = ({ on, name, says, flip }: { on: boolean; name: string; says: string; flip(): void }) =>
  <label className={`rule${on ? ' on' : ''}`}><input type="checkbox" role="switch" checked={on} onChange={flip} /><span><b><code>{name}</code></b><small>{says}</small></span></label>

export default function Cookie({ onSolved }: LabProps) {
  const [t, set] = useState(FIRST)
  const [b, setB] = useState<Browser>('Chrome')
  const wrong = wrongIn(t, b), elsewhere = BROWSERS.filter((x) => x !== b && wrongIn(t, x).length)
  useSettled(!wrong.length && !elsewhere.length, () => onSolved('Four words on the back of the tag, and one that you leave out. Leaving out Domain keeps the number at one host. Secure and HttpOnly guard against copying. A written Lax stops errands for strangers and still lets a link open. It doesn’t stop a neighbor: a shop below orchard.example counts as the same site, so an application that moves money needs a second check.'))
  return (
    <div className="cookie">
      <p className="note">Sami logs in to his dashboard, and the server gives his browser the number 8131. The browser shows it by itself. The rules on the back decide when. The blue lines should carry it, and nothing else.</p>
      <div className="tag-back">
        <div className="tag-front"><span>session</span><b>8131</b></div>
        <div className="rules">
          <Switch on={t.domain} name="Domain=orchard.example" says="Every host below orchard.example may see it" flip={() => set({ ...t, domain: !t.domain })} />
          <Switch on={t.path === '/orders'} name="Path=/orders" says="Only for addresses below /orders" flip={() => set({ ...t, path: t.path === '/' ? '/orders' : '/' })} />
          <Switch on={t.secure} name="Secure" says="Only on an encrypted way" flip={() => set({ ...t, secure: !t.secure })} />
          <Switch on={t.httpOnly} name="HttpOnly" says="Not for scripts in the page" flip={() => set({ ...t, httpOnly: !t.httpOnly })} />
        </div>
        <Pick label="SameSite: when another site sends you" value={t.sameSite} options={[['missing', 'missing'], ['Strict', 'Strict'], ['Lax', 'Lax'], ['None', 'None']]} onChange={(sameSite: SameSite) => set({ ...t, sameSite })} />
        <Pick label="Sami’s browser" value={b} options={[['Chrome', 'Chrome'], ['Firefox', 'Firefox'], ['Safari', 'Safari']]} onChange={(x: Browser) => setB(x)} />
      </div>
      <p className="set-cookie"><code>{header(t)}</code></p>
      <p className="verdict-box info" role="status">{wrong.length ? `Not right in ${b}: ${list(wrong.map((r) => SHORT[r.id]))}.` : elsewhere.length ? `All seven are right in ${b}. But not in ${elsewhere.join(' and ')}. Change the browser and see why.` : 'All seven are right, in all three browsers.'}</p>
      <ul className="errands">{REQUESTS.map((r) => { const a = carries(r, t, b), good = a.carries === r.wanted; return (
        <li key={r.id} className={`${r.wanted ? 'wanted' : ''}${good ? '' : ' bad'}`}>
          <p><b>{r.who}</b> {r.does}<br /><code>{r.address}</code></p>
          <span className={`mini-tag${a.carries ? '' : ' none'}`}>{a.carries ? '8131' : 'no tag'}</span>
          <p><Status kind={good ? 'ok' : 'bad'}>{r.wanted ? (a.carries ? 'He’s logged in' : 'He has to log in again') : a.carries ? 'Gets the number' : 'Gets nothing'}</Status><br /><span className="note">{a.why}</span></p>
        </li>) })}</ul>
      {b === 'Chrome' && t.sameSite === 'missing' && <p className="note">In its first two minutes, Chrome still sends such a cookie with a strange form. The lab shows it after that.</p>}
    </div>
  )
}
