import { useState, type ReactNode } from 'react'
import { Fact, Goals, Pick, usePart, useParts, useWide } from '../kit'
import type { LabProps } from '../registry'
import { FAMILIES, LISTS, lastNews, longest, rounds, SCHOOL, START, take, total, wayBack, type Town } from './model'

/** Where a family stands: its ring, and its place in the ring (0 to 3). */
const AT: Record<string, [number, number]> = { Adebayo: [0, 1.5], Bela: [1, 0], Cem: [1, 1], Dara: [1, 2], Emil: [1, 3], Fenna: [2, 1], Gitta: [2, 3], Hugo: [3, 1], Sibel: [3, 3], Jurek: [4, 2] }
const LINES = FAMILIES.flatMap((a) => LISTS[a].filter((b) => a < b).map((b) => [a, b] as const))
const and = (names: readonly string[]) => new Intl.ListFormat('en-US').format(names)
const over = (n: number) => `${n} ${n === 1 ? 'call' : 'calls'}`
const BY_RINGS = (() => { let t: Town = START; while (t.pile.length) t = take(t, 'front').town; return t })()

/** The corner of the town. On a phone the rings go down instead of to the right. */
function Corner({ town, note, onPick, picked = [] }: { town: Town; note(f: string): ReactNode; onPick?(f: string): void; picked?: readonly string[] }) {
  const [box, wide] = useWide(560)
  const xy = (f: string) => { const [r, k] = AT[f]; return wide ? [10 + r * 20, 13 + k * 25] : [12.5 + k * 25, 9 + r * 20.5] }
  const told = (a: string, b: string) => town.by[a] === b || town.by[b] === a
  return (
    <div className={`corner${wide ? '' : ' tall'}`} ref={box}>
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{LINES.map(([a, b]) => { const [x1, y1] = xy(a), [x2, y2] = xy(b), step = picked.includes(a) && picked.includes(b) && told(a, b); return <line key={a + b} x1={x1} y1={y1} x2={x2} y2={y2} className={step ? 'way' : told(a, b) ? 'told' : undefined} /> })}</svg>
      {FAMILIES.map((f) => {
        const [x, y] = xy(f), at = { left: `${x}%`, top: `${y}%` }, cls = `family${f in town.calls ? ' knows' : ''}${picked.includes(f) ? ' picked' : ''}`, inside = <><b>{f}</b><small>{note(f)}</small></>
        return onPick ? <button key={f} type="button" className={cls} style={at} onClick={() => onPick(f)}>{inside}</button> : <div key={f} className={cls} style={at}>{inside}</div>
      })}
    </div>
  )
}

