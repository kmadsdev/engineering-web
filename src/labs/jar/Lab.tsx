import { useRef, useState } from 'react'
import { Status } from '../../ui'
import { Fact, fmt, Pick, Range } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { ask, full, LID, most, move, nextIn, other, over, rides, wait, waits, type Rules, type Window } from './model'

const min = (m: number) => m * 60
const WORLDS = {
  park: { rules: { size: 6, perToken: min(10) }, start: 14 * 3600, sizes: [1, 12, 1], paces: [min(5), min(10), min(20), min(30)], asks: [1, 6], waits: [min(5), min(10), min(30), min(70)], span: 3600, intro: 'Nell’s jar at the carousel. A ride costs one token. She comes at two o’clock, and her jar is full.' },
  web: { rules: { size: 200, perToken: 0.01 }, start: 0, sizes: [50, 400, 50], paces: [0.02, 0.01, 0.005, 0.0025], asks: [1, 100, 350], waits: [0.01, 0.5, 1, 2], span: 1, intro: 'The jar of a customer’s program at a web shop. A request costs one token. The answer is 200 if it passes, and 429 if the jar is empty.' },
} as const
type World = keyof typeof WORLDS
const clock = (t: number, w: World) => w === 'web' ? `${fmt(t * 1000)} ms` : `${Math.floor(t / 3600 - 1) % 12 + 1}:${String(Math.floor(t / 60) % 60).padStart(2, '0')}`
const span = (s: number) => s >= 60 ? `${s / 60} minutes` : s >= 1 ? `${s} s` : `${fmt(s * 1000)} ms`
const pace = (s: number) => s >= 60 ? `one every ${s / 60} minutes` : `${fmt(1 / s)} a second`

export default function JarLab({ onSolved }: LabProps) {
  const [world, setWorld] = useState<World>('park')
  const w = WORLDS[world]
  const [rules, setRules] = useState<Rules>(w.rules)
  const [jar, setJar] = useState(full(w.rules, w.start))
  const begin = (k: World, r: Rules) => { setWorld(k); setRules(r); setJar(full(r, WORLDS[k].start)) }
  const web = world === 'web', what = web ? 'request' : 'ride', last = jar.log.at(-1), high = (jar.left / rules.size) * 100
  return (
    <div className="jar-lab">
      <div className="lab-row"><Pick label="Whose jar" value={world} options={[['park', 'Nell’s, at the carousel'], ['web', 'A program’s, at a web shop']]} onChange={(k) => begin(k, WORLDS[k].rules)} /></div>
      <p className="note">{w.intro}</p>
      <div className="jar-stage">
        <figure className="jar"><svg viewBox="0 0 150 176" role="img" aria-label={`The jar holds ${fmt(Math.floor(jar.left))} of ${rules.size} tokens`}>
          <clipPath id="jar-in"><path d="M24 26h102v120q0 14-14 14H38q-14 0-14-14z" /></clipPath>
          <g clipPath="url(#jar-in)">{web ? <rect className="jar-fill" x="20" width="110" y={160 - high * 1.3} height={high * 1.3 + 2} />
            : Array.from({ length: rules.size }, (_, i) => <circle key={i} className={`coin${i < Math.floor(jar.left) ? '' : ' gone'}`} cx={42 + (i % 3) * 33} cy={144 - Math.floor(i / 3) * 31} r="13.5" />)}</g>
          <path className="jar-glass" d="M24 26v120q0 14 14 14h74q14 0 14-14V26M17 18h116v8H17z" /></svg>
          <figcaption><b>{fmt(Math.floor(jar.left))}</b> of {rules.size} tokens<br /><span className="note">It’s {clock(jar.t, world)}{web && ' on the clock'}. {jar.left >= rules.size ? 'The jar is full.' : jar.left < 1 ? `Next token in ${span(nextIn(jar, rules))}.` : ''}</span></figcaption></figure>
        <div className="jar-do">
          <div className="field"><span className="field-label">{web ? 'Send requests' : 'Children who want to ride'}</span><div className="hero-row flat">{w.asks.map((n) => <button key={n} type="button" className="button" onClick={() => setJar(ask(jar, rules, n))}>{n === 1 ? `One ${web ? 'request' : 'child'}` : web ? `${n} at once` : 'Six children'}</button>)}</div></div>
          <div className="field"><span className="field-label">Let time pass</span><div className="hero-row flat">{w.waits.map((s) => <button key={s} type="button" className="button" onClick={() => setJar(wait(jar, rules, s))}>{span(s)}</button>)}</div></div>
          <Range label="Size of the jar" value={rules.size} min={w.sizes[0]} max={w.sizes[1]} step={w.sizes[2]} show={`${rules.size} tokens`} onChange={(size) => begin(world, { ...rules, size })} />
          <Range label="New tokens" value={(w.paces as readonly number[]).indexOf(rules.perToken)} min={0} max={3} show={pace(rules.perToken)} onChange={(i) => begin(world, { ...rules, perToken: w.paces[i] })} />
        </div>
      </div>
      <div className="jar-log" role="region" aria-label="What happened" aria-live="polite">{last ? <ol>{jar.log.slice(-4).map((x, i) => <li key={jar.log.length - i}><code>{clock(x.t, world)}</code><span>{web ? `${fmt(x.asked)} ${x.asked === 1 ? 'request' : 'requests'}` : x.asked === 1 ? 'one child' : `${x.asked} children`}</span>
        <span>{x.passed > 0 && <Status kind="ok">{web ? `${fmt(x.passed)} pass: 200` : `${x.passed} ${x.passed === 1 ? 'rides' : 'ride'}`}</Status>} {x.asked > x.passed && <Status kind="bad">{web ? `${fmt(x.asked - x.passed)} refused: 429, Retry-After: ${fmt(x.retry)}` : `${x.asked - x.passed} refused: “the next token comes at ${clock(x.t + x.retry, world)}”`}</Status>}</span></li>)}</ol>
        : <p className="note">Nobody has asked yet. Empty the jar, then let time pass.</p>}</div>
      <dl className="lab-facts">
        <Fact name={`At once`} note="the size of the jar">{rules.size} {what}s</Fact>
        <Fact name={`In any ${web ? 'second' : 'hour'} at most`} note="the size, and what comes in that time">{fmt(most(rules, w.span))} {what}s</Fact>
        <Fact name="In the long run" note="only the new tokens count">{web ? `${fmt(1 / rules.perToken)} a second` : `${fmt(3600 / rules.perToken)} an hour`}</Fact>
      </dl>
      <Windows onSolved={onSolved} />
    </div>
  )
}

