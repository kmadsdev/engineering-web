import { useState, type ReactNode } from 'react'
import { Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { CLIP, FULL, GUESTS, hang, home, longRail, place, SHOWN, walk, without, type Moves, type Rail } from './model'

const say = (number: string) => `${number[0]} ${number.slice(1)}`
const COLOR: Record<string, string> = { Eva: 'var(--charts-palette-categorical-5)', Ben: 'var(--charts-palette-categorical-4)', Ana: 'var(--charts-palette-categorical-1)', Cleo: 'var(--charts-palette-categorical-2)', Dan: 'var(--charts-palette-categorical-3)' }
const nameOf = (number: string) => GUESTS.find((g) => g.number === number)!.name

function Hook({ n, on, here }: { n: number | string; on?: string; here?: boolean }) {
  const name = on && on !== CLIP ? nameOf(on) : null
  return (
    <span className={`hook${here ? ' here' : ''}`}><b>{n}</b>
      <svg viewBox="0 0 48 54" aria-hidden="true"><path className="hook-iron" d="M24 0v7q0 4 4 4t4-4" />{name ? <path style={{ fill: COLOR[name] }} d="M24 12q6 0 14 6l6 16-7 3-3-7v22H14V30l-3 7-7-3 6-16q8-6 14-6z" /> : on === CLIP ? <path className="clip" d="M17 12h14v8h-4v16h-6V20h-4z" /> : null}</svg>
      <span>{name ? <><i>{say(on!)}</i>{name}</> : on === CLIP ? 'was taken' : 'empty'}</span></span>
  )
}
const Rails = ({ rail, here, onHook }: { rail: Rail; here?: number; onHook?(h: number): void }) =>
  <ol className="hooks" aria-label="Hooks 480 to 487 of 1,000">{SHOWN.map((h) => <li key={h}>{onHook ? <button type="button" onClick={() => onHook(h)}><Hook n={h} on={rail[h]} /></button> : <Hook n={h} on={rail[h]} here={h === here} />}</li>)}</ol>

function HangPart({ solved, next }: { solved(): void; next(): void }) {
  const [count, setCount] = useState(0), [says, setSays] = useState<ReactNode>(null), [bad, setBad] = useState(false)
  const rail = GUESTS.slice(0, count).reduce((r, g) => hang(r, g.number), {} as Rail), g = GUESTS[count], first = g && home(g.number, 3)
  const put = (h: number) => {
    if (!g) return
    const right = place(rail, g.number)
    if (h === right) { setBad(false); setCount(count + 1); setSays(h === first ? `Right: ${say(g.number)} ends in ${first}, and the hook was free.` : `Right: ${h} is the next free one behind ${first}.`); if (count + 1 === GUESTS.length) solved(); return }
    setBad(true)
    setSays(rail[h] ? `On hook ${h} hangs ${nameOf(rail[h])}’s coat already. ${h === first ? 'Take the next free one.' : ''}` : right === first ? `Not ${h}: nobody would look for it there. The number ends in ${first}, and that hook is free.` : h < first ? `Not ${h}: whoever looks for this coat starts at ${first} and walks on from there.` : `Not ${h}: ${right} is free too, and it comes first. An empty hook on the way means that nothing is behind it.`)
  }
  return (
    <>
      <div className="counter-talk">{g ? <><b>{g.name}: “My number ends in {say(g.number)}.”</b><span>The last three digits are the hook. If it’s taken, the coat goes on the next free one. Where does it hang?</span></> : <><b>All five coats hang.</b><span>Nobody wrote a list. The numbers alone say where to look.</span></>}</div>
      <Rails rail={rail} onHook={put} />
      <p className={`verdict-box ${g ? (bad ? 'bad' : '') : 'ok'}`} role="status">{g ? (says ?? 'Tap a hook. The lab shows eight of the thousand hooks.') : <><b>Three guests wanted hook 483.</b> Ana’s coat takes one look now, Cleo’s two and Dan’s three. Without a rule it would be 200 looks on average, with 400 coats on the rail.</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setCount(0); setSays(null); setBad(false) }} aria-disabled={!count}>Start again</button>{!g && <button type="button" className="button" onClick={next}>Next: Cleo goes home</button>}</div>
    </>
  )
}

