import { useState } from 'react'
import { Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { BEGIN, CALLS, hand, HANDS, knows, mustGo, seconds, send, walk, whole, winifred, type Evening, type Hands, type Node } from './model'

const NAME: Record<string, string> = { H: 'Cyprian', T: 'Winifred', 5: 'Balthasar', 7: 'Ignace', 3: 'Delphine', 1: 'Thibault', 8: 'Petronella' }
const HAT: Record<number, string> = { 1: '#d64545', 3: '#f0c419', 5: '#3f9b57', 7: '#3b7dd8', 8: '#8a55c8', 4: '#e88432', 10: '#8b95a1' }
const name = (n: Node) => NAME[n] ?? `Number ${n}`
const RULE = winifred(), BEST = knows()
const min = (s: number) => `${Math.floor(s / 60)} min${s % 60 ? ` ${s % 60} s` : ''}`
const runs = (n: number) => `${n} ${n === 1 ? 'run' : 'runs'} to the garden`
const Hat = ({ n }: { n: number }) => <span className="hat" style={{ '--hat': HAT[n] } as React.CSSProperties}>{n}</span>
const and = (l: readonly number[]) => new Intl.ListFormat('en-US').format(l.map(name))

function CallsPart({ played, beaten, next }: { played(): void; beaten(): void; next(): void }) {
  const [e, setE] = useState<Evening>(BEGIN), [list, setList] = useState(false)
  const over = !mustGo(e), n = e.fetched.length, best = BEST.fetched.length, rule = RULE.fetched.length, came = e.line[0]
  const go = (who: number) => {
    const now = send(e, who)
    setE(now)
    if (mustGo(now)) return
    played()
    if (list && now.fetched.length < rule) beaten()
  }
  const again = (withList: boolean) => { setList(withList); setE(BEGIN) }
  const hits = [...new Set(CALLS.slice((e.fetched.at(-2) ?? -1) + 1, e.fetched.at(-1)))], last = e.sent.at(-1)
  return (
    <>
      <ol className="calls" aria-label="The twelve calls">{CALLS.map((c, i) => {
        const past = i < e.at, run = e.fetched.includes(i)
        return <li key={i} className={past ? (run ? 'run' : 'here') : undefined}><b>{past || list ? c : '?'}</b><small>{past ? (run ? 'garden' : 'line') : ' '}</small></li>
      })}</ol>
      <p className="line-ends"><span>Cyprian, the front</span><span>the end, Winifred</span></p>
      <div className="line-kids" role="group" aria-label="The line, from the front to the end">{e.line.map((k, i) => (
        <button key={k} type="button" onClick={() => go(k)} aria-disabled={over || !i} aria-label={`${name(k)}, number ${k}${!over && i ? ': out into the garden' : ''}`}><Hat n={k} /><span>{NAME[k] ?? 'a guest'}</span><small>{over ? ' ' : i ? 'send out' : 'just came'}</small></button>
      ))}</div>
      <div className={`verdict-box ${over ? (n < rule ? 'ok' : list ? 'bad' : '') : ''}`} role="status">{over
        ? <><b>{runs(n)}, {min(seconds(e))} of waiting.</b> Winifred always sends out the child at the end of the line. That takes {rule} runs and {min(seconds(RULE))}. Somebody who knows all calls beforehand needs {best}. {list
          ? n === best ? 'Fewer isn’t possible: 8, 4 and 10 were in the garden at the start.' : n < rule ? 'That’s better than her rule, and one run less is still possible.' : 'Look at the list: who is called again last, or never? That child can go.'
          : 'Now you know all the calls too. Play them again, with the list.'}</>
        : <>{last !== undefined && <>{name(last)} is in the garden now. </>}{e.sent.length ? hits.length ? `Then Cyprian called ${and(hits)}, and ${hits.length > 2 ? 'all of them were' : hits.length > 1 ? 'both were' : 'that child was'} in the line. ` : '' : 'Cyprian calls 3, and Delphine is in the line: five seconds, and she joins again at the front. '}<b>Now he calls {came}.</b> {name(came)} was in the garden. That took a minute, and now five dance where four have room. Who goes out?</>}</div>
      <div className="hero-row flat">
        <button type="button" className="button" onClick={() => again(list)} aria-disabled={!e.sent.length}>Start again</button>
        {over && !list && <button type="button" className="button primary" onClick={() => again(true)}>Play again with the list</button>}
        {over && list && n < rule && <button type="button" className="button" onClick={next}>Next: six hands</button>}
      </div>
      {over && list && n < rule && <p className="note">Winifred doesn’t know the calls, and nobody does at a real party. She takes the past for a guess: whoever hasn’t been called for the longest time goes. That needs no list and no memory, only the order of the line.</p>}
    </>
  )
}

const LINES: Record<number, string> = {
  1: 'The one in front of Delphine takes the hand of the one behind her', 2: 'The one behind Delphine takes the hand of the one in front of her', 3: 'In front, Delphine takes Cyprian’s hand',
  4: 'Behind, Delphine takes the child whom Cyprian holds', 5: 'The child whom Cyprian holds takes Delphine’s hand', 6: 'Cyprian takes Delphine’s hand',
}
const PEOPLE: Node[] = ['H', 5, 7, 3, 1, 'T']
/** Why this order tore the line. */
function why(done: readonly number[]) {
  const at = (n: number) => done.indexOf(n)
  if (Math.min(at(3), at(4)) < Math.max(at(1), at(2))) return 'Delphine gave a hand away before her old neighbors had found each other. “The one next to her” was already somebody else.'
  return 'Cyprian took Delphine’s hand too early. From then on “the child whom Cyprian holds” is Delphine herself.'
}
function HandsPart({ solved }: { solved(): void }) {
  const [past, setPast] = useState<readonly Hands[]>([HANDS]), h = past.at(-1)!, over = h.done.length === 6, good = over && whole(h)
  const go = (line: number) => { if (h.done.includes(line)) return; const now = hand(h, line); setPast([...past, now]); if (now.done.length === 6 && whole(now)) solved() }
  const route = (side: 'behind' | 'front') => { const w = walk(h, side); return <>{[side === 'behind' ? 'H' : 'T', ...w.met.slice(0, 7), ...(w.arrives ? [side === 'behind' ? 'T' : 'H'] : [])].map((x) => name(x as Node)).join(', ')}{!w.arrives && ', and so on, in a circle'}</> }
  const lost = [5, 7, 3, 1].filter((k) => !walk(h, 'behind').met.includes(k) || !walk(h, 'front').met.includes(k))
  const [side, whose, holds] = h.last ?? []
  return (
    <>
      <ul className="hands" aria-label="Who holds whom">{PEOPLE.map((p) => {
        const cell = (s: 'front' | 'behind') => h[s].has(p) && <span className={whose === p && side === s ? 'new' : undefined}><small>{s === 'front' ? 'in front' : 'behind'}</small>{name(h[s].get(p)!)}</span>
        return <li key={p}><b>{typeof p === 'number' && <Hat n={p} />}{name(p)}</b>{cell('front')}{cell('behind')}</li>
      })}</ul>
      <p className="routes"><b>From hand to hand, front to end:</b> {route('behind')}<br /><b>And back:</b> {route('front')}</p>
      <div className={`verdict-box ${over ? (good ? 'ok' : 'bad') : ''}`} role="status">{over ? good
        ? <><b>Six hands, and nobody is lost.</b> First the gap closes, as long as Delphine still holds her old neighbors. And Cyprian’s hand comes after the two that need the first child. Of the 720 orders, 28 keep the line whole. It would be six hands in a line of a thousand, too.</>
        : <><b>{lost.length ? `The line is torn: ${and(lost)} ${lost.length > 1 ? 'are' : 'is'} missing on the way there or back.` : 'The way there and the way back don’t agree.'}</b> {why(h.done)}</>
        : h.last ? <><b>{whose === holds ? `${name(whose!)} now holds ${whose === 3 || whose === 'T' ? 'herself' : 'himself'}.` : `${name(whose!)} now holds ${name(holds!)} ${side === 'front' ? 'in front' : 'behind'}.`}</b> {6 - h.done.length} {h.done.length === 5 ? 'hand' : 'hands'} to go.</>
          : <><b>Cyprian calls 3, and Delphine moves to the front.</b> Everybody holds one neighbor in front and one behind. Six hands have to change, one after the other. In which order?</>}</div>
      <div className="hand-row" role="group" aria-label="The six hands">{[6, 3, 1, 5, 4, 2].map((l) => <button key={l} type="button" className="button" onClick={() => go(l)} aria-disabled={h.done.includes(l)}>{h.done.includes(l) && <b>{h.done.indexOf(l) + 1}. </b>}{LINES[l]}</button>)}</div>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => setPast(past.slice(0, -1))} aria-disabled={past.length < 2}>One hand back</button><button type="button" className="button" onClick={() => setPast([HANDS])} aria-disabled={past.length < 2}>Start again</button></div>
    </>
  )
}

export default function WhoHasToGo({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'calls' | 'hands'>('calls')
  const [done, tick] = useParts(3, () => onSolved('That’s an LRU cache. The line is a list that remembers who was used last, and the end of it shows who can go. Moving somebody costs six small writes, however long the line is. But they have to come in the right order, and one mistake loses somebody without a sound.'))
  return (
    <div className="dancers" ref={box}>
      <p className="note">At Cyprian’s birthday a line of children dances through the living room. It has room for four. The others wait in the garden. Cyprian calls a number, and that child shows a trick. The first two calls are the page’s. The other ten are made up for this lab.</p>
      <Goals parts={[
        [done[0], 'Play the twelve calls. Each time somebody comes in, choose who goes out.'],
        [done[1], 'Play them again with the list, and run to the garden less often than with Winifred’s rule.'],
        [done[2], 'Move Delphine to the front with six hands, and lose nobody.'],
      ]} />
      <Pick label="What you do" value={part} options={[['calls', 'Choose who goes'], ['hands', 'Six hands']]} onChange={setPart} />
      {part === 'calls' ? <CallsPart played={() => tick(0)} beaten={() => tick(1)} next={() => next('hands')} /> : <HandsPart solved={() => tick(2)} />}
    </div>
  )
}
