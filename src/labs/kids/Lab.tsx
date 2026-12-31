import { useState, type ReactNode } from 'react'
import { Fact, fmt, Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { average, fewest, FRIDAY, looks, most, NAMES, pick, ROWS, run, start, type Group, type Habit, type RowId } from './model'

const N = FRIDAY.length, HAT = Math.round(average(N)), BEST = fewest(N), WORST = most(N)
const who = (k: number) => (NAMES[k] ? `${NAMES[k]} (${k})` : `the child with ${k}`)
const Who = (k: number) => { const s = who(k); return s[0].toUpperCase() + s.slice(1) }

const Child = ({ k }: { k: number }) => <span className="child"><svg viewBox={`0 0 30 ${50 + (k - 141) * 6}`} aria-hidden="true"><circle cx="15" cy="9" r="8" /><path d={`M4 ${50 + (k - 141) * 6}V29q0-10 11-10t11 10v${21 + (k - 141) * 6}z`} /></svg><b>{k}</b><small>{NAMES[k] ?? ' '}</small></span>
/** The line on the field. Groups that are still open stand in a frame, and each child in them can be the next measure. */
const Line = ({ groups, onPick }: { groups: readonly Group[]; onPick(k: number): void }) => (
  <div className="kids-line">{groups.map((g) => (
    <div key={g.kids.join()} className={`kids-group is-${g.state}`} style={{ flexGrow: g.kids.length }}>{g.kids.map((k) => g.state === 'open' ? <button key={k} type="button" onClick={() => onPick(k)} aria-label={`${NAMES[k] ? `${NAMES[k]}, ` : ''}${k} centimeters`}><Child k={k} /></button> : <Child key={k} k={k} />)}</div>))}</div>
)
const said = (measure: number, shorter: number, taller: number, n: number) => <><b>{Who(measure)} is the measure: {n} {n === 1 ? 'look' : 'looks'}.</b> {shorter && taller ? `${shorter} ${shorter === 1 ? 'goes' : 'go'} left, ${taller} right, and nobody from the left will ever be compared with anybody from the right.` : `${shorter ? 'Nobody is taller' : 'Nobody is shorter'}, so ${shorter ? 'nobody goes right' : 'nobody goes left'}. ${n === 1 ? 'That look' : `${n} looks`}, and only one child has found its place.`}</>

function SortPart({ solved, next }: { solved(): void; next(): void }) {
  const [groups, setGroups] = useState<readonly Group[]>(() => start(FRIDAY)), [sum, setSum] = useState(0), [says, setSays] = useState<ReactNode>(null)
  const done = groups.every((g) => g.state === 'placed'), good = done && sum < HAT
  const go = (k: number) => { const r = pick(groups, k), n = sum + r.looks; setGroups(r.groups); setSum(n); setSays(said(k, r.shorter.length, r.taller.length, r.looks)); if (n < HAT && r.groups.every((g) => g.state === 'placed')) solved() }
  return (
    <>
      <Line groups={groups} onPick={go} />
      <p className={`verdict-box ${done ? (good ? 'ok' : 'bad') : ''}`} role="status">{good ? <><b>In order, with {sum} looks.</b> {sum === BEST ? 'Fewer isn’t possible with this rule. ' : `The best is ${BEST}. `}You could read the heights and take somebody from the middle each time. Mr. Vandermeer can’t: he has no ruler and no list. He has to take a child without knowing, and that’s why the next part matters.</>
        : done ? <><b>In order, but with {sum} looks.</b> That isn’t fewer than the {HAT} of somebody who draws from a hat. Start again, and take a child that leaves about as many on the left as on the right.</>
          : says ?? <><b>Who is the measure?</b> Tap a child. Whoever is shorter goes left, everybody else goes right, and that takes one look for each of them. Then every group goes on by itself.</>}</p>
      <dl className="lab-facts"><Fact name="Looks so far" state={sum >= HAT ? 'bad' : undefined} note={`a hat needs about ${HAT} on average`}>{sum}</Fact><Fact name="Children in their place" note={`of ${N}`}>{groups.reduce((n, g) => n + (g.state === 'placed' ? 1 : 0), 0)}</Fact></dl>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setGroups(start(FRIDAY)); setSum(0); setSays(null) }} aria-disabled={!sum}>Start again</button>{good && <button type="button" className="button" onClick={next}>Next: a habit</button>}</div>
    </>
  )
}

