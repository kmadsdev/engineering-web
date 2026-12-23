import { useEffect, useMemo, useState } from 'react'
import { Icon, Status } from '../../ui'
import { Fact, fmt, Pick, Range, useCalm } from '../kit'
import type { LabProps } from '../registry'
import { border, catchUp, CHECKOUT, run, type Setting } from './model'

const SQUARE = 16
const MS = [40, 100, 200, 300, 400, 430, 440, 500, 600, 800, 1000, 1500, 2000, 5000, 10_000, 30_000]
const clock = (t: number) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`

export default function SlowMail({ onSolved }: LabProps) {
  const [s, setS] = useState<Setting>({ mailMs: 40, lines: 20, handover: false, room: 100_000, whenFull: 'wait' })
  const r = useMemo(() => run(s), [s])
  const [t, setT] = useState(0)
  const [playing, setPlaying] = useState(false)
  const [broke, setBroke] = useState(false)
  const calm = useCalm()
  const set = (x: Partial<Setting>) => { setS({ ...s, ...x }); setT(0); setPlaying(false) }
  useEffect(() => {
    if (!playing) return
    if (calm) { setT(CHECKOUT.seconds); setPlaying(false); return }
    const step = setInterval(() => setT((v) => { if (v >= CHECKOUT.seconds) { setPlaying(false); return v } return Math.min(CHECKOUT.seconds, v + 3) }), 50)
    return () => clearInterval(step)
  }, [playing, calm])
  const now = r.seconds[Math.floor(t)]
  const full = now.held >= CHECKOUT.slots - CHECKOUT.ordinary
  useEffect(() => { if (full) setBroke(true) }, [full])
  const saved = broke && s.handover && r.pile > 0 && t >= CHECKOUT.seconds && r.fullAt === null
  useEffect(() => {
    if (!saved) return
    onSolved(s.room > r.pile * CHECKOUT.seconds
      ? `The mail server is as slow as before, and everybody can buy. ${fmt(now.book)} receipts wait in the order book. Once the mail server is fast again, they are sent within ${fmt(catchUp(now.book))} s. The waiting is still there, but no customer stands in it.`
      : 'The order book is full, and orders that don’t fit are refused at once. The shop stays open for everybody else. That was a decision: a full book either refuses or lets people wait.')
  }, [saved]) // eslint-disable-line react-hooks/exhaustive-deps
  const total = CHECKOUT.slots / SQUARE
  const ordinary = Math.round(CHECKOUT.ordinary / SQUARE), stuck = Math.round(now.held / SQUARE)
  const [W, H] = [600, 170]
  const top = s.handover ? Math.max(CHECKOUT.slots, ...r.seconds.map((x) => x.book)) : CHECKOUT.slots
  const path = (f: (x: typeof now) => number) => r.seconds.filter((_, i) => i % 4 === 0 || i === CHECKOUT.seconds).map((x, i) => `${i ? 'L' : 'M'}${((x.t / CHECKOUT.seconds) * W).toFixed(1)} ${(H - (f(x) / top) * H).toFixed(1)}`).join('')
  return (
    <div className="lab-grid mail">
      <div className="lab-stage">
        <div className="total"><b>{clock(t)}</b><span className="note">minutes after the mail server became slow</span>{full ? <Status kind="bad">{fmt(now.refused * 100)} of 100 are turned away</Status> : now.held + CHECKOUT.ordinary > CHECKOUT.slots * 0.6 ? <Status kind="warn">The shop fills up</Status> : <Status kind="ok">Everybody gets in</Status>}</div>
        <div className="squares" role="img" aria-label={`${fmt(Math.min(CHECKOUT.slots, now.held + CHECKOUT.ordinary))} of ${fmt(CHECKOUT.slots)} places are taken, ${fmt(now.held)} of them by orders that wait for the mail server`}>{Array.from({ length: total }, (_, i) => <i key={i} className={i < ordinary ? 'work' : i < ordinary + stuck ? 'stuck' : ''} />)}</div>
        <ul className="legend"><li style={{ '--c': 'var(--charts-palette-categorical-1)' } as React.CSSProperties}><i />Ordinary visitors</li><li style={{ '--c': 'var(--charts-palette-categorical-5)' } as React.CSSProperties}><i />Orders that wait for the mail server</li><li style={{ '--c': 'var(--soft)' } as React.CSSProperties}><i />Free. A square is {SQUARE} places</li></ul>
        <figure className="mini-chart"><svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" aria-hidden="true"><path className="area" d={`${path((x) => x.held + CHECKOUT.ordinary)}L${W} ${H}L0 ${H}Z`} /><path className="area work" d={`${path(() => CHECKOUT.ordinary)}L${W} ${H}L0 ${H}Z`} />{s.handover && <path className="book" d={path((x) => x.book)} />}<line x1={(t / CHECKOUT.seconds) * W} x2={(t / CHECKOUT.seconds) * W} y1="0" y2={H} /></svg>
          <figcaption><span>0:00</span><span>{s.handover ? `Violet line: receipts in the order book. The top is ${fmt(top)}` : `Taken places, of ${fmt(CHECKOUT.slots)}`}</span><span>10:00</span></figcaption></figure>
        <div className="motion-buttons"><button type="button" className="button primary" onClick={() => { if (t >= CHECKOUT.seconds) setT(0); setPlaying(!playing) }}><Icon name={playing ? 'pause' : 'play'} />{playing ? 'Pause' : 'Let ten minutes pass'}</button>
          <input type="range" min={0} max={CHECKOUT.seconds} value={t} aria-label="Time" aria-valuetext={clock(t)} onChange={(e) => { setPlaying(false); setT(Number(e.target.value)) }} style={{ '--at': `${(t / CHECKOUT.seconds) * 100}%` } as React.CSSProperties} /></div>
      </div>
      <div className="lab-controls">
        <Pick label="Who waits for the mail server?" value={s.handover ? 'book' : 'shop'} options={[['shop', 'The shop'], ['book', 'An order book']]} onChange={(v) => set({ handover: v === 'book' })} />
        <Range label="Time for one mail" value={MS.indexOf(s.mailMs)} min={0} max={MS.length - 1} show={`${fmt(s.mailMs)} ms`} onChange={(v) => set({ mailMs: MS[v] })} hint={`With ${s.lines} lines it’s too slow from ${fmt(border(s.lines))} ms on.`} />
        <Range label="Lines to the mail server" value={s.lines} min={10} max={60} step={5} show={String(s.lines)} onChange={(v) => set({ lines: v })} />
        {s.handover && <>
          <Range label="Room in the order book" value={Math.log10(s.room)} min={3} max={5} step={0.5} show={`${fmt(Math.round(s.room / 1000) * 1000)} receipts`} onChange={(v) => set({ room: Math.round(10 ** v) })} hint="Chosen for this lab." />
          <Pick label="When it’s full" value={s.whenFull} options={[['wait', 'Wait'], ['refuse', 'Refuse']]} onChange={(v) => set({ whenFull: v })} />
        </>}
        <dl className="lab-facts">
          <Fact name="Mails" state={r.pile ? 'bad' : 'ok'} note={`${CHECKOUT.orders} orders a second come in`}>{fmt(r.sends, r.sends < 10 ? 1 : 0)}/s can go out</Fact>
          <Fact name="Shop is full" state={r.fullAt === null ? 'ok' : 'bad'} note={r.fullAt === null ? 'not within ten minutes' : 'after the mail server became slow'}>{r.fullAt === null ? 'never' : `after ${fmt(r.fullAt)} s`}</Fact>
          {s.handover && <Fact name="Order book" state={r.bookFullAt === null ? 'ok' : 'warn'} note={r.bookFullAt === null ? 'receipts after ten minutes' : `then ${s.whenFull === 'wait' ? 'orders wait in the shop again' : 'orders are refused, and nobody waits'}`}>{r.bookFullAt === null ? fmt(r.pile * CHECKOUT.seconds) : `full after ${fmt(r.bookFullAt)} s`}</Fact>}
        </dl>
        {broke && !s.handover && <p className="verdict-box info"><Status kind="info">Now save it</Status> <span>Keep the mail server slow and give the waiting to an order book.</span></p>}
      </div>
    </div>
  )
}
