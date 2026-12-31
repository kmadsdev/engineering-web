import { useEffect, useState } from 'react'
import { Fact, fmt, Goals, Pick, Range, useSettled } from '../kit'
import type { LabProps } from '../registry'
import { JOB, ORDER_AT, ORDERS, play, SLEEPS_AT, type Setting } from './model'

const LONGEST = 60
const sec = (x: number) => `${fmt(x, x % 1 ? 1 : 0)} s`

export default function LateWriter({ onSolved }: LabProps) {
  const [x, set] = useState<Setting>({ lock: 10, pause: 3, compares: false })
  const [at, setAt] = useState(0)
  const [mark, setMark] = useState({ lock: 0, pause: 0 })
  const s = play(x), bad = s.file === ORDERS, end = Math.max((s.b + JOB) * 1.18, s.wakes * 1.18, 14)
  // Step 2 counts for any pause that was too long for the lock of step 1. "The same pause" alone has no way out if that pause is longer than the longest lock
  const on = [!x.compares && bad, !x.compares && !s.late && s.wakes > mark.lock, !x.compares && bad && x.lock >= mark.lock, x.compares && s.refused][at]
  const stuck = at !== 1 || !bad || x.compares ? '' : mark.lock >= LONGEST - 1 ? ` No lock here is longer than ${sec(LONGEST)}. Destroy the file once with a shorter lock, then make it longer.` : s.wakes >= LONGEST ? ` No lock here outlasts this pause: the longest one is ${sec(LONGEST)}. Take a pause under ${sec(LONGEST - SLEEPS_AT)}.` : ''
  // In step 2 the shortest lock that failed is the one to beat
  useEffect(() => { if (at === 1 && bad && !x.compares && x.lock < mark.lock) setMark({ ...mark, lock: x.lock }) })
  useSettled(!!on, () => {
    setMark({ lock: x.lock, pause: x.pause })
    setAt(at + 1)
    if (at === 3) onSolved('A longer lock only moves the limit: some day a pause is longer. And if A is really dead, everybody waits until the lock ends. The number works for every pause, because the file’s own store compares it, at the only place where a late write can be stopped.')
  })
  const lane = (from: number, to: number) => ({ left: `${(from / end) * 100}%`, width: `${((Math.min(to, end) - from) / end) * 100}%` })
  const point = (t: number) => ({ left: `${(t / end) * 100}%` })
  const aWrote = !s.refused, bWrites = s.b + JOB
  const file: [number, number, number][] = s.wakes > bWrites && aWrote ? [[0, bWrites, ORDERS], [bWrites, s.wakes, ORDERS + 1], [s.wakes, end, ORDERS]] : [[0, bWrites, ORDERS], [bWrites, end, ORDERS + 1]]
  return (
    <div className="late">
      <p className="note">Two programs, A and B, write the same file: one invoice for each of {ORDERS} orders. A service gives the lock to one of them at a time, and each lock runs out by itself. A gets it first, and stops after {SLEEPS_AT} s without noticing. At {ORDER_AT} s order {ORDERS + 1} comes in, and B wants to write the file with all {ORDERS + 1}.</p>
      <Goals parts={[
        [at > 0, 'Make A sleep so long that the file loses an invoice.'],
        [at > 1, 'Save the file with a longer lock, not with a shorter pause.'],
        [at > 2, 'Keep that lock, and destroy the file again.'],
        [at > 3, 'Let the store compare numbers, and don’t change the rest.'],
      ]} />
      <div className="late-set">
        <Range label="A stands still for" value={x.pause} min={0} max={90} show={sec(x.pause)} onChange={(pause) => set({ ...x, pause })} />
        <Range label="A lock runs out after" value={x.lock} min={5} max={LONGEST} show={sec(x.lock)} onChange={(lock) => set({ ...x, lock })} />
        <Pick label="The store of the file" value={x.compares ? 'yes' : 'no'} options={[['no', 'takes every write'], ['yes', 'compares numbers']]} onChange={(v) => set({ ...x, compares: v === 'yes' })} />
      </div>
      <div className="lanes" role="img" aria-label={`A stands still from ${SLEEPS_AT} to ${s.wakes} s. ${s.late ? `Its lock ends at ${x.lock} s.` : 'It gives the lock back in time.'} B gets the lock at ${s.b} s and writes at ${bWrites} s. ${s.refused ? 'A’s late write is refused.' : ''} In the end the file has ${s.file} invoices.`}>
        <p>The lock</p><div className="lane"><i className="l-a" style={lane(0, Math.min(s.late ? x.lock : s.wakes, end))}>A, 33</i><i className="l-b" style={lane(s.b, end)}>B, 34</i></div>
        <p>Program A</p><div className="lane"><i className="l-a" style={lane(0, SLEEPS_AT)} /><i className="l-sleep" style={lane(SLEEPS_AT, s.wakes)}>{x.pause / end > 0.16 ? 'stands still' : ''}</i><u className={s.refused || (s.late && bad) ? 'bad' : ''} style={point(s.wakes)}><span>{s.refused ? 'refused' : 'writes'}</span></u></div>
        <p>Program B</p><div className="lane"><i className="l-b" style={lane(s.b, bWrites)} /><u style={point(bWrites)}><span>writes</span></u></div>
        <p>File 42</p><div className="lane">{file.map(([a, b, k], i) => <i key={i} className={k > ORDERS ? 'l-good' : i > 1 ? 'l-bad' : 'l-old'} style={lane(a, b)}>{(b - a) / end > 0.07 ? k : ''}</i>)}</div>
        <p /><div className="lane-times">{[[0, '0 s'], ...(s.late && Math.abs(x.lock - s.wakes) / end > 0.12 ? [[x.lock, sec(x.lock)]] : []), [s.wakes, sec(s.wakes)]].map(([t, text]) => <span key={text} style={point(t as number)}>{text}</span>)}</div>
      </div>
      <p className={`verdict-box ${bad ? 'bad' : s.late ? 'info' : 'ok'}`} role="status"><b>{bad ? `Order ${ORDERS + 1} has no invoice, and nobody gets an error.` : `The file is right: ${ORDERS + 1} invoices.`}</b> {
        bad ? `The lock ran out at ${sec(x.lock)}. A woke up at ${sec(s.wakes)}, still believed in it, and wrote its old ${ORDERS} over B’s ${ORDERS + 1}.${stuck}`
          : s.refused ? `A came at ${sec(s.wakes)} with number 33. The store had already seen 34 and refused.`
            : s.lucky ? `But only by luck: A wrote at ${sec(s.wakes)}, ${s.wakes === x.lock ? 'in the moment when its lock ended' : 'after its lock had ended'}, and B happened to write after it.`
              : `A woke up at ${sec(s.wakes)}, before its lock ran out at ${sec(x.lock)}. B waited and wrote after it.`}</p>
      <dl className="lab-facts">
        <Fact name="Inside at the same time" state={s.late ? 'warn' : 'ok'} note={s.late ? 'A sleeps with a lock that belongs to B' : 'A gave the lock back first'}>{s.late ? 'both' : 'never'}</Fact>
        <Fact name="Highest number at the store" note={x.compares ? 'everything below is refused' : 'the store doesn’t look at numbers'}>{x.compares ? 34 : 'none'}</Fact>
        <Fact name="If A were dead" state={x.lock > 30 ? 'warn' : undefined} note="that’s how long nobody could write the file">{sec(x.lock)}</Fact>
      </dl>
      <p className="note after">The pause of up to 90 s is as long as the network fault that the page tells about. The moment when B starts to ask is chosen for this lab.</p>
    </div>
  )
}