function PilePart({ tick, both, next: on }: { tick(i: number): void; both: boolean; next(): void }) {
  const [town, setTown] = useState(START), [says, setSays] = useState<ReactNode>(null), [taken, setTaken] = useState(0)
  const go = (from: 'front' | 'top') => {
    if (!town.pile.length) return
    const { who, heard, town: next } = take(town, from), old = LISTS[who].filter((f) => f in town.calls)
    setTown(next); setTaken(taken + 1)
    setSays(<><b>{who === SCHOOL ? 'Ms. Adebayo calls the four on her list.' : `${who}’s family calls everybody on its list.`}</b> {heard.length ? `${and(heard)} ${heard.length === 1 ? 'hears' : 'hear'} it, ${over(next.calls[heard[0]])} away from the school.` : 'Nobody hears anything new.'}{who !== SCHOOL && old.length > 0 && ` ${and(old)} ${old.length === 1 ? 'knows' : 'know'} it already.`}</>)
    if (!next.pile.length) { if (next.calls[longest(next)] > 4) tick(2); else if (FAMILIES.every((f) => next.calls[f] === BY_RINGS.calls[f])) tick(0) }
  }
  const done = !town.pile.length, end = longest(town), most = town.calls[end], front = town.pile[0], top = town.pile.at(-1)
  // With some mixtures nobody is five calls away, and still somebody hears it later than needed.
  const late = FAMILIES.filter((f) => town.calls[f] > BY_RINGS.calls[f])
  return (
    <>
      <Corner town={town} note={(f) => (f === SCHOOL ? 'the school' : f in town.calls ? over(town.calls[f]) : 'asleep')} />
      <div className="pile-row"><b>The pile</b>{done ? <span className="note">No slip is left.</span> : <ol aria-label="Slips, the oldest first">{town.pile.map((f) => <li key={f}>{f}</li>)}</ol>}</div>
      {!done && <p className="note">Each slip says “call my friends”. The oldest lies in front, the newest on top.</p>}
      <div className="hero-row flat">
        <button type="button" className="button primary" onClick={() => go('front')} aria-disabled={done}>From the front{front && `: ${front}`}</button>
        <button type="button" className="button primary" onClick={() => go('top')} aria-disabled={done}>From the top{top && `: ${top}`}</button>
        <button type="button" className="button" onClick={() => { setTown(START); setSays(null); setTaken(0) }} aria-disabled={!taken}>Start again</button>{done && both && <button type="button" className="button" onClick={on}>Next: who told you?</button>}
      </div>
      <p className={`verdict-box ${done && (most > 4 || !late.length) ? 'ok' : ''}`} role="status">{done
        ? most === 4 ? late.length ? <><b>Everybody knows, but {and(late)} heard it later than {late.length === 1 ? 'needed' : 'they had to'}.</b> {late[0]} is {over(BY_RINGS.calls[late[0]])} from the school by way of {BY_RINGS.by[late[0]]}, and the news took {town.calls[late[0]]}. {BY_RINGS.by[late[0]]}’s slip lay in the pile while a newer one was taken. Start again, and take the oldest slip each time.</>
          : <><b>Everybody knows, and every family over the shortest chain.</b> Jurek is four calls away, and shorter isn’t possible: his friends are Hugo and Sibel, and both are three calls away. The oldest slip first means ring after ring. Now take the newest first, and see how long one chain gets.</>
          : <><b>Everybody knows, but {end} heard it over five calls.</b> {end === 'Hugo' ? 'Three would have been enough, by way of Fenna. Her slip lay in the pile while the news ran ahead through Gitta, Sibel and Jurek.' : 'A shorter way was there, but its slip lay in the pile while the news ran ahead.'} The newest slip first means: deep into the town before the neighbors know. For the shortest chains, take the oldest first.</>
        : says ?? <><b>It’s six in the morning, and there’s no school today.</b> One slip lies on the pile, that of Ms. Adebayo. Take it. Whoever hears the news puts a slip of their own on top.</>}</p>
    </>
  )
}

function BackPart({ tick, next }: { tick(i: number): void; next(): void }) {
  const [way, setWay] = useState(['Jurek']), [wrong, setWrong] = useState('')
  const now = way.at(-1)!, asks = BY_RINGS.by[now], done = now === SCHOOL
  const pick = (f: string) => { if (done || f === now) return; if (f !== asks) { setWrong(f); return } setWrong(''); setWay([...way, f]); if (f === SCHOOL) tick(1) }
  return (
    <>
      <Corner town={BY_RINGS} note={(f) => (f === SCHOOL ? 'the school' : <><span className="told-word">told </span>by {BY_RINGS.by[f]}</>)} onPick={pick} picked={way} />
      <p className={`verdict-box ${done ? 'ok' : wrong ? 'bad' : ''}`} role="status">{done
        ? <><b>{wayBack(BY_RINGS, 'Jurek').reverse().join(', ')}: four calls.</b> Nobody wrote down the whole chain. Each family noted only one name, and the chain comes out backwards. A program that searches a way stores it in the same form: one name for each place.</>
        : wrong ? <><b>Not {wrong === SCHOOL ? 'the school' : wrong}.</b> {LISTS[now].includes(wrong) ? `${wrong} and ${now} have each other’s number, but` : `${wrong} isn’t on ${now}’s list, and`} the note says “told by {asks}”.</>
          : <><b>{way.length === 1 ? 'In the evening Jurek wants to know how the news got to him.' : `${way.join(', ')} ...`}</b> Who told {now}? Tap that family, and go on until you’re back at the school.</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setWay(['Jurek']); setWrong('') }} aria-disabled={way.length === 1}>Start again</button>{done && <button type="button" className="button" onClick={next}>Next: Sibel’s rule</button>}</div>
    </>
  )
}