function Windows({ onSolved }: LabProps) {
  const [takes, setTakes] = useState(false)
  const [x, set] = useState(LID)
  const [twice, setTwice] = useState(false)
  const box = useRef<HTMLElement>(null)
  const go = (w: Window) => {
    const n = move(x, w, takes)
    set(n)
    // A window that's done has no button any more: the focus goes to the other window, or to “Start again”
    if (n.done[w]) requestAnimationFrame(() => box.current?.querySelector<HTMLButtonElement>(`.desk.${other(w)} button, .race-log button`)?.focus())
    if (!over(n)) return
    if (rides(n) === 2) setTwice(true)
    else if (takes && twice) onSolved('Pia and Oskar both counted right. The number was old when they wrote it. Reading, counting and writing have to be one thing that nobody can step into. Two computers that share a limit need the same rule.')
  }
  const step = (w: Window) => x.done[w] ? null : x.read[w] === null ? 'Read the lid' : x.read[w]! < 1 ? 'Say no' : `Write ${x.read[w]! - 1}, let the friend ride`
  const Desk = ({ w, name }: { w: Window; name: string }) => (
    <div className={`desk ${w}`}><b>{name}’s window</b><span className="note">{x.done[w] === 'ride' ? 'The friend rides.' : x.done[w] === 'no' ? 'The friend goes home.' : waits(x, w, takes) ? 'The lid isn’t on the shelf. Wait.' : x.read[w] !== null ? `Has read: ${x.read[w]} left.` : 'A friend of Nell wants to ride.'}</span>
      {step(w) && <button type="button" className="button" aria-label={`${name}: ${step(w)}`} disabled={waits(x, w, takes)} onClick={() => go(w)}>{step(w)}</button>}</div>
  )
  return (
    <section className="windows" ref={box}>
      <LabHeading>Two windows, one lid</LabHeading>
      <p className="note">The number of tokens stands on the lid of the jar. Now two people work at the booth, and one token is left. You decide who does the next step.</p>
      <div className="lab-row"><Pick label="Rule for the lid" value={takes ? 'take' : 'stay'} options={[['stay', 'It stays on the shelf'], ['take', 'Whoever reads it takes it']]} onChange={(v) => { setTakes(v === 'take'); set(LID) }} /></div>
      <div className="desks">{Desk({ w: 'pia', name: 'Pia' })}<div className={`lid${rides(x) > 1 ? ' bad' : ''}`}><span>On the lid</span><b>{x.lid} left</b></div>{Desk({ w: 'oskar', name: 'Oskar' })}</div>
      <div className="race-log"><ol aria-live="polite">{x.log.map((l, i) => <li key={i}><span className="num">{i + 1}</span>{l}</li>)}{!x.log.length && <li className="note">Your steps appear here.</li>}</ol><div className="actions"><button type="button" className="button small" disabled={!x.log.length} onClick={() => { set(LID); requestAnimationFrame(() => box.current?.querySelector<HTMLButtonElement>('.desk button')?.focus()) }}>Start again</button></div></div>
      {over(x) && <div className={`verdict-box ${rides(x) > 1 ? 'bad' : 'ok'}`} role="status">{rides(x) > 1 ? <><Status kind="bad">Two rides, one token</Status><p>Both read “1 left” before one of them wrote. Now change the rule and try it again.</p></> : <><Status kind="ok">One ride, one token</Status><p>{takes ? 'The second window reads what the first one wrote.' : 'The second window read the lid after the first one wrote. Try another order.'}</p></>}</div>}
    </section>
  )
}
