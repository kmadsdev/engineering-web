import { useState } from 'react'
import { Status } from '../../ui'
import { fmt, Pick, Range, useSettled } from '../kit'
import { LabHeading } from '../LabFrame'
import type { LabProps } from '../registry'
import { believes, FIRST, hex, toBytes, write, type Change, type Field, type Kind } from './model'

const h = (x: number) => x.toString(16).padStart(2, '0')
/** How a value was made from its bytes, as a sum. */
function sum(f: Field) {
  if (typeof f.value === 'string') return <>{f.length[0]} letters follow: “{f.value}”.</>
  if (f.bytes.length === 1) return <><code>{h(f.bytes[0])}</code> is {f.value}. It’s below 128, so the number ends here.</>
  return <><code>{hex(f.bytes)}</code> is {f.bytes.map((b, i) => `${b % 128}${i ? ` × ${fmt(128 ** i)}` : ''}`).join(' + ')} = {fmt(f.value)}. A byte of 128 or more says that another one follows.</>
}

export default function Telegram({ onSolved }: LabProps) {
  const [v, setV] = useState(FIRST)
  const [change, setChange] = useState<Change>('none')
  const [kind, setKind] = useState<Kind>('number')
  const [at, setAt] = useState(4)
  const [fooled, setFooled] = useState(false)
  const fields = write(v, change, kind), bytes = toBytes(fields), rows = believes(fields)
  const shown = fields.find((f) => f.line === at) ?? fields[3]
  const wrong = rows.find((r) => r.state === 'wrong'), missing = rows.some((r) => r.state === 'missing')
  useSettled(!!wrong, () => setFooled(true), 300)
  useSettled(fooled && change === 'new', () => onSolved('Only the number of the line travels, never its meaning. A line that nobody knows is stepped over and kept, so a new number breaks nothing. An old number with a new meaning looks right to every program, and that’s why it’s never used again.'))
  return (
    <div className="telegram">
      <p className="note">Wilma orders seed. Both sides have a printed card that says what each line means, so only line numbers and values travel. Wilma’s program has the new card. The warehouse still reads with last year’s.</p>
      <div className="tele-grid">
        <section><LabHeading>Wilma writes, with the new card</LabHeading>
          <div className="lab-controls">
            <Range label="Line 1: order" value={v.order} min={1} max={999} show={fmt(v.order)} onChange={(order) => setV({ ...v, order })} />
            <Range label="Line 3: sacks" value={v.sacks} min={1} max={300} show={fmt(v.sacks)} onChange={(sacks) => setV({ ...v, sacks })} />
            <Range label="Line 4: price" value={v.price} min={10} max={20000} step={10} show={fmt(v.price / 100, 2)} onChange={(price) => setV({ ...v, price })} />
            <Pick label="She also wants to order 48 sacks of fertilizer" value={change} options={[['none', 'Not yet'], ['reuse', 'Use line 5 again'], ['new', 'Add line 7']]} onChange={(c: Change) => { setChange(c); setAt(c === 'none' ? 5 : c === 'reuse' ? 5 : 7) }} />
            {change !== 'none' && <Pick label="Written as" value={kind} options={[['number', 'A number'], ['text', 'A text']]} onChange={(k: Kind) => setKind(k)} />}
          </div>
        </section>
        <section><LabHeading>{bytes.length} bytes travel</LabHeading>
          <div className="wire" role="group" aria-label="The message. Press a field to see how it’s read">{fields.map((f) => <button key={f.line} type="button" aria-pressed={f === shown} aria-label={`Line ${f.line}, ${f.name}: ${hex([...f.tag, ...f.length, ...f.bytes])}`} onClick={() => setAt(f.line)}><span className="b-tag">{hex(f.tag)}</span>{f.length.length > 0 && <span className="b-len">{hex(f.length)}</span>}<span className="b-val">{hex(f.bytes)}</span></button>)}</div>
          <p className="legend"><span><i className="b-tag" /> line and kind</span><span><i className="b-len" /> length</span><span><i className="b-val" /> value</span></p>
          <div className="wire-why"><p><code>{hex(shown.tag)}</code> is {shown.tag[0]} = {shown.line} × 8 + {shown.tag[0] % 8}: line {shown.line}, and {shown.tag[0] % 8 ? 'a length comes first' : 'a number follows'}.</p><p>{sum(shown)}</p><p className="note">Wilma means: {shown.name}. The bytes don’t say that.</p></div>
        </section>
        <section className={wrong ? 'bad' : ''}><LabHeading>The warehouse reads, with last year’s card</LabHeading>
          <table className="old-card"><tbody>{rows.map((r) => <tr key={`${r.line}${r.state}`} className={r.state}><th scope="row">{r.line}</th><td>{r.name || 'not on my card'}</td><td>{r.state === 'kept' ? <Status kind="info">steps over {r.skipped} bytes, keeps them</Status> : r.state === 'missing' ? <Status kind="warn">missing</Status> : <b>{fmt(r.value!)}{r.line === 5 && r.value === 48 && ', Millbrook'}{r.line === 2 && ', winter rye'}</b>}</td></tr>)}</tbody></table>
          <p role="status">{wrong ? <><Status kind="bad">A wrong value, and no error</Status> Wilma meant {fmt(v.fertilizer)} sacks of fertilizer. The old card says that line 5 is the station. </> : missing ? <><Status kind="warn">The station is missing</Status> A text has another kind of tag. The old program finds no number in line 5. At least it can notice that. Try the fertilizer as a number.</> : change === 'new' ? <Status kind="ok">Everything it knows is right</Status> : <Status kind="ok">Everything is right</Status>}</p>
          {change !== 'none' && <p className="note">On the new card {change === 'reuse' ? 'line 5 was free, because nobody uses the railway any more.' : 'line 5 stays what it was.'}</p>}
        </section>
      </div>
    </div>
  )
}
