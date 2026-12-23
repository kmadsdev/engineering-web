// "Security Groups & Network ACLs": Reference rules, NA-08, PW-12 and PW-13. The gate is the network ACL, the door the security group.
export interface Rules { gateIn: boolean; door: boolean; program: boolean; gateOut: 'none' | 'linux' | 'all' }
export const PORTS: Record<Rules['gateOut'], [number, number] | null> = { none: null, linux: [32_768, 60_999], all: [1024, 65_535] }
export const FIRST: Rules = { gateIn: true, door: true, program: true, gateOut: 'none' }
export interface Client { id: 'linux' | 'windows'; name: string; address: string; port: number; picks: [number, number] }
/** Linux is checkout with the port of the page. The Windows computer and its port are chosen for this lab, from the range that the page names. */
export const CLIENTS: Client[] = [
  { id: 'linux', name: 'Checkout, with Linux', address: '10.40.12.7', port: 41_822, picks: [32_768, 60_999] },
  { id: 'windows', name: 'An office computer, with Windows', address: '10.40.12.8', port: 62_001, picks: [49_152, 65_535] },
]
export type Place = 'gate' | 'door' | 'program'
export interface Stop { place: Place; way: 'in' | 'out'; ok: boolean; says: string }
export interface Walk { stops: Stop[]; result: 'connected' | 'refused' | 'silence'; question: 'ACCEPT' | 'REJECT'; answer: 'ACCEPT' | 'REJECT' | null }

/** One SYN and its answer, station by station. It ends where it's dropped. */
export function walk(c: Client, r: Rules): Walk {
  const stops: Stop[] = []
  const add = (place: Place, way: 'in' | 'out', ok: boolean, says: string) => { stops.push({ place, way, ok, says }); return ok }
  const lost = (question: 'ACCEPT' | 'REJECT', answer: Walk['answer']): Walk => ({ stops, result: 'silence', question, answer })
  if (!add('gate', 'in', r.gateIn, r.gateIn ? 'Port 5432 is on the board, so the question goes in.' : 'No line fits port 5432. The question is dropped, and nobody is told.')) return lost('REJECT', null)
  if (!add('door', 'in', r.door, r.door ? 'The list allows port 5432. A line goes into the notebook.' : 'Nobody on the list may use port 5432. The question is dropped, and nobody is told.')) return lost('REJECT', null)
  add('program', 'in', true, r.program ? 'The database hears the question and says yes.' : 'No program listens on port 5432. The computer itself says no.')
  add('door', 'out', true, 'The notebook knows this connection. The answer goes out without a rule.')
  const p = PORTS[r.gateOut], open = !!p && c.port >= p[0] && c.port <= p[1]
  if (!add('gate', 'out', open, open ? `Port ${c.port} is on the board, so the answer goes out.` : p ? `The answer goes to port ${c.port}, and the board ends at ${p[1]}. It’s dropped.` : 'The board has no line for the way out. The answer is dropped.')) return lost('ACCEPT', 'REJECT')
  return { stops, result: r.program ? 'connected' : 'refused', question: 'ACCEPT', answer: 'ACCEPT' }
}
/** Share of the ports a system picks from that the way out doesn't cover. */
export function dropped(picks: [number, number], out: Rules['gateOut']): number {
  const p = PORTS[out], all = picks[1] - picks[0] + 1
  return p ? 1 - Math.max(0, Math.min(picks[1], p[1]) - Math.max(picks[0], p[0]) + 1) / all : 1
}
