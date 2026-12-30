import { AREAS } from '../areas'
import { DepthHelp } from '../frame'
import type { AboutPage } from '../types'
import { Container } from '../ui'

const AREAS_LIST = new Intl.ListFormat('en-US').format(AREAS.map((a) => a.name))

export const About = ({ page }: { page: AboutPage }) => (
  <>
    <header className="page-head"><h1 tabIndex={-1}>About the archive</h1></header>
    <Container title="What it is"><div className="prose">
      <p>The Engineering Archive is a public study guide. It takes somebody who knows nothing about a subject to what very experienced engineers know. This site shows these areas of it: {AREAS_LIST}.</p>
      <p>A finished page has five parts. The first is a scene from real life, for everybody. The second shows how the thing works. The third goes down to the bytes, with real outages. In the fourth you build a small version yourself. The fifth is there to look things up.</p>
      <p>The numbers on finished pages come from sources that the page names, or from a program that stands next to the page. Mistakes are still possible, so open the source before you rely on a number.</p>
    </div></Container>
    <Container title="What the depths mean"><DepthHelp /></Container>
    <Container title="How the site is built"><div className="prose">
      <p>Every address is a finished HTML file. React takes it over in your browser, so that the labs, the search and the players work. There's no server program and no database.</p>
      <p>What you have read, your labs and your colors are stored in this browser and nowhere else. The site itself has no accounts and sets no cookies. Cloudflare delivers it, and counts visits with a small script of its own.</p>
      <p>The labs are small models. They use the numbers of the page that they belong to, and tests compare the two. A lab shows how something behaves. It doesn't replace a measurement of your own system.</p>
    </div></Container>
    <Container title="Licenses"><div className="prose">
      <p>The texts, the drawings, the programs on the pages and the code of this site are under the <a className="web" href="https://github.com/kmadsdev/engineering-web/blob/main/LICENSE">MIT License</a>. You may use, change and share them, as long as the license text stays with them. This doesn't cover the photos, which keep the licenses in the table below, and what others made:</p>
      <ul>
        <li><strong>Design values.</strong> Colors, sizes and distances come from the design tokens of <a className="web" href="https://cloudscape.design/">Cloudscape</a>, an open-source design system by Amazon Web Services, under the Apache License 2.0. The components are the site's own. This site has nothing to do with Amazon Web Services: they neither made it nor checked it.</li>
        <li><strong>Open Sans</strong>, the font, is under the SIL Open Font License 1.1.</li>
        <li><strong>React</strong> is under the MIT License.</li>
        <li><strong>Diagrams</strong> were drawn with Mermaid, under the MIT License.</li>
      </ul>
    </div></Container>
    <Container title="Photos" count={page.photos.length} note="Each photo also has its credit in the caption." flush><div className="table-frame" role="region" tabIndex={0} aria-label="Photo credits"><table className="grid">
      <thead><tr><th>Photo</th><th>Author</th><th>License</th><th>Page</th><th>Changes</th></tr></thead>
      <tbody>{page.photos.map((p, i) => <tr key={i}><td><a href={p.page} className="web">{p.title}</a></td><td>{p.author}</td><td>{p.licenceUrl ? <a href={p.licenceUrl} className="web">{p.licence}</a> : p.licence}</td><td><a href={p.href}>{p.subject}</a></td><td>{p.changes}</td></tr>)}</tbody>
    </table></div></Container>
  </>
)
