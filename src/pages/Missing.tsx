import { useFrame } from '../app'
import { AREAS, url } from '../site'
export function Missing() {
  const { openSearch } = useFrame()
  return <><header className="page-head"><h1 tabIndex={-1}>There is no page at this address</h1><p className="lede">It may have moved, or the address has a typing error.</p></header>
    <p className="hero-row"><button type="button" className="button primary" onClick={openSearch}>Search</button>{AREAS.map((a) => <a key={a.slug} className="button" href={url(`subjects/${a.slug}`)}>{a.name}</a>)}</p></>
}