function FindPart({ lost, wasLost, solved, next }: { lost(): void; wasLost: boolean; solved(): void; next(): void }) {
  const [leave, setLeave] = useState<'nothing' | 'clip' | null>(null), [at, setAt] = useState(483), [end, setEnd] = useState<'lost' | 'found' | null>(null), [says, setSays] = useState('')
  const rail = leave ? without(leave === 'clip') : FULL, on = rail[at]
  const reset = (l: typeof leave) => { setLeave(l); setAt(483); setEnd(null); setSays('') }
  const go = (what: 'next' | 'give' | 'no') => {
    if (what === 'next') {
      if (on === '1483') setSays('That’s his number. Give him the coat.')
      else if (!on) setSays('An empty hook ends the walk. If his coat were here, it would hang on this one. Whoever goes on at an empty hook walks along the whole rail for everybody whose coat isn’t here.')
      else { setAt(at + 1); setSays('') }
    } else if (what === 'give') {
      if (on === '1483') { setEnd('found'); solved() } else setSays(on && on !== CLIP ? `The slip says ${say(on)}. That’s ${nameOf(on)}’s coat.` : 'No coat hangs here.')
    } else if (!on) { setEnd('lost'); lost() }
    else setSays(on === CLIP ? 'The clip says: somebody hung here, and there may be more behind it.' : on === '1483' ? 'Read the slip once more.' : 'You can’t know that yet. Only an empty hook says so.')
  }
  const sees = !on ? 'The hook is empty.' : on === CLIP ? 'A red clip: “was taken”.' : `The slip says ${say(on)}.`
  return (
    <>
      <div className="counter-talk">{!leave ? <><b>Cleo goes home early.</b><span>You give her the coat from hook 484. What do you leave on the empty hook?</span></> : <><b>Dan: “My number ends in 1 483.”</b><span>Start at 483 and read. A slip that fits: give him the coat. An empty hook: it isn’t here. Anything else: next hook.</span></>}</div>
      <Rails rail={rail} here={leave && !end ? at : undefined} />
      {!leave ? <div className="hero-row flat"><button type="button" className="button primary" onClick={() => reset('nothing')}>Nothing</button><button type="button" className="button primary" onClick={() => reset('clip')}>A red clip: “was taken”</button></div>
        : !end ? <div className="hero-row flat"><button type="button" className="button primary" onClick={() => go('next')}>Next hook</button><button type="button" className="button primary" onClick={() => go('give')}>Give him this coat</button><button type="button" className="button primary" onClick={() => go('no')}>“It isn’t here”</button></div>
          : <div className="hero-row flat"><button type="button" className="button" onClick={() => reset(null)}>Cleo leaves once more</button>{end === 'found' && <button type="button" className="button" onClick={next}>Next: a longer rail</button>}</div>}
      <p className={`verdict-box ${end === 'lost' ? 'bad' : end ? 'ok' : ''}`} role="status">{!leave ? 'Dan is still in the theatre, and his coat hangs on 485.'
        : end === 'lost' ? <><b>“Sorry, your coat isn’t here.” But it hangs on 485!</b> You did everything by the rule. The empty hook broke the way, because it looks as if nothing had ever hung there. Let Cleo leave once more, and leave something else on her hook.</>
          : end ? <><b>Dan has his coat, after three looks.</b> The clip keeps the way open. It means: go on, there may be more behind it. A new coat may use that hook again.{!wasLost && ' One thing is still open: let Cleo leave once more, leave nothing on her hook, and see what happens to Dan.'}</>
            : <><b>Hook {at}. {sees}</b> {says}</>}</p>
    </>
  )
}

const MOVES: readonly (readonly [Moves, string])[] = [['none', 'None, only new ones go there'], ['shifted', 'Cleo’s and Dan’s'], ['all', 'Every coat']]
function LongPart({ solved }: { solved(): void }) {
  const [moves, setMoves] = useState<Moves | null>(null), rail = longRail(moves ?? 'none')
  const got = GUESTS.map((g) => ({ g, ...walk(rail, g.number, 4) })), found = got.filter((x) => x.found).length
  return (
    <>
      <div className="counter-talk"><b>The next evening. The five coats hang as before, and the theatre buys a longer rail.</b><span>It has 10,000 hooks, 0000 to 9999, and from now on the last <strong>four</strong> digits are the hook. Hook 483 is 0483 now. Which of the coats do you hang up anew?</span></div>
      <div className="hero-row flat">{MOVES.map(([id, name]) => <button key={id} type="button" className="button" aria-pressed={moves === id} onClick={() => { setMoves(id); if (id === 'all') solved() }}>{name}</button>)}</div>
      {moves && <ol className="hooks long" aria-label="Where you look for each guest">{got.map(({ g, seen, found }) => <li key={g.name}><Hook n={String(seen[0]).padStart(4, '0')} on={rail[seen[0]]} here={found} /><small className={found ? 'ok' : 'bad'}>{found ? `${g.name}: first look` : `${g.name}: not found`}</small></li>)}</ol>}
      <p className={`verdict-box ${!moves ? '' : moves === 'all' ? 'ok' : 'bad'}`} role="status">{!moves ? 'After the play all five come back and say their numbers.'
        : moves === 'all' ? <><b>All five at the first look.</b> With one more digit Ana, Cleo and Dan no longer want the same hook. The price is that every coat has to move once. In the theatre that’s a bad quarter of an hour, and then everything is quick again.</>
          : moves === 'none' ? <><b>Nobody gets a coat.</b> You look for Eva’s on hook 5480, and it still hangs on 0480. The rule has changed, so every old place is wrong.</>
            : <><b>Only {found} of 5 get their coat.</b> Eva, Ben and Ana hung on their own hooks, but that was with three digits. With four, their hooks have other numbers too.</>}</p>
    </>
  )
}

export default function WhoseCoatIsIt({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'hang' | 'find' | 'long'>('hang')
  const [done, tick] = useParts(4, () => onSolved('A hash map does exactly this. It calculates the place from the key, takes the next one if that’s used, and leaves a mark where something was deleted. Before it gets too full, it moves everything into a longer table. That one insert is slow, so that all others stay fast.'))
  return (
    <div className="coat" ref={box}>
      <p className="note">You’re the attendant in a theatre with 1,000 hooks and no tickets. Every guest knows their phone number by heart, and that’s enough. You pin a slip with the number to each coat. (The lab shows its last four digits.)</p>
      <Goals parts={[
        [done[0], 'Hang up five coats by the rule.'],
        [done[1], 'Tell Dan that his coat isn’t here, although it hangs there and you follow the rule.'],
        [done[2], `Find out what has to stay on Cleo’s hook, so that Dan gets his coat.`],
        [done[3], 'Move to a longer rail, and give all five their coats.'],
      ]} />
      <Pick label="What you do" value={part} options={[['hang', 'Hang up'], ['find', 'Give back'], ['long', 'A longer rail']]} onChange={setPart} />
      {part === 'hang' ? <HangPart solved={() => tick(0)} next={() => next('find')} /> : part === 'find' ? <FindPart lost={() => tick(1)} wasLost={done[1]} solved={() => tick(2)} next={() => next('long')} /> : <LongPart solved={() => tick(3)} />}
    </div>
  )
}