function HabitPart({ worst, hat }: { worst(): void; hat(): void }) {
  const [row, setRow] = useState<RowId>('friday'), [habit, setHabit] = useState<Habit>('first'), [seed, setSeed] = useState(1), [seen, setSeen] = useState(false)
  const steps = run(ROWS[row], habit, seed), sum = looks(steps), bad = sum === WORST && habit !== 'hat'
  const set = (r: RowId, h: Habit, s = seed) => { setRow(r); setHabit(h); setSeed(s); const n = looks(run(ROWS[r], h, s)); if (n === WORST && h !== 'hat') { setSeen(true); worst() } if (h === 'hat' && seen) hat() }
  return (
    <>
      <div className="late-set kids-set">
        <Pick label="The children stand" value={row} options={[['friday', 'mixed, as on Friday'], ['monday', 'in order, as on Monday']]} onChange={(r) => set(r, habit)} />
        <Pick label="In each group the measure is" value={habit} options={[['first', 'the first'], ['middle', 'the middle one'], ['hat', 'drawn from a hat']]} onChange={(h) => set(row, h)} />
      </div>
      <ol className="kids-rounds" aria-label="The rounds">{steps.map((s, i) => <li key={i}><span>{s.kids.map((k) => <i key={k} className={k === s.measure ? 'measure' : k < s.measure ? 'left' : 'right'}>{k}</i>)}</span><b>{s.looks} {s.looks === 1 ? 'look' : 'looks'}</b></li>)}</ol>
      <p className={`verdict-box ${bad ? 'bad' : habit === 'hat' ? 'ok' : ''}`} role="status">{bad ? <><b>{sum} looks: every child against every other one.</b> In each round the measure is the shortest or the tallest of its group, so the round finishes one child and splits nothing. With 400 children that’s {fmt(most(400))} looks. {row === 'friday' ? 'This row looks well mixed, but the middle one is the tallest or the shortest each time. Nobody lined them up for that. It’s the row of the page’s drawing, and one of only 128 among the 40,320 ways in which eight children can stand. With 400, children who know the habit can line up like that.' : 'The line was already right, and that’s the worst that can happen to this habit.'} The other habit does well here, and badly in the other row. So choose the third one.</>
        : habit === 'hat' ? <><b>{sum} looks with this draw.</b> Some draws are poor, some are good, but it no longer matters how the children stand. Nobody can put Pia in the right place before the draw. The average is about {HAT} for eight children, and about 3,700 for 400.{!seen && ' But first find out why he needs it: give one of the other two habits a row that ruins it.'}</>
          : <><b>{sum} looks.</b> {row === 'friday' ? 'That’s the best possible. Milos is about in the middle, and the next ones are lucky choices too.' : 'That’s the best possible. In a line that’s in order, the middle one splits every group in half.'} But can this habit also go wrong? Change the row.</>}</p>
      <dl className="lab-facts"><Fact name="Looks" state={bad ? 'bad' : undefined} note={`from ${BEST} at best to ${WORST} at worst`}>{sum}</Fact><Fact name="Rounds" note="the more of them, the worse the splits">{steps.length}</Fact></dl>
      {habit === 'hat' && <div className="hero-row flat"><button type="button" className="button" onClick={() => set(row, 'hat', seed + 1)}>Draw again</button></div>}
    </>
  )
}

