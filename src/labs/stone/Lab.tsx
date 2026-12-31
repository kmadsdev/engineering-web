import { useMemo, useState } from 'react'
import { Fact, fmt, Goals, Pick, Range, useSettled } from '../kit'
import type { LabProps } from '../registry'
import { busy, day, LONG, single, type Who } from './model'

const time = (t: number) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`
const secs = (t: number) => (t < 90 ? `${fmt(t)} s` : `${fmt(t / 60, 1)} minutes`)
const ROOMS = { short: 20, long: 200 }

export default function KeepTheStoneBusy({ onSolved }: LabProps) {
  const [who, setWho] = useState<Who>('you')
  const [mine, setMine] = useState(2)
  const [length, setLength] = useState<'short' | 'long'>('short')
  const [t, setT] = useState(600)
  const [step, setStep] = useState(0)
  const room = ROOMS[length], d = useMemo(() => day(who, mine, room), [who, mine, room])
  const s = d.seconds[t], share = busy(d, t), full = share > 0.995, one = single(s), cut = d.cuts.filter((c) => c.t <= t + 0.99).at(-1)
  const on = [who === 'you' && full && s.chute <= 1 && t >= 120, who === 'carmen' && length === 'short' && !!cut, who === 'esteban' && length === 'short' && full && !s.fallen, who === 'carmen' && length === 'long' && one >= 300][step]
  useSettled(!!on, () => {
    setStep(step + 1)
    if (step === 3) onSolved('The stone grinds no more than before. A longer chute only stores more waiting, and everybody behind it has to wait too, also somebody with one small basket. A home line works the same way: one large upload can add most of a second to every click and to every word of a call.')
  })
  const pick = (w: Who) => { setWho(w); setT(w === 'carmen' ? 60 : 600) }
  const top = room * 1.12, x = (v: number) => (v / LONG) * 600, y = (v: number) => 118 - (v / top) * 110
  const course = useMemo(() => 'M' + d.seconds.map((q, i) => `${x(i).toFixed(1)} ${y(q.chute).toFixed(1)}`).join('L'), [d])
  const verdict = !full && t >= 120 ? <><b>The stone stands still {fmt((1 - share) * 100)} % of the time.</b> {who === 'you' ? 'Too few baskets are on the way, and it waits for the next one.' : 'Too few baskets are on the way.'}</>
    : !full ? <><b>The first baskets are on the way.</b> {who === 'carmen' ? 'Carmen tips two new ones for each bell. Move the time forward.' : 'Move the time forward.'}</>
      : who === 'you' ? (s.fallen ? <><b>The stone is always busy, but {s.fallen} baskets lie in the grass.</b> The chute has no room for so many, and nobody tells you.</>
        : s.chute > 1 ? <><b>The stone is always busy, but {s.chute} baskets only wait.</b> They make nothing faster. The bell comes after {fmt(s.bell)} s, and the shortest possible is 10 s.</>
          : s.chute ? <><b>Nearly: the stone is always busy, and one basket waits.</b> With five none would wait: four slide, and one is ground. One basket every two seconds, ten seconds on the way: 10 / 2 = 5. But you could look behind the wall. Carmen and Esteban can’t.</>
            : <><b>That’s the number.</b> Four baskets slide, one is ground, and none waits. One basket every two seconds, ten seconds on the way: 10 / 2 = 5. But you could look behind the wall. Carmen and Esteban can’t.</>)
        : who === 'carmen' ? (cut && t - cut.t < 60 ? <><b>At {time(cut.t)} a number is missing.</b> {cut === d.cuts[0] ? `It fell ${fmt(Math.round(cut.t) - Math.round(d.falls[0]))} s earlier, but the news had to wait in the full chute too. ` : ''}She halves what she has under way, from {fmt(Math.round(cut.from))} to {fmt(Math.round(cut.to))}.</>
          : s.fallen && !cut ? <><b>{s.fallen === 1 ? 'A basket has' : `${s.fallen} baskets have`} fallen, and Carmen doesn’t know it.</b> All bells so far were in order. They only come later and later.</>
            : <><b>{cut ? 'Carmen adds one basket per round, until the next one falls.' : 'Carmen hears nothing bad, so she adds more and more.'}</b> The stone is busy, and {s.chute} baskets wait. The bell comes after {secs(s.bell)}.</>)
          : <><b>Nothing falls, and the stone is always busy.</b> Esteban counts how fast the bells come and how late. He lets about twice as many be under way as the empty chute needs, and never more{length === 'long' ? ', however long the chute is' : ''}.</>
  return (
    <div className="stone-lab">
      <p className="note">You tip baskets of olives through a wall. Behind it they slide down, wait in a chute, and a stone grinds one every two seconds. For each one you hear a bell. If the chute is full, a basket falls into the grass, and nobody says a word.</p>
      <Goals parts={[
        [step > 0, 'By hand: keep the stone always busy, with an almost empty chute.'],
        [step > 1, 'Let Carmen do it, who can’t see the chute. Go to the moment when she hears of the first lost basket.'],
        [step > 2, 'Let Esteban do it at the same chute.'],
        [step > 3, 'Make the chute ten times longer for Carmen, until a single small basket needs more than five minutes.'],
      ]} />
      <div className="late-set">
        <Pick label="Who decides" value={who} options={[['you', 'You'], ['carmen', 'Carmen'], ['esteban', 'Esteban']]} onChange={pick} />
        <Pick label="Room in the chute" value={length} options={[['short', '20 baskets'], ['long', '200 baskets']]} onChange={setLength} />
        {who === 'you' ? <Range label="Baskets on the way" value={mine} min={1} max={40} show={String(mine)} onChange={setMine} hint="For each bell you tip one new basket." />
          : <div className="field"><span className="field-label">{who === 'carmen' ? 'Carmen’s rule' : 'Esteban’s rule'}</span><span className="note">{who === 'carmen' ? 'Two new baskets for each bell. After a missing number: half, and then one more per round.' : 'As fast as the bells come, and at most twice the number that fits without waiting.'}</span></div>}
      </div>
      <div className="mill" role="img" aria-label={`${s.slides} baskets slide, ${s.chute} of ${room} places in the chute are taken, the stone ${s.grinds ? 'grinds' : 'stands still'}, ${s.fallen} baskets lie in the grass.`}>
        <div><b>On the slide</b><span className="slide">{Array.from({ length: Math.min(40, Math.max(0, s.slides)) }, (_, i) => <i key={i} />)}</span><small>{s.slides} {s.slides === 1 ? 'basket' : 'baskets'}</small></div>
        <div className="chute-box"><b>In the chute</b><span className={`chute${length === 'long' ? ' long' : ''}`}>{Array.from({ length: room }, (_, i) => <i key={i} className={i >= room - s.chute ? 'on' : ''} />)}</span><small>{s.chute} of {room} places</small></div>
        <div className={`stone${s.grinds ? '' : ' still'}`}><b>The stone</b><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="16" /><circle cx="20" cy="20" r="3" /><path d="M20 7v7M20 26v7M7 20h7M26 20h7" /></svg><small>{s.grinds ? 'grinds' : 'waits'}</small></div>
        <div className={s.fallen ? 'grass bad' : 'grass'}><b>In the grass</b><strong>{s.fallen}</strong><small>since the start</small></div>
      </div>
      <div className="stone-time">
        <Range label="Time" value={t} min={0} max={LONG} show={`${time(t)} of 30:00`} onChange={setT} />
        <div className="course"><svg viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true"><path className="brim" d={`M0 ${y(room)}H600`} /><path className="course-line" d={course} /><path className="course-now" d={`M${x(t)} 0V120`} /></svg>
          <span className="course-top" style={{ top: `${(y(room) / 120) * 100}%` }}>full: {room}</span></div>
        <p className="note">Baskets in the chute during half an hour.</p>
        {who === 'carmen' && d.falls.length > 0 && <div className="hero-row flat"><button type="button" className="button" onClick={() => setT(Math.ceil(d.falls[0]))}>The first basket falls</button><button type="button" className="button" onClick={() => setT(Math.ceil(d.cuts[0].t))}>She hears of it</button></div>}
      </div>
      <p className={`verdict-box ${!full ? 'info' : s.fallen || s.chute > 8 ? 'bad' : 'ok'}`} role="status">{verdict}{step === 3 && who === 'carmen' && length === 'long' && one < 300 && ' Move the time to where the line is higher. Five minutes are 150 baskets in front of the small one, at two seconds each.'}{step > 0 && step < 4 && who === 'you' && ' Now let somebody else decide.'}</p>
      <dl className="lab-facts">
        <Fact name="The stone is busy" state={full ? 'ok' : 'warn'} note="in the last minute">{fmt(share * 100)} %</Fact>
        <Fact name="The bell comes after" state={s.bell > 30 ? 'warn' : undefined} note="from tipping to ringing">{s.bell ? secs(s.bell) : 'not yet'}</Fact>
        <Fact name="One small basket, tipped now" state={one >= 60 ? 'bad' : one > 30 ? 'warn' : 'ok'} note="it stands behind all the others, like a word of a call behind a film">{secs(one)}</Fact>
      </dl>
      {who === 'esteban' && <p className="note after">About five baskets still wait with Esteban, so his bell comes after about 20 seconds, not 10. He can only count whole baskets, and that’s a coarse measure. A computer’s packets are much smaller. On the home line of the page the same rule gets its answer after 41 ms on average, and the shortest possible time is 40 ms.</p>}
    </div>
  )
}
