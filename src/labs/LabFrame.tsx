import { createContext, useCallback, useContext, useEffect, useRef, useState, type ComponentType, type ReactNode } from 'react'
import { url } from '../site'
import { finishLab, useSaved } from '../store'
import { Guard, Icon, Status } from '../ui'
import type { Lab, LabProps } from './registry'

/** A heading inside a lab. It looks the same everywhere, and tells a screen reader that it's one level below the lab's title. */
const LabLevel = createContext(3)
export const LabHeading = ({ children }: { children: ReactNode }) => <h4 aria-level={useContext(LabLevel)}>{children}</h4>

/** A lab with its task, its result and the link to its topic. The lab itself loads when it comes near the screen. */
export function LabFrame({ lab, level = 2, here, bare }: { lab: Lab; level?: 1 | 2 | 3 | 4; here?: string; bare?: boolean }) {
  const [Body, setBody] = useState<ComponentType<LabProps> | null>(null)
  const [failed, setFailed] = useState(false)
  const [meaning, setMeaning] = useState('')
  const box = useRef<HTMLDivElement>(null)
  const done = useSaved().labs.includes(lab.id)
  useEffect(() => {
    const el = box.current!
    const seen = new IntersectionObserver((e) => {
      if (!e.some((x) => x.isIntersecting)) return
      seen.disconnect()
      lab.load().then((m) => setBody(() => m.default), () => setFailed(true))
    }, { rootMargin: '600px' })
    seen.observe(el)
    return () => seen.disconnect()
  }, [lab])
  const onSolved = useCallback((text: string) => { finishLab(lab.id); setMeaning(text) }, [lab.id])
  const H = `h${level}` as 'h2'
  const topics = lab.topics.filter((t) => `${t.path}#${t.id}` !== here)
  return (
    <section className="container lab" id={`lab-${lab.id}`} aria-labelledby={`lab-${lab.id}-title`}>
      <header className="container-head">
        <div>
          <H id={`lab-${lab.id}-title`}>{lab.title} <span className="badge">Lab</span></H>
          <p className="task">{lab.task}</p>
          {bare && <p className="note">{lab.about}</p>}
        </div>
        <div className="actions">{done ? <Status kind="ok">Done</Status> : <Status kind="off">Not done yet</Status>}{!bare && <a className="button" href={url(`subjects/${lab.area}/labs/${lab.id}`)}>Open on its own page</a>}</div>
      </header>
      <div className="container-body lab-body" ref={box} style={{ '--lab-wide': `${lab.height[0]}px`, '--lab-phone': `${lab.height[1]}px` } as React.CSSProperties} data-ready={Body ? '' : undefined}>
        {Body ? <Guard part="lab" name="This lab"><LabLevel.Provider value={level + 1}><Body onSolved={onSolved} /></LabLevel.Provider></Guard> : <p className="lab-wait">{failed ? "The lab didn't load. Check your connection and reload the page." : 'The lab is loading.'}<noscript> It needs JavaScript.</noscript></p>}
      </div>
      <div aria-live="polite">{meaning && <div className="lab-result"><Icon name="check" /><div><strong>You did it.</strong> {meaning}</div></div>}</div>
      {topics.length > 0 && <footer className="container-foot">Where this comes from: {topics.map((t, i) => <span key={t.id}>{i > 0 && ', '}<a href={url(`${t.path}#${t.id}`)}>{t.title}</a></span>)}</footer>}
    </section>
  )
}
