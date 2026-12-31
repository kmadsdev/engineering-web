import { useId, useState } from 'react'
import { Fact, Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { gone, left, look, PICTURES, search, START, time, type Night, type Rule } from './model'

const MOST = 9
type Part = 'look' | 'rule' | 'rose'

/** One picture of the camera. On the first one without a cake stands the person who takes it. */
function Shot({ night, p }: { night: Night; p: number }) {
  const empty = gone(night, p), who = empty && !gone(night, p - 1) ? (night === 2 && p === 230 ? 'quim' : 'driver') : null
  const cake = <g><rect x="-26" y="-22" width="52" height="22" rx="4" fill="#f3d9b4" /><rect x="-26" y="-26" width="52" height="9" rx="4" fill="#fff6e8" /><rect x="-17" y="-42" width="34" height="18" rx="4" fill="#f3d9b4" /><rect x="-17" y="-46" width="34" height="8" rx="4" fill="#fff6e8" />{[-16, 0, 16].map((x) => <circle key={x} cx={x} cy={x ? -27 : -48} r="5" fill="#f2a7b5" />)}</g>
  const says = !empty ? 'The cake stands in the window.' : who === 'quim' ? 'Quim holds the cake in one hand and a bag of cream in the other.' : who ? 'The delivery driver carries the cake out.' : 'The window is empty.'
  return (
    <figure className="shot">
      <svg viewBox="0 0 260 160" role="img" aria-label={`Picture ${p}, ${time(p)}. ${says}`}>
        <rect width="260" height="160" fill="#1c2733" /><rect x="14" y="14" width="232" height="108" rx="3" fill="#2c3e50" stroke="#8b6b4a" strokeWidth="6" /><path d="M130 14v108" stroke="#8b6b4a" strokeWidth="3" /><rect x="8" y="122" width="244" height="12" rx="2" fill="#8b6b4a" />
        <ellipse cx="92" cy="121" rx="38" ry="4" fill="#dfe6ec" />
        {!empty && <g transform="translate(92 119)">{cake}</g>}
        {who && <g><path d="M158 134v-34q0-18 24-18t24 18v34z" fill={who === 'quim' ? '#e9edf0' : '#c0562f'} /><circle cx="182" cy="62" r="17" fill="#d9a77c" />{who === 'quim' ? <path d="M166 54q-4-22 16-22t16 22z" fill="#fff" /> : <path d="M163 57q2-17 19-17t19 17l-46 2z" fill="#7a2f16" />}<path d="M166 100l-26 6" stroke={who === 'quim' ? '#e9edf0' : '#c0562f'} strokeWidth="9" strokeLinecap="round" /><g transform="translate(128 106)">{cake}</g>{who === 'quim' && <path d="M206 96l14 24 10-22z" fill="#fff6e8" />}</g>}
        <text x="10" y="153" fill="#fff" fontSize="14" fontFamily="ui-monospace,Menlo,monospace">{time(p)}</text><text x="250" y="153" textAnchor="end" fill="#fff" fontSize="14" fontFamily="ui-monospace,Menlo,monospace">{p ? `picture ${p}` : 'she locks'}</text>
      </svg>
      <figcaption>{says}</figcaption>
    </figure>
  )
}

/** Chooses one of 480 pictures, also with a finger on a phone, where one picture is less than a pixel wide. */
function Choose({ label, value, onChange, min = 1, onEnter }: { label: string; value: number; onChange(p: number): void; min?: 0 | 1; onEnter?(): void }) {
  const id = useId(), go = (p: number) => onChange(Math.max(min, Math.min(PICTURES, p)))
  return (
    <div className="field"><label htmlFor={id}>{label}</label><output htmlFor={id}>{value ? `${value}, ${time(value)}` : '22:00, she locks'}</output>
      <input id={id} type="range" min={min} max={PICTURES} value={value} aria-valuetext={value ? `Picture ${value}, ${time(value)}` : '22:00, when she locks'} onChange={(e) => go(Number(e.target.value))} onKeyDown={onEnter && ((e) => { if (e.key === 'Enter') onEnter() })} aria-keyshortcuts={onEnter && 'Enter'} style={{ '--at': `${((value - min) / (PICTURES - min)) * 100}%` } as React.CSSProperties} />
      <div className="cake-by">{[-10, -1, 1, 10].map((d) => <button key={d} type="button" className="button small" onClick={() => go(value + d)} aria-label={`${Math.abs(d)} ${d < 0 ? 'back' : 'on'}`}>{d < 0 ? '−' : '+'}{Math.abs(d)}</button>)}</div></div>
  )
}

/** The whole night as a bar. White is what nobody has looked at yet. */
const Strip = ({ there, away, marks = [], at }: { there: [number, number][]; away: [number, number][]; marks?: number[]; at?: number }) => (
  <div className="cake-strip"><svg viewBox={`0 0 ${PICTURES} 40`} preserveAspectRatio="none" aria-hidden="true">
    {there.map(([a, b]) => <rect key={a} className="is-there" x={a} width={b - a} height="40" />)}{away.map(([a, b]) => <rect key={a} className="is-gone" x={a} width={b - a} height="40" />)}
    {marks.map((p, i) => <path key={i} className="seen" d={`M${p} 6V34`} />)}{at !== undefined && <path className="now" d={`M${at} 0V40`} />}
  </svg><p><span>22:01</span><span>2:00</span><span>6:00</span></p></div>
)
const Key = () => <p className="note cake-key"><i className="is-there" /> the cake is there <i className="is-gone" /> the cake is gone</p>

function LookPart({ solved, next }: { solved(): void; next(): void }) {
  const [known, setKnown] = useState(START), [p, setP] = useState(1), [looks, setLooks] = useState<number[]>([]), [shown, setShown] = useState(0), [idle, setIdle] = useState(false)
  const n = looks.length, open = left(known), found = open === 1, last = looks.at(-1), won = known.gone - known.there
  const before = looks.slice(0, -1).reduce(look, START), did = left(before) - won
  const go = () => {
    if (p <= known.there || p >= known.gone) { setIdle(true); return }
    const k = look(known, p)
    setIdle(false); setKnown(k); setLooks([...looks, p]); setShown(left(k) === 1 ? k.gone : p)
    if (left(k) === 1 && n + 1 <= MOST) solved()
  }
  const again = () => { setKnown(START); setLooks([]); setShown(0); setP(1); setIdle(false) }
  const says = found ? <><b>Picture {known.gone}, from {time(known.gone)}: the delivery driver.</b> He carries the cake to a birthday. The right cake, and the wrong day. {n > MOST ? `You needed ${n} looks. Nine are always enough: start again, and take the picture in the middle of what’s left each time.` : n < 8 ? `You needed only ${n} ${n === 1 ? 'look' : 'looks'}, so luck helped. With the middle of what’s left, nine are always enough, also without luck.` : `You needed ${n} looks. Picture after picture it would have been 287.`}</>
    : idle ? (p <= known.there ? <><b>You know this one already.</b> The cake was still there on {known.there ? `picture ${known.there}` : 'her way out'}, and that’s later. This look doesn’t count.</> : <><b>You know this one already.</b> {known.gone === PICTURES ? 'At 6:00 Ludmila stood in front of the empty window herself.' : `The cake was already gone on picture ${known.gone}, and that’s earlier.`} This look doesn’t count.</>)
      : !n ? <><b>On which picture is the cake gone for the first time?</b> There you see who took it. You may start with picture 1, or anywhere else.</>
        : <><b>Picture {last}, {time(last!)}: the cake is {gone(1, last!) ? 'gone' : 'there'}.</b> {gone(1, last!) ? 'So it’s gone on all later ones too.' : last === 1 ? 'It’s the first picture of the night.' : 'So it’s there on all earlier ones too.'} One look, and {did} {did === 1 ? 'picture is' : 'pictures are'} done. {n >= MOST ? 'Nine looks are over. Go on, or start again and look for the picture that does the most work.' : did * 5 < won ? 'Which picture would do more?' : ''}</>
  return (
    <>
      <div className="cake-grid"><Shot night={1} p={shown} />
        <div>
          <Strip there={[[0, known.there]]} away={known.gone < PICTURES ? [[known.gone, PICTURES]] : []} marks={looks} at={found ? undefined : p} /><Key />
          <Choose label="Picture" value={p} onChange={setP} onEnter={go} />
          <div className="hero-row flat"><button type="button" className="button primary" onClick={go} aria-disabled={found}>Look at it</button><button type="button" className="button" onClick={again} aria-disabled={!n}>Start again</button></div>
        </div></div>
      <p className={`verdict-box ${found ? (n <= MOST ? 'ok' : '') : ''}`} role="status">{says}</p>
      <dl className="lab-facts"><Fact name="Your looks" state={n > MOST ? 'bad' : undefined} note="nine are allowed">{n}</Fact><Fact name="Pictures that can still be the first one" note="all of them at the start">{open}</Fact></dl>
      {found && n <= MOST && <p className="hero-row flat"><button type="button" className="button" onClick={next}>Next: Quim tries it</button></p>}
    </>
  )
}

function RulePart({ solved, next }: { solved(): void; next(): void }) {
  const [rule, setRule] = useState<Rule>({ move: 'before', stop: 'same' }), [ran, setRan] = useState(false)
  const set = (r: Partial<Rule>) => { setRule({ ...rule, ...r }); setRan(false) }
  const { looks, left: l, right: r, ends } = search(rule), right = ends && r === 287
  const says = !ran ? <><b>Quim has two fingers on the strip, left and right.</b> He always looks at the picture in the middle between them. If the cake is there, his left finger goes on that picture. The rest you decide for him.</>
    : right ? <><b>Right: picture 287, after nine looks.</b> The fingers keep a promise the whole time. Under the left one the cake is there, under the right one it’s gone. When nothing lies between them, the right finger is on the first picture without the cake.</>
      : !ends ? <><b>This never ends.</b> His fingers are on {l} and {r}. In the middle between them there’s nothing, so he takes {l} again, and again nothing moves. The fingers can’t come closer than side by side.</>
        : <><b>“Here it is!” calls Quim, on picture {r}. But {gone(1, r) ? 'the cake was gone before' : 'there the cake still stands'}.</b> The cake was gone on picture 287, and he moved his finger past it. He had the right picture under his finger and threw it away.</>
  const near = [284, 285, 286, 287, 288, 289]
  return (
    <>
      <div className="cake-rules">
        <Pick label="If the cake is gone, his right finger goes" value={rule.move} options={[['before', 'on the picture before it'], ['on', 'on that picture']]} onChange={(move) => set({ move })} />
        <Pick label="He stops when" value={rule.stop} options={[['same', 'both fingers are on one picture'], ['touch', 'nothing lies between them']]} onChange={(stop) => set({ stop })} />
      </div>
      <div className="hero-row flat"><button type="button" className="button primary" onClick={() => { setRan(true); if (right) solved() }}>Let him search</button></div>
      <ol className="cake-near" aria-label="The end of the search, up close">{near.map((p) => (
        <li key={p} className={gone(1, p) ? 'is-gone' : 'is-there'}><b>{p}</b><span>{gone(1, p) ? 'gone' : 'there'}</span><span className="fingers">{ran && l === p && <i>left</i>}{ran && r === p && <i>right</i>}</span></li>))}</ol>
      {ran && <p className="note">His looks: {looks.map((x) => x.p).join(', ')}{ends ? '.' : `, ${l}, ${l} ...`}</p>}
      <p className={`verdict-box ${ran ? (right ? 'ok' : 'bad') : ''}`} role="status">{says}</p>
      {ran && right && <p className="hero-row flat"><button type="button" className="button" onClick={next}>Next: the second night</button></p>}
    </>
  )
}

function RosePart({ solved }: { solved(): void }) {
  const [from, setFrom] = useState(0), [ran, setRan] = useState<number | null>(null), [seen, setSeen] = useState(false)
  const start = ran ?? from, broken = start > 0 && gone(2, start), run = search({ move: 'on', stop: 'touch' }, 2, start), sure = !broken && run.right === 380 && start >= 250
  const says = ran === null ? (from ? <><b>{seen ? '' : 'A week later another cake is gone. '}Her left finger is on picture {from}, from {time(from)}.</b> Let her search.</> : <><b>A week later another cake is gone.</b> Ludmila puts her left finger on 22:00, when the cake was there, and her right one on 6:00. Let her search.</>)
    : broken ? <><b>On picture {start} the window is empty.</b> The left finger stands for “here the cake is there”. If that’s wrong before the first look, the answer means nothing. Put it on another picture.</>
      : run.right === 230 ? <><b>After {run.looks.length} looks she has picture 230, from 1:50: Quim.</b> “I only repaired a rose! At ten past two it was back in the window.” One look fell into those 20 minutes and said “gone”, so she threw away the night after it. Put her left finger where the cake is back.</>
        : sure ? <><b>Picture 380, from 4:20: the delivery driver.</b> This time it’s a christening. After 2:10 the cake went away only once, so the promise leads to the right picture, after {run.looks.length} looks.</>
          : <><b>Picture 380, from 4:20: the delivery driver. That’s the right picture, but only by luck.</b> The cake was away once before. From 1:50 to 2:10 Quim had it, to repair a rose. No look fell into those 20 minutes. With her left finger on 22:00 the same search ends on picture 230 and shows Quim. Put her left finger where the cake is back for good.</>
  return (
    <>
      <div className="cake-grid"><Shot night={2} p={ran === null || broken ? start : run.right} />
        <div>
          {!seen ? <Strip there={[]} away={[]} at={from} /> : <Strip there={[[0, 230], [250, 380]]} away={[[230, 250], [380, PICTURES]]} marks={ran === null || broken ? [] : run.looks.map((x) => x.p)} at={start} />}<Key />
          <Choose label="Her left finger" min={0} value={from} onChange={(p) => { setFrom(p); setRan(null) }} />
          <div className="hero-row flat"><button type="button" className="button primary" onClick={() => { setRan(from); setSeen(true); if (from >= 250 && !gone(2, from)) solved() }}>Let her search</button><button type="button" className="button" onClick={() => { setFrom(0); setRan(null) }} aria-disabled={!from}>Back to 22:00</button></div>
        </div></div>
      <p className={`verdict-box ${ran === null ? '' : sure ? 'ok' : 'bad'}`} role="status">{says}</p>
      {ran !== null && !broken && <p className="note">Her looks: {run.looks.map((x) => `${x.p} ${x.gone ? 'gone' : 'there'}`).join(', ')}.</p>}
    </>
  )
}

export default function WhoTookTheCake({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<Part>('look')
  const [done, tick] = useParts(3, () => onSolved('Each look throws half of the strip away. With twice as many pictures you’d need one look more. The price is a condition: what’s gone has to stay gone. If it comes back, the search still gives an answer, and nothing on it says that it’s the wrong one.'))
  return (
    <div className="cake" ref={box}>
      <p className="note">At 22:00 Ludmila locks her bakery, and the birthday cake stands in the shop window. At 6:00 it’s gone. A camera took a picture every minute.</p>
      <Goals parts={[
        [done[0], 'Find the first picture without the cake, in at most nine looks.'],
        [done[1], 'Give Quim’s two fingers a rule that ends on the right picture.'],
        [done[2], 'In the second night, find the picture on which the cake leaves for good, without luck.'],
      ]} />
      <Pick label="What you do" value={part} options={[['look', 'You look'], ['rule', 'Quim’s fingers'], ['rose', 'The second night']]} onChange={setPart} />
      {part === 'look' ? <LookPart solved={() => tick(0)} next={() => next('rule')} /> : part === 'rule' ? <RulePart solved={() => tick(1)} next={() => next('rose')} /> : <RosePart solved={() => tick(2)} />}
    </div>
  )
}
