import { areaText } from '../areas'
import { LABS } from '../labs/registry'
import { AREAS, subjectsOf, url } from '../site'
import { useSaved } from '../store'
import { Container, DepthMark, Icon } from '../ui'

export function Home() {
  const last = useSaved().last, fresh = AREAS.find((a) => areaText(a.slug).fresh)
  return (
    <div className="home">
      <header className="hero"><h1 tabIndex={-1}>Learn how big systems work, from a scene in real life down to the bytes.</h1>
        <p>A public study guide. You need no knowledge to begin. Each finished page starts with people and an everyday problem, shows the same problem in a computer, and ends with a small version that you build yourself.</p>
        {fresh && <p className="hero-new"><span className="badge">New</span> <a href={url(`subjects/${fresh.slug}`)}>{fresh.name}</a></p>}
        {last && <p><a className="button primary" href={url(last.path) + (last.topic ? `#${last.topic}` : '')}>Continue with {last.title} <Icon name="right" /></a></p>}
      </header>
      <div className="cards areas">
        {AREAS.map((a) => {
          const all = subjectsOf(a), ready = all.filter((s) => s.depth === 'deep')
          return (
            <Container key={a.slug} title={<><a href={url(`subjects/${a.slug}`)}>{a.name}</a>{areaText(a.slug).fresh && <> <span className="badge">New</span></>}</>} note={areaText(a.slug).line} footer={<a className="button" href={url(`subjects/${a.slug}`)}>Open {a.name}</a>}>
              <dl className="kv"><div><dt>Learning paths</dt><dd className="big">{ready.length}</dd></div><div><dt>Subjects in all</dt><dd className="big">{all.length}</dd></div><div><dt>Labs</dt><dd className="big">{LABS.filter((l) => l.area === a.slug).length}</dd></div></dl>
              <h3 className="mini">Finished pages</h3>
              <ul className="plain-list">{ready.slice(0, 6).map((s) => <li key={s.path}><a href={url(`subjects/${a.slug}/${s.path}`)}>{s.title}</a> <span className="note">{s.minutes} min</span></li>)}</ul>
            </Container>
          )
        })}
      </div>
      <Container title="How far a page is" note="Most subjects are outlines today. The site says so on each of them.">
        <div className="depth-row">{(['deep', 'base', 'plan'] as const).map((d) => <p key={d}><DepthMark depth={d} /><br />{{ deep: 'Complete, with sources, drawings and a program to build.', base: 'Facts with their sources, without a scene and without an exercise.', plan: 'Only a list of topics. Not checked yet.' }[d]}</p>)}</div>
      </Container>
    </div>
  )
}
