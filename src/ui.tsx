import { Component, useEffect, useState, type ReactNode } from 'react'
import { DEPTHS } from './site'
import type { Depth } from './types'

const PATHS: Record<string, string> = {
  menu: 'M2 4h12M2 8h12M2 12h12', close: 'm3 3 10 10M13 3 3 13', info: 'M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M8 7v4.5M8 4.5v1',
  search: 'M7 2a5 5 0 1 0 0 10A5 5 0 0 0 7 2m3.7 8.7L14 14', right: 'm6 3 5 5-5 5', left: 'm10 3-5 5 5 5', down: 'm3 6 5 5 5-5',
  check: 'M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M5 8l2.2 2.2L11 6', book: 'M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M5 6h6M5 8h6M5 10h4',
  cross: 'M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M5.7 5.7l4.6 4.6M10.3 5.7l-4.6 4.6', warn: 'M8 2 1.5 14h13zM8 6.5v3.5M8 11.5v1',
  link: 'M6.5 9.5 9.5 6.5M7 4l1.5-1.5a3.2 3.2 0 0 1 5 5L12 9M9 12l-1.5 1.500a3.2 3.2 0 0 1-5-5L4 7',
  moon: 'M13.5 9.500A6 6 0 0 1 6.5 2.500a6 6 0 1 0 7 7', sun: 'M8 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6M8 1v1.500M8 13.500V15M1 8h1.500M13.5 8H15M3 3l1 1M12 12l1 1M13 3l-1 1M4 12l-1 1',
  play: 'M4 2.500v11l9-5.500z', pause: 'M5 3v10M11 3v10', prev: 'M12 3v10L5.5 8zM3.5 3v10', next: 'M4 3v10l6.5-5zM12.5 3v10', again: 'M13 8a5 5 0 1 1-1.5-3.600M13 2v3h-3',
  download: 'M8 2v8M4.5 7 8 10.5 11.5 7M2.5 13.500h11', box: 'M2.5 2.5h11v11h-11z', ticked: 'M2.5 2.5h11v11h-11zM5 8l2.2 2.2L11 6', panel: 'M2 2.500h12v11H2zM2 9.500h12',
}
export function Icon({ name, size = 16 }: { name: string; size?: number }) {
  return name === 'plan'
    ? <svg className="icon" width={size} height={size} viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" strokeDasharray="2.6 2.5" /></svg>
    : <svg className={`icon i-${name}`} width={size} height={size} viewBox="0 0 16 16" aria-hidden="true"><path d={PATHS[name]} /></svg>
}

const DEPTH_ICON: Record<Depth, string> = { deep: 'check', base: 'book', plan: 'plan' }
export const DepthMark = ({ depth, word = true }: { depth: Depth; word?: boolean }) =>
  <span className={`status d-${depth}`}><Icon name={DEPTH_ICON[depth]} />{word ? DEPTHS[depth].word : <span className="vh">{DEPTHS[depth].word}</span>}</span>

export const Status = ({ kind, children }: { kind: 'ok' | 'bad' | 'warn' | 'info' | 'off'; children: ReactNode }) =>
  <span className={`status s-${kind}`}><Icon name={{ ok: 'check', bad: 'cross', warn: 'warn', info: 'info', off: 'plan' }[kind]} />{children}</span>

/** Whether this visitor has solved a lab. A box to tick, because the circles say how far a page is. */
export const Solved = ({ done }: { done: boolean }) =>
  <span className={`status ${done ? 's-ok' : 's-off'}`}><Icon name={done ? 'ticked' : 'box'} />{done ? 'You solved it' : 'You haven’t solved it yet'}</span>

export function Container({ id, title, count, note, actions, children, footer, className = '', level = 2, flush }: {
  id?: string; title: ReactNode; count?: number; note?: ReactNode; actions?: ReactNode; children: ReactNode; footer?: ReactNode; className?: string; level?: 2 | 3; flush?: boolean
}) {
  const H = `h${level}` as 'h2'
  return (
    <section id={id} className={`container ${className}`} aria-labelledby={id ? `${id}-title` : undefined}>
      <header className="container-head">
        <div><H id={id ? `${id}-title` : undefined}>{title}{count !== undefined && <span className="counter"> ({count})</span>}</H>{note && <p className="note">{note}</p>}</div>
        {actions && <div className="actions">{actions}</div>}
      </header>
      <div className={flush ? 'container-body flush' : 'container-body'}>{children}</div>
      {footer && <footer className="container-foot">{footer}</footer>}
    </section>
  )
}

export const Progress = ({ value, max, label }: { value: number; max: number; label: string }) => (
  <div className="progress"><span className="note">{label}</span>
    <div className="progress-row"><progress value={value} max={max || 1} aria-label={label} /><span>{max ? (value > 0 && value / max < 0.005 ? 'under 1' : Math.round((value / max) * 100)) : 0} %</span></div></div>
)
export const Flash = ({ kind, children }: { kind: 'info' | 'ok' | 'warn'; children: ReactNode }) =>
  <div className={`flash f-${kind}`}><Icon name={{ info: 'info', ok: 'check', warn: 'warn' }[kind]} /><div>{children}</div></div>

/** Fails on purpose when the address says `?break=lab` (or player, quiz, search), after the page has been taken over. Only the browser test uses it. */
function Fuse({ part }: { part: string }) {
  const [blown, setBlown] = useState(false)
  useEffect(() => setBlown(new URLSearchParams(location.search).get('break') === part), [part])
  if (blown) throw new Error(`Forced by ?break=${part}`)
  return null
}
/** A part that fails says so in its own place, and the rest of the page goes on. */
export class Guard extends Component<{ part: string; name: string; onClose?: () => void; children: ReactNode }, { failed: boolean }> {
  state = { failed: false }
  static getDerivedStateFromError() { return { failed: true } }
  render() {
    if (!this.state.failed) return <><Fuse part={this.props.part} />{this.props.children}</>
    return <p className={`guard${this.props.onClose ? ' floating' : ''}`} role="alert"><span><strong>{this.props.name} stopped working.</strong> The rest of the page still works. Reload the page to try again.</span>{this.props.onClose && <button type="button" className="button small" onClick={this.props.onClose}>Close</button>}</p>
  }
}
