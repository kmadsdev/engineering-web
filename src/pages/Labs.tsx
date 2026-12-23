import { useMemo } from 'react'
import { LabFrame } from '../labs/LabFrame'
import { labById, LABS } from '../labs/registry'
import { area, url } from '../site'
import { LabCards } from './Overview'

export const LabsPageView = ({ area: slug }: { area: string }) => (
  <><header className="page-head"><h1 tabIndex={-1}>{area(slug).name} labs</h1><p className="lede">A lab is a small model of a system. It calculates with the numbers of a page in the archive, always gives the same result, and you can't break anything that matters.</p></header><LabCards slug={slug} /></>
)
export function LabPageView({ id }: { id: string }) {
  const lab = labById(id)!
  const others = useMemo(() => LABS.filter((l) => l.id !== id).sort((a, b) => Number(b.area === lab.area) - Number(a.area === lab.area)), [id, lab.area])
  return (
    <><LabFrame lab={lab} level={1} bare />
      <h2 className="section-title">Other labs</h2>
      <ul className="plain-list">{others.map((l) => <li key={l.id}><a href={url(`subjects/${l.area}/labs/${l.id}`)}>{l.title}</a> <span className="note">{l.task}</span></li>)}</ul></>
  )
}
