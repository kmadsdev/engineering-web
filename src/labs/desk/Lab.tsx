import { useState } from 'react'
import { Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { ALL_PICTURES, allows, BUTTONS, CIRCLES, circleOf, circleShown, LAMPS, PICTURES, press, search, TRAIN, type Ask, type Case, type Circle, type Found } from './model'

const DOING: Record<Circle, string> = { boarding: 'New guests sit down', 'bars locked': 'Ready to go', 'on the track': 'The train moves', back: 'The ride is over', leaving: 'The guests get out' }
const and = (l: readonly string[]) => new Intl.ListFormat('en-US').format(l)
const say = (c: Case) => { const [circle, button] = c.split(': '); return `“${button}” in “${circle}”` }

function CardPart({ harmed, solved, next }: { harmed(): void; solved(): void; next(): void }) {
  const [works, setWorks] = useState<ReadonlySet<Case>>(new Set()), [found, setFound] = useState<Found | null>(null)
  const flip = (c: Case) => { const w = new Set(works); if (!w.delete(c)) w.add(c); setWorks(w); setFound(null) }
  const right = (f: Found) => !f.bad && !f.stuck && !f.noWayOut && !f.idle.length
  const check = () => { const f = search(works); setFound(f); if (f.bad) harmed(); if (right(f)) solved() }
  // The way into trouble, circle by circle
  const steps: Circle[] = ['boarding']
  if (found?.bad) for (const b of found.bad.way.slice(0, -1)) steps.push(circleOf(press(TRAIN[steps.at(-1)!], b))!)
  return (
    <>
      <div className="desk-grid" role="group" aria-label="Which button works in which circle">
        <span aria-hidden="true" />{BUTTONS.map((b) => <b key={b} aria-hidden="true">{b}</b>)}
        {CIRCLES.map((c) => [<p key={c}><b>{c}</b><small>{DOING[c]}</small></p>, ...BUTTONS.map((b) => { const k: Case = `${c}: ${b}`, on = works.has(k); return <button key={k} type="button" aria-pressed={on} onClick={() => flip(k)} aria-label={`${b} in “${c}”`}>{on ? 'works' : 'dead'}</button> })])}
      </div>
      <div className="hero-row flat"><button type="button" className="button primary" onClick={check}>Press everything</button><button type="button" className="button" onClick={() => { setWorks(new Set()); setFound(null) }} aria-disabled={!works.size}>All dead again</button>{found && right(found) && <button type="button" className="button" onClick={next}>Next: four lamps</button>}</div>
      <div className={`verdict-box ${found ? (right(found) ? 'ok' : 'bad') : ''}`} role="status">
        {!found ? <><b>{works.size === 0 ? 'All 25 are dead now.' : works.size === 1 ? 'One of the 25 works.' : `${works.size} of the 25 work.`}</b> Tap a place where a button should work. “Next” lets new guests in. Then the lab presses every button in every circle, as Nilo would.</>
          : found.bad ? <><b>{found.bad.what === 'loose' ? 'The train moves, and the bars are open.' : 'The same guests go round a second time.'}</b> This is the shortest way to it: {found.bad.way.map((b, i) => <span key={i}>{i > 0 && ', then '}<b>{b}</b> in “{steps[i]}”</span>)}. That last one has to be dead.</>
            : found.stuck ? <><b>{found.stuck === 'on the track' ? 'The train leaves, and nothing stops it.' : `Nobody gets hurt, but the train never leaves${found.circles.includes('on the track') ? ' again' : ''}.`}</b> In “{found.stuck}” {(() => { const w = BUTTONS.filter((b) => works.has(`${found.stuck!}: ${b}`)); return w.length ? `${and(w.map((b) => `“${b}”`))} ${w.length > 1 ? 'work' : 'works'}, but ${found.stuck === 'on the track' ? 'the train goes on' : 'no way leads on to a ride'}` : 'every button is dead' })()}. {found.stuck === 'on the track' ? 'Which button ends the ride?' : 'What should happen next there?'}</>
              : found.noWayOut ? <><b>The train runs, and Maelle can’t get out.</b> The bars are locked, the train still stands, and she raises her finger. Which button should help her?</>
                : found.idle.length ? <><b>Safe, but {found.idle.length === 1 ? 'one button works' : `${found.idle.length} buttons work`} for nothing.</b> {and(found.idle.slice(0, 3).map(say))}{found.idle.length > 3 && ' and others'}: {found.idle.length === 1 ? 'it brings' : 'they bring'} nobody closer to a ride. Whoever adds a new button later has to think of {found.idle.length === 1 ? 'it' : 'them'} too. Make {found.idle.length === 1 ? 'it' : 'them'} dead.</>
                  : <><b>That’s Goran’s card: 6 arrows, and 19 dead buttons.</b> “Open” stands on it twice. Before the ride it leads back to “boarding”, and after the ride to “leaving”. Nobody had to think of the 19 one by one: what has no arrow doesn’t happen.</>}
      </div>
    </>
  )
}

const DO: Record<Circle, string> = { boarding: 'The train would leave with open bars.', 'bars locked': '', 'on the track': 'The train is moving already.', back: 'The same guests would go round a second time.', leaving: 'The train would leave while the guests get out.' }
function LampsPart({ solved }: { solved(): void }) {
  const [rule, setRule] = useState<readonly Ask[]>(['on', null, null, null]), [tried, setTried] = useState(false)
  const set = (i: number, a: Ask) => { setRule(rule.map((r, k) => (k === i ? a : r))); setTried(false) }
  const works = ALL_PICTURES.filter((p) => allows(rule, p)), wrong = works.filter((p) => circleShown(p) !== 'bars locked'), starts = allows(rule, PICTURES['bars locked'])
  // A picture that belongs to a circle says more than a senseless one
  const show = !tried ? null : !starts ? PICTURES['bars locked'] : wrong.find((p) => circleShown(p) === 'back') ?? wrong.find((p) => circleShown(p)) ?? wrong[0] ?? PICTURES['bars locked'], shown = show && circleShown(show)
  const asked = rule.filter(Boolean).length, good = tried && starts && !wrong.length
  return (
    <>
      <p className="kids-ask"><b>“Start” works if …</b></p>
      <ul className="lamps-rule">{LAMPS.map((l, i) => <li key={l}><b>{l}</b><div className="segments" role="group" aria-label={l}>{([['on', 'on'], ['off', 'off'], [null, 'not asked']] as const).map(([a, t]) => <button key={t} type="button" aria-pressed={rule[i] === a} onClick={() => set(i, a)}>{t}</button>)}</div>
        <span className={`lamp${show ? (show[i] ? ' on' : '') : ' none'}`}>{show ? (show[i] ? 'on' : 'off') : '?'}</span></li>)}</ul>
      <p className="note">What the gate lamp shows is made up for this lab: the gate to the platform is open only while new guests sit down.</p>
      <div className="hero-row flat"><button type="button" className="button primary" onClick={() => { setTried(true); if (starts && !wrong.length) solved() }}>Try all 16 pictures</button></div>
      <div className={`verdict-box ${tried ? (good ? 'ok' : 'bad') : ''}`} role="status">
        {!tried ? <><b>Nilo has no card. His desk has four lamps, and each is on or off.</b> That makes 16 pictures. “Start” may work in only one of them: the bars are locked, and the train is ready to go. Nilo’s first rule asks one lamp. Which ones does the button have to ask?</>
          : good ? <><b>All four lamps, and only for one button.</b> The other four buttons need such a rule too, and with a fifth lamp all of them have to be read again. Of the 16 pictures, 5 are circles on Goran’s card, and 11 make no sense. A card with one lamp can’t even show those 11. With four lamps a button works in each of them, until somebody thinks of forbidding it.</>
            : !starts ? <><b>Now “start” is dead when the train is ready.</b> The lamps show that moment. Your rule wants another picture.</>
              : <><b>“Start” still works in {wrong.length} {wrong.length === 1 ? 'picture' : 'pictures'} where it shouldn’t.</b> The lamps show one of them{shown ? `: “${shown}”. ${DO[shown]}` : '. On Goran’s card it doesn’t exist: the bars are locked, and the gate is open. Somebody may step onto the platform next to a train that leaves.'} {asked < 4 && 'Which lamp would have told the button?'}</>}
      </div>
    </>
  )
}

export default function ButtonsThatDoNothing({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'card' | 'lamps'>('card')
  const [done, tick] = useParts(3, () => onSolved('That’s a state machine: one lamp, a few circles, and arrows. Only what has an arrow can happen. With separate yes-or-no lamps each button has to rule out all the senseless pictures by itself, and the one that somebody forgets is the accident.'))
  return (
    <div className="goran" ref={box}>
      <p className="note">Goran runs a roller coaster, and Nilo is learning the job. The desk has five buttons, and the train can be in one of five places.</p>
      <Goals parts={[
        [done[0], 'Make a desk on which something bad can happen, and see the way to it.'],
        [done[1], 'Make a desk that’s safe, and on which only the buttons work that have to.'],
        [done[2], 'Without a card: find out which lamps “start” has to ask.'],
      ]} />
      <Pick label="What you do" value={part} options={[['card', 'Goran’s card'], ['lamps', 'Four lamps']]} onChange={setPart} />
      {part === 'card' ? <CardPart harmed={() => tick(0)} solved={() => tick(1)} next={() => next('lamps')} /> : <LampsPart solved={() => tick(2)} />}
    </div>
  )
}