const TALL = [...FRIDAY].sort((a, b) => b - a).slice(0, 3)
function TallPart({ solved }: { solved(): void }) {
  const [groups, setGroups] = useState<readonly Group[]>(() => start(FRIDAY)), [sum, setSum] = useState(0), [says, setSays] = useState<ReactNode>(null), [lost, setLost] = useState<number | null>(null)
  const here = (g: readonly Group[]) => g.filter((x) => x.state !== 'home').flatMap((x) => x.kids), done = lost === null && here(groups).length === 3, good = done && sum < BEST
  const go = (k: number) => { if (lost !== null || done) return; const r = pick(groups, k); setGroups(r.groups); setSum(sum + r.looks); setSays(<>{said(k, r.shorter.length, r.taller.length, r.looks)} Who can go home?</>) }
  const home = (i: number) => {
    const next = groups.map((g, j) => (j === i ? { ...g, state: 'home' as const } : g)), gone = groups[i].kids.find((k) => TALL.includes(k))
    setGroups(next)
    if (gone) setLost(gone)
    else { const left = here(next).length; setSays(<><b>{groups[i].kids.length} {groups[i].kids.length === 1 ? 'child goes' : 'children go'} home, and nobody looks at them again.</b> {left} are left. Ms. Adeyemi wants three.</>); if (left === 3 && sum < BEST) solved() }
  }
  const asks = groups.length > 1 && !done && lost === null
  return (
    <>
      <Line groups={groups} onPick={go} />
      {asks && <div className="hero-row flat kids-home">{groups.map((g, i) => g.state !== 'home' && <button key={g.kids.join()} type="button" className="button small" onClick={() => home(i)}>Send {g.kids.join(', ')} home</button>)}</div>}
      <p className={`verdict-box ${lost !== null ? 'bad' : done ? (good ? 'ok' : 'bad') : ''}`} role="status">{lost !== null ? <><b>Too early: the child with {lost} is one of the three tallest.</b> Only a group with at least three taller children on its right may go home. Start again.</>
        : done ? <><b>These are the three tallest, after {sum} looks.</b> {good ? `Sorting all eight takes ${BEST} at best. They don’t stand in order, and she didn’t ask for that. For the ten tallest of 400 it’s about 860 looks on average instead of 3,700.` : `Sorting all eight can be done with ${BEST}. Start again, and take a measure that sends most of them home at once.`}</>
          : says ?? <><b>Ms. Adeyemi coaches basketball. She wants the three tallest, in any order.</b> Take a measure, and then send home whoever can’t be among them.</>}</p>
      <dl className="lab-facts"><Fact name="Looks so far" state={sum >= BEST ? 'bad' : undefined} note={`sorting everybody takes at least ${BEST}`}>{sum}</Fact><Fact name="Still on the field" note="three are wanted">{here(groups).length}</Fact></dl>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setGroups(start(FRIDAY)); setSum(0); setSays(null); setLost(null) }} aria-disabled={!sum}>Start again</button></div>
    </>
  )
}

export default function PickAChild({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'sort' | 'habit' | 'tall'>('sort')
  const [done, tick] = useParts(4, () => onSolved('The rule is fast if the measure leaves children on both sides. No fixed habit can promise that, because somebody can line up against it. A random draw can’t be planned for. And who needs only the tallest doesn’t have to sort the rest.'))
  return (
    <div className="kids" ref={box}>
      <p className="note">It’s sports day. For the photo the children have to stand in order of height, the shortest on the left. There’s no ruler, only looks from one child to another. On the page there are 400 children. Here are eight of them, with their heights in centimeters.</p>
      <Goals parts={[
        [done[0], `Sort the row with fewer than ${HAT} looks. That’s what a hat needs on average.`],
        [done[1], `Find a row and a habit that need ${WORST} looks, the most possible.`],
        [done[2], 'Then choose the habit that nobody can line up against.'],
        [done[3], `Find the three tallest with fewer than ${BEST} looks.`],
      ]} />
      <Pick label="What you do" value={part} options={[['sort', 'Sort the row'], ['habit', 'Choose a habit'], ['tall', 'The three tallest']]} onChange={setPart} />
      {part === 'sort' ? <SortPart solved={() => tick(0)} next={() => next('habit')} /> : part === 'habit' ? <HabitPart worst={() => tick(1)} hat={() => tick(2)} /> : <TallPart solved={() => tick(3)} />}
    </div>
  )
}
