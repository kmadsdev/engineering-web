import { useCallback, useEffect, useId, useLayoutEffect, useRef, useState, type ReactNode } from 'react'
import { Icon } from '../ui'

export const fmt = (x: number, digits = 0) => x.toLocaleString('en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits })
export const useCalm = () => { const [calm, set] = useState(false); useEffect(() => set(matchMedia('(prefers-reduced-motion: reduce)').matches), []); return calm }

export function Range({ label, value, min, max, step = 1, onChange, show, hint }: { label: string; value: number; min: number; max: number; step?: number; onChange(v: number): void; show: string; hint?: ReactNode }) {
  const id = useId()
  return (
    <div className="field"><label htmlFor={id}>{label}</label><output htmlFor={id}>{show}</output>
      <input id={id} type="range" min={min} max={max} step={step} value={value} aria-valuetext={show} onChange={(e) => onChange(Number(e.target.value))} style={{ '--at': `${((value - min) / (max - min)) * 100}%` } as React.CSSProperties} />
      {hint && <span className="note">{hint}</span>}</div>
  )
}
export function Pick<T extends string>({ label, value, options, onChange }: { label: string; value: T; options: readonly (readonly [NoInfer<T>, string])[]; onChange(v: NoInfer<T>): void }) {
  return <div className="field"><span className="field-label">{label}</span><div className="segments" role="group" aria-label={label}>{options.map(([v, name]) => <button key={v} type="button" aria-pressed={v === value} onClick={() => onChange(v)}>{name}</button>)}</div></div>
}
export function Stepper({ label, value, min, max, onChange, show }: { label: string; value: number; min: number; max: number; onChange(v: number): void; show?: string }) {
  return <div className="stepper" role="group" aria-label={label}><button type="button" onClick={() => onChange(value - 1)} disabled={value <= min} aria-label={`${label}: one less`}>−</button><output>{show ?? value}</output><button type="button" onClick={() => onChange(value + 1)} disabled={value >= max} aria-label={`${label}: one more`}>+</button></div>
}
export const Fact = ({ name, children, state, note }: { name: string; children: ReactNode; state?: 'ok' | 'bad' | 'warn'; note?: ReactNode }) =>
  <div className={`fact${state ? ` is-${state}` : ''}`}><dt>{name}</dt><dd>{children}</dd>{note && <dd className="note">{note}</dd>}</div>

/** True on a wide box. A lab draws itself in another shape on a phone. */
export function useWide(px = 620) {
  const ref = useRef<HTMLDivElement>(null)
  const [is, set] = useState(true)
  useLayoutEffect(() => {
    set(ref.current!.getBoundingClientRect().width >= px)
    const o = new ResizeObserver(([e]) => set(e.contentRect.width >= px))
    o.observe(ref.current!)
    return () => o.disconnect()
  }, [px])
  return [ref, is] as const
}
/** Calls `then` once a state has stood still for a moment, so that dragging past the answer isn't finding it. */
export function useSettled(yes: boolean, then: () => void, ms = 700) {
  const call = useRef(then)
  call.current = then
  useEffect(() => { if (!yes) return; const t = setTimeout(() => call.current(), ms); return () => clearTimeout(t) }, [yes, ms])
}
/** The parts of a task, with a tick at each one that's done. */
export const Goals = ({ parts }: { parts: readonly (readonly [boolean, ReactNode])[] }) =>
  <ol className="goals" aria-label="What to do">{parts.map(([done, text], i) => <li key={i} className={done ? 'done' : undefined}><Icon name={done ? 'ticked' : 'box'} /><span>{text}{done && <span className="vh"> Done.</span>}</span></li>)}</ol>
/** A lab whose parts can be done in any order. `finish` is called once, when the last one is done. */
export function useParts(n: number, finish: () => void) {
  const [done, set] = useState<readonly boolean[]>(() => Array(n).fill(false))
  const call = useRef(finish)
  call.current = finish
  const all = done.every(Boolean)
  useEffect(() => { if (all) call.current() }, [all])
  const tick = useCallback((i: number) => set((d) => (d[i] ? d : d.map((x, k) => x || k === i))), [])
  return [done, tick] as const
}
/** Parts of a lab behind tabs. `next` opens a part from a button at the end of the part before, and takes the keyboard and the screen to its tab.
 *  If a pressed button is gone afterwards, the keyboard's place goes to what comes next, and not to the top of the page. */
export function usePart<T extends string>(first: T) {
  const box = useRef<HTMLDivElement>(null)
  const [part, setPart] = useState<T>(first)
  const next = (p: T) => { setPart(p); requestAnimationFrame(() => box.current?.querySelector<HTMLElement>('.segments [aria-pressed=true]')?.focus()) }
  useEffect(() => {
    const el = box.current!
    let inside = false
    const came = () => { inside = true }
    const left = (e: FocusEvent) => { const from = e.target as Node, to = e.relatedTarget; setTimeout(() => { if (!to && from.isConnected) inside = false }) }
    const seen = new MutationObserver(() => {
      if (!inside || document.activeElement !== document.body) return
      const to = el.querySelector<HTMLElement>('.kids-line button, .coin-row button, .line-kids button:not([aria-disabled=true])') ?? [...el.querySelectorAll<HTMLElement>('.hero-row button:not([aria-disabled=true])')].at(-1)
      to?.focus({ preventScroll: true })
    })
    seen.observe(el, { childList: true, subtree: true })
    el.addEventListener('focusin', came); el.addEventListener('focusout', left)
    return () => { seen.disconnect(); el.removeEventListener('focusin', came); el.removeEventListener('focusout', left) }
  }, [])
  return { box, part, setPart, next }
}
