import { useRef, useState } from 'react'
import { Icon, Status } from '../../ui'
import { Pick } from '../kit'
import type { LabProps } from '../registry'
import { missed, nextTen, picture, PICTURES, pin, start, take, twice, type Rule } from './model'

const list = (x: number[]) => new Intl.ListFormat('en-US').format(x.map(String))

export default function Pages({ onSolved }: LabProps) {
  const [w, set] = useState(start('skip'))
  const [found, setFound] = useState({ twice: false, missed: false })
  const change = (n: typeof w) => {
    set(n)
    if (n.rule === 'skip') setFound((f) => ({ twice: f.twice || twice(n).length > 0, missed: f.missed || missed(n).length > 0 }))
    else if (found.twice && found.missed && n.pictures.length === PICTURES && n.pinned.length && n.taken.length) onSolved('“Skip 20” speaks about a place on the wall, and the cards change their places. The note speaks about a card. Whatever happens in front of it, the next picture begins behind it. Lists on the web have the same two rules. They’re called offset and cursor.')
  }
  const wall = useRef<HTMLUListElement>(null)
  /** The card that moves up gets the focus, so that a keyboard can take down the next one. */
  const takeDown = (c: number, at: number) => { change(take(w, c)); requestAnimationFrame(() => wall.current?.querySelectorAll('button')[at]?.focus()) }
  const n = w.pictures.length, over = n === PICTURES
  const next = over ? [] : nextTen(w), seen = w.pictures.flat(), again = twice(w), gone = missed(w)
  const last = w.pictures.at(-1)?.at(-1)
  const read = over ? `${seen.length} cards read, ${new Set(seen).size} different.` : ''
  return (
    <div className="pages-lab">
      <p className="note">Ida copies a notice board. Ten cards fit into a picture. The newest card hangs at the front, at the top left. Between two pictures she drinks a coffee, and then you are Bruno, the caretaker.</p>
      <div className="lab-row"><Pick label="Ida’s rule" value={w.rule} options={[['skip', 'Skip the cards you have'], ['note', 'Go on behind the last card']]} onChange={(r: Rule) => set(start(r))} /></div>
      <div className="lab-row">
        <button type="button" className="button primary" disabled={over} onClick={() => change(picture(w))}>{over ? 'Four pictures taken' : `Take picture ${n + 1}`}</button>
        <button type="button" className="button" disabled={over} onClick={() => change(pin(w))}>Pin a new card to the front</button>
        <button type="button" className="button quiet" disabled={!n && !w.pinned.length && !w.taken.length} onClick={() => set(start(w.rule))}>Start again</button>
      </div>
      <p className="ida" role="status"><b>{over ? 'Ida goes home.' : w.rule === 'skip' ? (n ? `Next: skip ${n * 10}, take the next ten.` : 'Next: take the first ten.') : last ? `Next: ten cards behind number ${last}.` : 'Next: take the first ten.'}</b> {read}</p>
      <ul className="wall" ref={wall} aria-label="The first rows of the wall. Press a card to take it down">{w.wall.slice(0, 50).map((c, at) => {
        const k = gone.includes(c) ? 'slipped' : again.includes(c) ? 'double' : seen.includes(c) ? 'seen' : w.pinned.includes(c) ? 'fresh' : ''
        return <li key={c}><button type="button" className={`card ${k}${next.includes(c) ? ' upnext' : ''}`} disabled={over} aria-label={`Card ${c}${{ slipped: ', in no picture', double: ', in two pictures', seen: ', in a picture', fresh: ', new', '': '' }[k]}. Take it down`} onClick={() => takeDown(c, at)}>{c}</button></li>
      })}</ul>
      <p className="legend"><span><i className="card upnext" /> the next picture</span><span><i className="card seen" /> in a picture</span><span><i className="card double" /> in two pictures</span><span><i className="card slipped" /> in none, and Ida is past it</span><span><i className="card fresh" /> new</span></p>
      <p className="note">Press a card to take it down.{w.rule === 'note' && ' New cards at the front aren’t in Ida’s pictures. She fetches them next week, with a second note.'}</p>
      <ul className="finds">
        <li>{again.length ? <Status kind="bad">Twice: {list(again)}</Status> : <Status kind={found.twice ? 'ok' : 'off'}>{found.twice ? 'You have seen a card twice' : 'No card is twice in the pictures'}</Status>}</li>
        <li>{gone.length ? <Status kind="bad">Missed, although {gone.length > 1 ? 'they' : 'it'} hung there all the time: {list(gone)}</Status> : <Status kind={found.missed ? 'ok' : 'off'}>{found.missed ? 'You have missed a card' : 'No card is missing'}</Status>}</li>
      </ul>
      {found.twice && found.missed && w.rule === 'skip' && <p className="verdict-box info"><Icon name="info" /> Ida counted right each time. Now give her the other rule. Pin a card and take one down again, and see all four pictures through.</p>}
      {over && w.rule === 'note' && !(found.twice && found.missed) && <p className="verdict-box info"><Icon name="info" /> These pictures are right. But you haven’t seen the first rule fail yet. Give Ida her first rule again, and get one card into two pictures and miss another.</p>}
      {over && w.rule === 'note' && found.twice && found.missed && !(w.pinned.length && w.taken.length) && <p className="verdict-box info"><Icon name="info" /> {w.pinned.length || w.taken.length ? 'Only half of it happened.' : 'Nothing moved on the wall, so this shows little.'} Start again, and between the pictures pin a card and take one down.</p>}
    </div>
  )
}