const TIMES = ['6:00', '6:05', '6:10', '6:15'] as const
const NEVER = 99
function AskPart({ tick }: { tick(i: number): void }) {
  const [when, setWhen] = useState('never'), tell = when === 'never' ? NEVER : TIMES.indexOf(when as '6:00'), list = rounds(tell), sum = total(list), best = total(rounds(1))
  const clock = (i: number) => `6:${String(i * 5).padStart(2, '0')}`
  return (
    <>
      <Pick label="Those who don’t know start to ask at" value={when} options={[...TIMES.map((t) => [t, t] as const), ['never', 'never']]} onChange={(t) => { setWhen(t); if (total(rounds(t === 'never' ? NEVER : TIMES.indexOf(t as '6:00'))) === best) tick(3) }} />
      <ol className="rounds">{list.map((r, i) => <li key={i} className={r.does}><b>{clock(i)}</b><span><i style={{ width: `${(r.calls / 19) * 100}%` }} /><em>{over(r.calls)}</em></span><small>{r.does === 'tell' ? `${and(r.who)} ${r.who.length === 1 ? 'calls' : 'call'} everybody on the list.` : `${and(r.who)} ${r.who.length === 1 ? 'asks' : 'ask'} until one says yes.`} {r.heard.length ? `New: ${and(r.heard)}.` : 'Nobody hears anything new.'}</small></li>)}</ol>
      <p className={`verdict-box ${sum === best ? 'ok' : sum > 30 ? 'bad' : ''}`} role="status">{when === 'never' ? <><b>30 calls for nine families that needed one each.</b> The more people know, the more calls go to somebody who yawns: “I’ve heard.” Sibel has an idea. Everybody sees the snow. Whoever hasn’t heard by a certain time calls their own friends, one after the other, until one of them knows. From then on, those who know don’t call any more.</>
        : when === '6:00' ? <><b>Too early: {sum} calls, more than without the rule.</b> At 6:00 only Ms. Adebayo knows. Nine families phone around, 19 calls for the same four yeses that her own 4 calls bring.</>
          : when === '6:05' ? <><b>The fewest: {sum} calls instead of 30.</b> At 6:05 five of ten families know, and most questions soon meet somebody who does. Sibel’s sheet says 6:10, which takes 20. That’s nearly as good, and she can’t know how many have heard. First those who know tell, and later those who don’t ask.</>
            : when === '6:10' ? <><b>That’s Sibel’s sheet: {sum} calls instead of 30.</b> Those who know would have made nine calls in this round, and those who don’t make four. Can another time save even more?</>
              : <><b>{sum} calls instead of 30.</b> It helps, but most of the needless calls are already over. Try it earlier.</>}</p>
      <dl className="lab-facts"><Fact name="Calls in all" state={sum === best ? 'ok' : sum > 30 ? 'bad' : undefined} note="30 without Sibel’s rule">{sum}</Fact><Fact name="Everybody knows" note={when === 'never' ? 'after four rounds of five minutes' : 'as early as without the rule'}>by {clock(lastNews(list))}</Fact></dl>
    </>
  )
}

export default function SchoolIsClosed({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'pile' | 'back' | 'ask'>('pile')
  const [done, tick] = useParts(4, () => onSolved('One pile and two ways to take from it. The oldest slip first finds the shortest chains, and a map that counts stops works like that. The newest first runs deep, like somebody who explores a cave. Whoever has the shorter list should call: that saves most of the work.'))
  return (
    <div className="school" ref={box}>
      <p className="note">It has snowed all night. The head of the school calls four families, and each family calls everybody on its own list. A line means: these two have each other’s number.</p>
      <Goals parts={[
        [done[0], 'Tell everybody, and let no family hear it over more calls than needed.'],
        [done[2], 'Tell everybody once more, and make one chain five calls long.'],
        [done[1], 'Follow Jurek’s note back to the school.'],
        [done[3], 'Find the time for Sibel’s rule that saves the most calls.'],
      ]} />
      <Pick label="What you do" value={part} options={[['pile', 'Take slips'], ['back', 'Who told you?'], ['ask', 'Sibel’s rule']]} onChange={setPart} />
      {part === 'pile' ? <PilePart tick={tick} both={done[0] && done[2]} next={() => next('back')} /> : part === 'back' ? <BackPart tick={tick} next={() => next('ask')} /> : <AskPart tick={tick} />}
    </div>
  )
}
