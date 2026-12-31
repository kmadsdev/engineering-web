import { useState } from 'react'
import { Status } from '../../ui'
import { Goals, Pick, Range, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { ANSWERS, arrives, differs, dots, fits, lamps, LETTERS, own, SACK, takes, THEIRS, VISITORS, WALL, WANTED, winner, written, YOURS, type Answer, type Label } from './model'

const list = (x: string[]) => new Intl.ListFormat('en-US').format(x)
/** 32 lamps in four groups. Those behind the end of a label are only dots. */
function Lamps({ n, len = 32, against }: { n: number; len?: number; against?: number }) {
  const other = against === undefined ? undefined : lamps(against)
  return <svg className="lamps" viewBox="0 0 344 12" aria-hidden="true">{lamps(n).map((on, i) => { const x = 6 + i * 10 + Math.floor(i / 8) * 7; return i < len
    ? <circle key={i} cx={x} cy="6" r="4" className={`${on ? 'on' : 'dark'}${other && other[i] !== on ? ' not' : ''}`} /> : <circle key={i} cx={x} cy="6" r="1" className="free" /> })}</svg>
}

export default function WhichLabelWins({ onSolved }: LabProps) {
  const [sorted, setSorted] = useState<Label[]>([])
  const [said, setSaid] = useState<{ a: number; l: Label } | null>(null)
  const [help, setHelp] = useState(false)
  const [len, setLen] = useState(16)
  const [stranger, setStranger] = useState(false)
  const [answer, setAnswer] = useState<Answer>('none')
  const [step, setStep] = useState(0)
  const n = sorted.length, letter = LETTERS[n], took = takes(len), mine = own(len)
  const put = (l: Label) => {
    if (letter === undefined) return
    setSaid({ a: letter, l })
    if (winner(WALL, letter) !== l) return
    setSorted([...sorted, l])
    if (n + 1 === LETTERS.length) setStep(Math.max(step, 1))
  }
  useSettled(step === 1 && took.length === 1 && took[0] === WANTED, () => setStep(2))
  useSettled(step === 2 && stranger && answer === 'two', () => { setStep(3); onSolved('Nobody asks whether a label is right. The longest one that fits wins, on every router. That moves one letter out of a big sack, and it also steals an address if a stranger writes a longer label for it.') })
  const say = () => {
    if (!said) return 'Compare the lamps from the left. A label fits if all of its lamps are the same as those of the letter. Several fit, and the longest one wins.'
    const { a, l } = said, best = winner(WALL, a)!, off = differs(a, l), all = WALL.filter((x) => fits(a, x))
    if (best === l) return <><b>Right: {dots(a)} goes to {l.to}.</b> {all.length === 1 ? 'Only the hole without a label fits. It takes everything that nobody else wants.' : `${all.length === 2 ? 'Two holes fit' : all.length === 3 ? 'Three holes fit' : 'All four holes fit'}, and this one has the longest label.`}{letter === undefined && ' That was the last letter.'}</>
    return off >= 0 ? <><b>{written(l)} doesn’t fit.</b> Lamp {off + 1} is {lamps(l.net)[off] ? 'on in the label and off in the letter' : 'off in the label and on in the letter'}.</> : <><b>{l.len ? `${written(l)} fits, but a longer label fits too.` : 'The hole without a label takes any letter, but a label fits this one.'}</b> The longer a label is, the more exactly somebody has thought about this letter.</>
  }
  const ends = VISITORS.map((a) => arrives(a, stranger, answer)), gone = ends.filter((x) => x !== 'YouTube').length
  return (
    <div className="labels">
      <p className="note">Gunnar sorts letters by the first digits of a code. A router does it with the first lamps of an address: 32 lamps, each one on or off, written as four numbers. The label 10.0.0.0/8 looks only at the first eight.</p>
      <Goals parts={[
        [step > 0, `Sort six letters${n && n < 6 ? ` (${n} done)` : ''}.`],
        [step > 1, 'Write a label that takes a single letter out of the big sack.'],
        [step > 2, 'See how a stranger’s label takes letters away, and get them back.'],
      ]} />
      <div className="letter"><b>{letter === undefined ? 'All six letters are sorted' : <>Letter {n + 1}: <code>{dots(letter)}</code></>}</b>{letter !== undefined && <Lamps n={letter} />}
        <label className="help"><input type="checkbox" checked={help} onChange={(e) => setHelp(e.target.checked)} /> Show me where a label differs</label></div>
      <ul className="holes">{WALL.map((l) => <li key={l.len}><button type="button" aria-disabled={letter === undefined || undefined} onClick={() => put(l)}>
        <span className="hole-name"><code>{written(l)}</code><small>{l.to}</small></span><Lamps n={l.net} len={l.len} against={letter !== undefined && (help || (said?.l === l && said.a === letter)) ? letter : undefined} /><span className="hole-count">{sorted.filter((x) => x === l).length}<span className="vh"> letters</span></span></button></li>)}</ul>
      <p className={`verdict-box ${!said ? 'info' : winner(WALL, said.a) === said.l ? 'ok' : 'bad'}`} role="status">{say()}</p>
      {step > 0 && <section className="labels-part">
        <LabHeading>One letter out of the big sack</LabHeading>
        <p className="note">These six go to 10.0.0.0/8, all other offices. The first one is a doctor who needs the mail an hour earlier. Hang up one more label, and make it take that letter and no other.</p>
        <Range label="Length of your label" value={len} min={0} max={32} show={`/${len}`} onChange={setLen} />
        <div className="letter"><b>Your label: <code>{len ? written(mine) : '0.0.0.0/0'}</code></b><Lamps n={mine.net} len={len} /></div>
        <ul className="sack">{SACK.map((a) => <li key={a}><code>{dots(a)}</code><Lamps n={a} /><Status kind={took.includes(a) ? (a === WANTED ? 'ok' : 'bad') : 'off'}>{took.includes(a) ? 'your bag' : 'big sack'}</Status></li>)}</ul>
        <p className={`verdict-box ${took.length === 1 ? 'ok' : took.length ? 'bad' : 'info'}`} role="status">{took.length === 1 ? <><b>One label, one letter.</b> All 32 lamps count, so no other address fits. The big sack didn’t have to change.</>
          : took.length ? <><b>Your label takes {took.length === 6 ? 'all six' : took.length} letters.</b> {took.length === 2 ? 'The other one is the neighbor. They differ in a single lamp.' : 'A longer label is more exact.'}</>
            : len === 8 ? <><b>That label hangs there already.</b> Only a price could choose between two that are the same.</> : <><b>Your label takes nothing.</b> It fits, but 10.0.0.0/8 is longer.</>}</p>
      </section>}
      {step > 1 && <section className="labels-part">
        <LabHeading>Somebody else’s label</LabHeading>
        <p className="note">February 24, 2008. YouTube has told the whole internet its label {written(YOURS)}. At 18:47 UTC Pakistan Telecom, which has to block YouTube at home, announces a longer one for a part of it: {written(THEIRS)}. The label doesn’t stay in the country. The five visitors are made up.</p>
        <div className="late-set stranger-set"><Pick label="Pakistan Telecom’s label" value={stranger ? 'yes' : 'no'} options={[['no', 'not yet'], ['yes', 'hangs there']]} onChange={(v) => setStranger(v === 'yes')} />
          <Pick label="YouTube adds" value={answer} options={[['none', 'nothing'], ['same', 'the same /24'], ['two', 'two /25']]} onChange={setAnswer} /></div>
        <ul className="sack plain">{VISITORS.map((a, i) => <li key={a}><code>{dots(a)}</code><Status kind={ends[i] === 'YouTube' ? 'ok' : ends[i] === 'both' ? 'warn' : 'bad'}>{ends[i] === 'both' ? 'here or there' : `to ${ends[i]}`}</Status></li>)}</ul>
        <p className={`verdict-box ${!stranger ? 'info' : gone ? 'bad' : 'ok'}`} role="status">{!stranger ? <>Everything for YouTube arrives there. Now let the other label hang.</>
          : answer === 'none' ? <><b>{gone} of 5 go to Pakistan.</b> Routers don’t ask whose address it is. 24 lamps beat 22. What can YouTube add?</>
            : answer === 'same' ? <><b>Now the same label hangs there twice.</b> Each router chooses, for example by the shorter way. That’s what YouTube did at 20:07, and it helped only in part.</>
              : <><b>On this wall everything is back.</b> {list(ANSWERS.two.map(written))} are longer than Pakistan Telecom’s label. YouTube did this at 20:18. It helps only at networks that accept a /25, and most stop at /24. The day ended at 21:01, when Pakistan Telecom’s own provider took the wrong label down.</>}</p>
      </section>}
    </div>
  )
}
