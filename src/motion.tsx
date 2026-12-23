import { useCallback, useEffect, useRef, useState } from 'react'
import type { Motion } from './types'
import { Icon } from './ui'

const SPEEDS = [0.5, 1, 2]
const files = new Map<string, Promise<string>>()
const load = (src: string) => { if (!files.has(src)) files.set(src, fetch(src).then((r) => { if (!r.ok) throw new Error(src); return r.text() })); return files.get(src)! }

/** A slow motion of the archive with a player. The drawing moves with its own CSS, and the player sets its clock. */
export function MotionPlayer({ motion }: { motion: Motion }) {
  const stage = useRef<HTMLDivElement>(null)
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
      // The names of the steps repeat in every file, so each drawing lives in its own root
      root.innerHTML = '<style>svg{display:block;width:100%;height:auto}svg>rect:first-of-type{stroke:none;fill:none}</style>' + svg
      anims.current = root.getAnimations ? root.getAnimations() : []
      if (!anims.current.length) anims.current = stage.current!.getAnimations({ subtree: true })
      for (const a of anims.current) a.pause()
      seek(time.current || Math.min(0.9, endOf(0) - 0.1))
      setReady(true)
    }
    void show()
    const watch = new MutationObserver(show)
    watch.observe(document.documentElement, { attributeFilter: ['data-theme'] })
    return () => { alive = false; watch.disconnect() }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [near, motion.src])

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
    <figure className="fig motion">
      <div className="motion-stage" ref={stage} role="img" aria-label={motion.title} style={{ aspectRatio: `${motion.w} / ${motion.h}` }} />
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
