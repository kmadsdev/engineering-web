// "Field Numbers & the Wire Format": Wilma's telegram of BD-14 with its bytes, read with last year's card (EV-10, EV-11).
export interface Values { order: number; sacks: number; price: number; fertilizer: number }
export const FIRST: Values = { order: 817, sacks: 20, price: 12990, fertilizer: 48 }
const SEED = 12, MILLBROOK = 48
/** What the new card does with the fertilizer: nothing, line 5 again, or a line of its own. */
export type Change = 'none' | 'reuse' | 'new'
export type Kind = 'number' | 'text'
export interface Field { line: number; name: string; value: number | string; tag: number[]; length: number[]; bytes: number[] }

export function varint(x: number): number[] {
  const out: number[] = []
  while (x > 127) { out.push((x % 128) + 128); x = Math.floor(x / 128) }
  return [...out, x]
}
export const hex = (b: number[]) => b.map((x) => x.toString(16).padStart(2, '0')).join(' ')
function field(line: number, name: string, value: number | string): Field {
  if (typeof value === 'number') return { line, name, value, tag: varint(line * 8), length: [], bytes: varint(value) }
  const bytes = [...new TextEncoder().encode(value)]
  return { line, name, value, tag: varint(line * 8 + 2), length: varint(bytes.length), bytes }
}
/** The message that a program with the new card writes. */
export function write(v: Values, change: Change, kind: Kind): Field[] {
  const f = kind === 'number' ? v.fertilizer : `${v.fertilizer} sacks`
  return [field(1, 'order', v.order), field(2, 'kind of seed', SEED), field(3, 'sacks', v.sacks), field(4, 'price in cents', v.price),
    ...(change === 'reuse' ? [] : [field(5, 'station', MILLBROOK)]),
    ...(change === 'none' ? [] : [field(change === 'reuse' ? 5 : 7, 'sacks of fertilizer', f)])]
}
export const toBytes = (fields: Field[]) => fields.flatMap((f) => [...f.tag, ...f.length, ...f.bytes])

export interface Read { line: number; name: string; value: number | null; skipped: number; state: 'right' | 'wrong' | 'missing' | 'kept' }
const OLD_CARD = ['order', 'kind of seed', 'sacks', 'price in cents', 'station']
/** Reads bytes and nothing else, with last year's card. It knows five lines, and all of them are numbers. */
export function readOld(bytes: number[]): { line: number; type: number; value: number | null; size: number }[] {
  const out: { line: number; type: number; value: number | null; size: number }[] = []
  let i = 0
  const next = () => { let x = 0, k = 1; for (;;) { const b = bytes[i++]; x += (b % 128) * k; k *= 128; if (b < 128) return x } }
  while (i < bytes.length) {
    const from = i, tag = next(), type = tag % 8, n = next()
    if (type === 2) i += n
    out.push({ line: Math.floor(tag / 8), type, value: type === 0 ? n : null, size: i - from })
  }
  return out
}
/** What the old program believes, next to what was meant. */
export function believes(fields: Field[]): Read[] {
  const seen = readOld(toBytes(fields))
  const rows = OLD_CARD.map((name, k): Read => {
    const hit = seen.find((s) => s.line === k + 1 && s.type === 0)
    if (!hit) return { line: k + 1, name, value: null, skipped: 0, state: 'missing' }
    return { line: k + 1, name, value: hit.value, skipped: 0, state: fields.find((f) => f.line === k + 1)!.name === name ? 'right' : 'wrong' }
  })
  return [...rows, ...seen.filter((s) => s.line > 5 || s.type !== 0).map((s): Read => ({ line: s.line, name: '', value: null, skipped: s.size, state: 'kept' }))]
}
