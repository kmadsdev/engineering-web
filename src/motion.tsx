import { useCallback, useEffect, useRef, useState } from 'react'
import { SWIPE, type Motion } from './types'
import { Icon } from './ui'

const SPEEDS = [0.5, 1, 2]
const files = new Map<string, Promise<string>>()
const load = (src: string) => { if (!files.has(src)) files.set(src, fetch(src).then((r) => { if (!r.ok) throw new Error(src); return r.text() })); return files.get(src)! }

/** A slow motion of the archive with a player. The drawing moves with its own CSS, and the player sets its clock. */
export function MotionPlayer({ motion }: { motion: Motion }) {
  const stage = useRef<HTMLDivElement>(null)
  const scroller = useRef<HTMLDivElement>(null)
  /** Where in the drawing each step happens, from 0 at the left to 1 at the right. */
  const places = useRef<(number | null)[]>([])
  const anims = useRef<Animation[]>([])
  const time = useRef(0)
  const holdAt = useRef<number | null>(null)
  const [near, setNear] = useState(false)
  const [playing, setPlaying] = useState(false)
  const [speed, setSpeed] = useState(1)
  const [step, setStep] = useState(0)
  const [ready, setReady] = useState(false)
  const { steps, seconds } = motion
  const stepAt = useCallback((t: number) => { let i = 0; while (i + 1 < steps.length && steps[i + 1].at <= t + 0.02) i++; return i }, [steps])
  const endOf = (i: number) => (i + 1 < steps.length ? steps[i + 1].at : seconds)

  const seek = useCallback((t: number) => {
    time.current = t
    for (const a of anims.current) a.currentTime = t * 1000
    // Dots that move with SVG's own animation have a clock of their own
    stage.current?.shadowRoot?.querySelector('svg')?.setCurrentTime(t)
    setStep(stepAt(t))
  }, [stepAt])

  // Load when it comes near, and again in the other colors when the theme changes
  useEffect(() => {
    const seen = new IntersectionObserver((e) => { if (e.some((x) => x.isIntersecting)) { setNear(true); seen.disconnect() } }, { rootMargin: '400px' })
    seen.observe(stage.current!)
    return () => seen.disconnect()
  }, [])
  useEffect(() => {
    if (!near) return
    let alive = true
    const show = async () => {
      const dark = document.documentElement.dataset.theme === 'dark'
      const svg = await load(`${motion.src}${dark ? '.dark' : ''}.svg`).catch(() => '')
      if (!alive || !svg) return
      const root = stage.current!.shadowRoot ?? stage.current!.attachShadow({ mode: 'open' })
      // For readers who want no motion the drawing turns its animations off and shows only its end. The player needs them: it stands still at the end of a step
      const steady = svg.replace(/@media \(prefers-reduced-motion: ?reduce\)\{(?:[^{}]*\{[^}]*\})*\}/, '')
      // The names of the steps repeat in every file, so each drawing lives in its own root
      root.innerHTML = '<style>svg{display:block;width:100%;height:auto}svg>rect:first-of-type{stroke:none;fill:none}</style>' + steady
      anims.current = root.getAnimations ? root.getAnimations() : []
      if (!anims.current.length) anims.current = stage.current!.getAnimations({ subtree: true })
      for (const a of anims.current) a.pause()
      root.querySelector('svg')!.pauseAnimations()
        places.current = wherePerStep(root, steps, (t) => { for (const a of anims.current) a.currentTime = t * 1000; root.querySelector('svg')!.setCurrentTime(t) })
      seek(time.current || Math.min(0.9, endOf(0) - 0.1))
      setReady(true)
    }
    void show()
    const watch = new MutationObserver(show)
    watch.observe(document.documentElement, { attributeFilter: ['data-theme'] })
    return () => { alive = false; watch.disconnect() }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [near, motion.src])

  // On a phone the drawing is wider than its frame. The frame goes to where the step happens.
  useEffect(() => {
    const box = scroller.current!, x = places.current[step]
    if (x == null || box.scrollWidth <= box.clientWidth + 1) return
    box.scrollTo({ left: x * box.scrollWidth - box.clientWidth / 2, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
  }, [step, ready])

  // One clock for all parts of the drawing: it's advanced by hand, so that every part shows the same moment
  useEffect(() => {
    if (!playing) return
    let last = performance.now(), frame = 0
    const tick = (now: number) => {
      const t = time.current + ((now - last) / 1000) * speed
      last = now
      const stop = holdAt.current ?? seconds - 0.05
      if (t >= stop) { seek(stop); holdAt.current = null; setPlaying(false); return }
      seek(t)
      frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(frame)
  }, [playing, speed, seconds, seek])

  const go = (i: number) => {
    const n = Math.max(0, Math.min(steps.length - 1, i))
    // Without motion the end of the step is shown at once. Otherwise the step plays and then waits.
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { setPlaying(false); seek(endOf(n) - 0.8 > steps[n].at ? endOf(n) - 0.8 : steps[n].at + 0.4); return }
    seek(steps[n].at + 0.01)
    holdAt.current = endOf(n) - 0.5
    setPlaying(true)
  }
  const play = () => {
    if (playing) { setPlaying(false); holdAt.current = null; return }
    if (time.current >= seconds - 0.1) seek(0)
    holdAt.current = null
    setPlaying(true)
  }
  const s = steps[step]
  return (
    <figure className="fig motion" style={{ '--need': `${motion.need}px` } as React.CSSProperties}>
      <div className="fig-frame"><div className="fig-scroll" ref={scroller}><div className="motion-stage" ref={stage} role="img" aria-label={motion.title} style={{ aspectRatio: `${motion.w} / ${motion.h}` }} /></div><p className="fig-hint" aria-hidden="true">{SWIPE}</p></div>
      <div className="motion-bar">
        <div className="motion-buttons">
          <button type="button" className="round" aria-label="One step back" onClick={() => go(step - 1)} disabled={!ready || step === 0}><Icon name="prev" /></button>
          <button type="button" className="button primary" onClick={play} disabled={!ready}><Icon name={playing ? 'pause' : 'play'} />{playing ? 'Pause' : 'Play'}</button>
          <button type="button" className="round" aria-label="One step forward" onClick={() => go(step + 1)} disabled={!ready || step === steps.length - 1}><Icon name="next" /></button>
          <button type="button" className="button quiet" onClick={() => setSpeed(SPEEDS[(SPEEDS.indexOf(speed) + 1) % SPEEDS.length])} aria-label={`Speed ${speed}, change it`}>{speed}×</button>
        </div>
        <ol className="motion-steps" aria-label="Steps">
          {steps.map((x, i) => <li key={i} style={{ flexGrow: 1 }}><button type="button" aria-current={i === step ? 'step' : undefined} data-past={i < step ? '' : undefined} onClick={() => go(i)} disabled={!ready} aria-label={`Step ${i + 1}, ${x.time}: ${x.text}`}><span>{i + 1}</span></button></li>)}
        </ol>
      </div>
      <p className="motion-text"><b>{step + 1} of {steps.length}</b> <code>{s?.time}</code> {s?.text}</p>
      {motion.caption && <figcaption dangerouslySetInnerHTML={{ __html: motion.caption }} />}
    </figure>
  )
}

/** For each step the middle of the parts that appear in it. The parts of a drawing are groups that fade in and out. */
function wherePerStep(root: ShadowRoot, steps: Motion['steps'], seek: (t: number) => void): (number | null)[] {
  const all = root.querySelector('svg')!.getBoundingClientRect()
  const parts = [...root.querySelectorAll<SVGGElement>('.an')].filter((g) => !/\d+ \/ \d+/.test(g.textContent!))
  let before = new Set<SVGGElement>()
  return steps.map((s) => {
    seek(s.at + 1)
    // In the second kind of drawing a step is one group, and what moves in it says where it happens
    const now = new Set(!parts.length ? [...root.querySelectorAll<SVGGElement>('.s')].filter((g) => Number(getComputedStyle(g).opacity) > 0.5).flatMap((g) => [...g.querySelectorAll<SVGGElement>('.m')]) : parts.filter((g) => Number(getComputedStyle(g).opacity) > 0.5))
    const fresh = [...now].filter((g) => !before.has(g)).map((g) => g.getBoundingClientRect()).filter((r) => r.width)
    before = now
    if (!fresh.length || !all.width) return null
    return ((Math.min(...fresh.map((r) => r.left)) + Math.max(...fresh.map((r) => r.right))) / 2 - all.left) / all.width
  })
}
