import { useState } from 'react'
import { getSaved, save, useSaved } from './store'
import type { SubjectPage } from './types'
import { Container, Status } from './ui'

/** Questions made from the page's own table "What People Get Wrong": the wrong answers are the corrections of the other sentences. */
export function options(n: number, i: number): number[] {
  const others = [1, 2, 3].map((k) => (i + k * (1 + (i % 2))) % n).filter((x, k, all) => x !== i && all.indexOf(x) === k)
  for (let k = 0; others.length < Math.min(2, n - 1); k++) if (k !== i && !others.includes(k)) others.push(k)
  const list = others.slice(0, 2)
  list.splice((i * 2 + 1) % 3, 0, i)
  return list
}

export function Quiz({ page }: { page: SubjectPage }) {
  const right = useSaved().quiz[page.path] ?? []
  const [picked, setPicked] = useState<Record<number, number>>({})
  const exercises = page.levels.flatMap((l) => l.sections).filter((s) => /exercise/i.test(s.title))
  const pick = (i: number, o: number) => {
    if (picked[i] === i) return
    setPicked({ ...picked, [i]: o })
    if (o === i && !right.includes(i)) save({ quiz: { ...getSaved().quiz, [page.path]: [...right, i] } })
  }
  return (
    <>
      <div className="level-head"><h2>Check yourself</h2><div className="prose"><p>These sentences sound right, and people say them all the time. Each one is wrong. What is true instead?</p></div></div>
      {page.quiz.map((q, i) => {
        const done = picked[i] === i
        return (
          <Container key={i} level={3} title={<span dangerouslySetInnerHTML={{ __html: q.says }} />} className="question" actions={done ? <Status kind="ok">Right</Status> : picked[i] !== undefined ? <Status kind="bad">Try again</Status> : right.includes(i) ? <Status kind="ok">Solved before</Status> : <span className="note">{i + 1} of {page.quiz.length}</span>}>
            <div className="choices" role="group" aria-label="Answers">
              {options(page.quiz.length, i).map((o) => <button key={o} type="button" className="choice" aria-pressed={picked[i] === o} data-state={picked[i] === o ? (o === i ? 'right' : 'wrong') : undefined} onClick={() => pick(i, o)}><span className="dot" /><span dangerouslySetInnerHTML={{ __html: strip(page.quiz[o].truth) }} /></button>)}
            </div>
            <p className="note" aria-live="polite">{picked[i] === undefined || done ? '' : 'That is true as well, but it corrects another sentence of this page.'}</p>
          </Container>
        )
      })}
      {exercises.length > 0 && <Container level={3} title="Now with your own hands"><p>The page has exercises with complete answers: {exercises.map((s, i) => <span key={s.id}>{i > 0 && ', '}<a href={`#${s.id}`}>{s.title}</a></span>)}.</p></Container>}
    </>
  )
}
const strip = (h: string) => h.replace(/<\/?a\b[^>]*>/g, '').replace(/\[\d+\]/g, '').replace(/^(\s*(?:<[^>]+>)*)([a-z])(?=[a-z' ]*\b)/, (_, tags: string, c: string) => (tags.includes('<code') ? tags + c : tags + c.toUpperCase()))
