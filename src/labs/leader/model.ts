// The rules of "Raft" (step1.py to step4.py): five servers, one log each, and messages that the reader delivers one by one.
// There is no clock. The reader says whose patience ends, and which message arrives next.
export interface Entry { term: number; what: string }
export interface Server {
  on: boolean
  /** Two servers hear each other if they stand on the same side of the cut. */
  side: 0 | 1
  role: 'follower' | 'candidate' | 'leader'
  term: number
  votedFor: number | null
  /** Entries from 81 on. Up to 80 all five are the same, from term 7. */
  log: Entry[]
  /** Everything up to here is confirmed, as far as this server knows. */
  commit: number
  votes: number[]
  next: number[]
  match: number[]
}
export type Message = { from: number; to: number; term: number } & (
  | { kind: 'ask'; last: [number, number] }
  | { kind: 'vote'; yes: boolean; older: boolean }
  | { kind: 'append'; prev: number; prevTerm: number; entries: Entry[]; commit: number }
  | { kind: 'got'; yes: boolean; have: number })
export interface Order { what: string; index: number; term: number; confirmed: boolean; gone: boolean }
export interface Group {
  servers: Server[]; way: Message[]; orders: Order[]; says: string[]
  /** The rule that nobody votes for an older log. The page's step 5 switches it off. */
  check: boolean
  /** What has happened so far, for the task. */
  seen: { two: boolean; only: boolean; lost: boolean; refused: boolean; broken: boolean }
}
export const BASE = 80, MAJORITY = 3
export const PEOPLE = ['Ana', 'Paul', 'Mia']
export const name = (i: number) => `S${i + 1}`
const all = [0, 1, 2, 3, 4]
export const end = (s: Server) => BASE + s.log.length
export const termAt = (s: Server, index: number) => (index > BASE ? s.log[index - BASE - 1]?.term : index === BASE ? 7 : undefined)
export const last = (s: Server): [number, number] => [termAt(s, end(s))!, end(s)]
export const older = (a: [number, number], b: [number, number]) => a[0] < b[0] || (a[0] === b[0] && a[1] < b[1])
export const hear = (g: Group, a: number, b: number) => g.servers[a].on && g.servers[b].on && g.servers[a].side === g.servers[b].side
export const leaders = (g: Group) => all.filter((i) => g.servers[i].on && g.servers[i].role === 'leader')

export const start = (check = true): Group => ({
  servers: all.map((i) => ({ on: true, side: 0, role: i ? 'follower' : 'leader', term: 7, votedFor: 0, log: [], commit: BASE, votes: [], next: all.map(() => BASE + 1), match: all.map(() => BASE) })),
  way: [], orders: [], says: [], check, seen: { two: false, only: false, lost: false, refused: false, broken: false },
})

const say = (g: Group, text: string) => { g.says = [text, ...g.says].slice(0, 6) }
const send = (g: Group, m: Message) => { if (hear(g, m.from, m.to)) g.way.push(m) }
function see(g: Group, i: number, term: number) {
  const s = g.servers[i]
  if (term <= s.term) return
  if (s.role === 'leader') say(g, `${name(i)} hears of term ${term} and stops leading.`)
  s.term = term; s.votedFor = null; s.role = 'follower'
}
function sendLog(g: Group, i: number, to: number) {
  const s = g.servers[i], prev = s.next[to] - 1
  send(g, { from: i, to, term: s.term, kind: 'append', prev, prevTerm: termAt(s, prev)!, entries: s.log.slice(prev - BASE), commit: s.commit })
}
function append(g: Group, i: number, what: string) {
  const s = g.servers[i]
  s.log.push({ term: s.term, what })
  s.match[i] = end(s)
  for (const to of all) if (to !== i) sendLog(g, i, to)
}
function confirm(g: Group, i: number) {
  const s = g.servers[i], safe = [...s.match].sort((a, b) => b - a)[MAJORITY - 1]
  // A leader counts copies only for entries of its own term
  if (safe <= s.commit || termAt(s, safe) !== s.term) return
  s.commit = safe
  for (const o of g.orders) if (!o.confirmed && o.index <= safe && termAt(s, o.index) === o.term) { o.confirmed = true; say(g, `Three machines have ${o.what}’s order. ${name(i)} confirms it.`) }
}
function arrive(g: Group, m: Message) {
  const s = g.servers[m.to], who = name(m.to), from = name(m.from)
  const before = s.term, said = g.says[0]
  see(g, m.to, m.term)
  if (m.kind === 'ask') {
    const old = older(m.last, last(s)), free = s.votedFor === null || s.votedFor === m.from
    const yes = m.term >= s.term && free && !(g.check && old)
    if (yes) s.votedFor = m.from
    say(g, yes ? `${who} votes for ${from}.` : `${who} says no: ${m.term < s.term ? `it’s term ${s.term} already` : !free ? `it has voted for ${name(s.votedFor!)} in term ${s.term}` : `${from}’s log is older than its own`}.`)
    send(g, { from: m.to, to: m.from, term: s.term, kind: 'vote', yes, older: old })
    if (!yes && free && old && g.orders.some((o) => o.confirmed && !o.gone && termAt(g.servers[m.from], o.index) !== o.term)) g.seen.refused = true
  } else if (m.kind === 'vote') {
    if (!m.yes) { say(g, `${who} gets a no from ${from}.`); return }
    if (s.role !== 'candidate' || m.term !== s.term) { say(g, s.role === 'leader' && m.term === s.term ? `${who} leads already and doesn’t need ${from}’s vote.` : `${from}’s vote comes too late. ${who} doesn’t ask for votes in term ${m.term} any more.`); return }
    s.votes.push(m.from)
    if (s.votes.length < MAJORITY) { say(g, `${who} has ${s.votes.length} votes. It needs ${MAJORITY}.`); return }
    s.role = 'leader'; s.next = all.map(() => end(s) + 1); s.match = all.map(() => BASE)
    say(g, `${who} has ${MAJORITY} votes and leads term ${s.term}. It starts with an empty line of its own.`)
    append(g, m.to, '')
  } else if (m.kind === 'append') {
    if (m.term < s.term) { say(g, `${who} answers ${from}: it’s term ${s.term} already.`); send(g, { from: m.to, to: m.from, term: s.term, kind: 'got', yes: false, have: 0 }); return }
    s.role = 'follower'
    if (termAt(s, m.prev) !== m.prevTerm) { say(g, `${who} lacks line ${m.prev} and says so.`); send(g, { from: m.to, to: m.from, term: s.term, kind: 'got', yes: false, have: Math.min(s.commit, m.prev - 1) }); return }
    let crossed = 0, added = 0
    m.entries.forEach((e, k) => {
      const at = m.prev + 1 + k - BASE - 1
      if (s.log[at] && s.log[at].term !== e.term) { crossed += s.log.length - at; s.log.length = at }
      if (at === s.log.length) { s.log.push(e); added++ }
    })
    const have = m.prev + m.entries.length
    s.commit = Math.max(s.commit, Math.min(m.commit, have))
    say(g, crossed ? `${who} crosses out ${crossed === 1 ? 'a line' : `${crossed} lines`} that nobody confirmed, and writes what ${from} says.` : added ? `${who} writes down ${added === 1 ? `line ${have}` : `${added} lines`}.` : before < m.term ? `${who} follows ${from} in term ${m.term}.` : `${who} hears that ${from} still leads.`)
    send(g, { from: m.to, to: m.from, term: s.term, kind: 'got', yes: true, have })
  } else {
    if (s.role !== 'leader' || m.term !== s.term) { if (g.says[0] === said) say(g, s.role === 'leader' ? `${from}’s answer is from term ${m.term}. ${who} puts it away.` : `${who} doesn’t lead any more and puts ${from}’s answer away.`); return }
    if (!m.yes) { s.next[m.from] = m.have + 1; say(g, `${who} sends ${from} what it lacks.`); sendLog(g, m.to, m.from); return }
    say(g, `${who} knows that ${from} has everything up to line ${m.have}.`)
    s.match[m.from] = Math.max(s.match[m.from], m.have); s.next[m.from] = Math.max(s.next[m.from], m.have + 1)
    confirm(g, m.to)
  }
}
/** Drops what can't arrive any more, and looks at what has become true. */
function settle(g: Group) {
  const way = g.way.filter((m) => hear(g, m.from, m.to))
  g.way = way
  if (leaders(g).length > 1) {
    g.seen.two = true
    const top = Math.max(...leaders(g).map((i) => g.servers[i].term))
    if (g.orders.some((o) => o.confirmed && o.term === top) && g.orders.some((o) => !o.confirmed && !o.gone && o.term < top && leaders(g).some((i) => g.servers[i].term === o.term))) g.seen.only = true
  }
  for (const o of g.orders) if (!o.gone && !g.servers.some((s) => termAt(s, o.index) === o.term)) {
    o.gone = true
    if (o.confirmed) g.seen.broken = true; else g.seen.lost = true
    say(g, `${o.what}’s order is on no machine any more. ${o.confirmed ? 'It was confirmed!' : 'Nobody had confirmed it.'}`)
  }
  return g
}
// Entries and messages never change, so only what holds them is copied
const copy = (g: Group): Group => ({ ...g, servers: g.servers.map((s) => ({ ...s, log: [...s.log], votes: [...s.votes], next: [...s.next], match: [...s.match] })), way: [...g.way], orders: g.orders.map((o) => ({ ...o })), seen: { ...g.seen } })
const act = (g: Group, f: (g: Group) => void) => { const c = copy(g); f(c); return settle(c) }

export const deliver = (g: Group, k = 0) => act(g, (c) => { const [m] = c.way.splice(k, 1); if (m) arrive(c, m) })
export const drop = (g: Group, k = 0) => act(g, (c) => { c.way.splice(k, 1) })
/** This server's patience ends: a new term, its own vote, and a question to everybody. */
export const ask = (g: Group, i: number) => act(g, (c) => {
  const s = c.servers[i]
  if (!s.on || s.role === 'leader') return
  s.role = 'candidate'; s.term++; s.votedFor = i; s.votes = [i]
  say(c, `${name(i)} has heard no leader for too long. It asks for votes in term ${s.term}.`)
  for (const to of all) if (to !== i) send(c, { from: i, to, term: s.term, kind: 'ask', last: last(s) })
})
export const order = (g: Group, i: number) => act(g, (c) => {
  const s = c.servers[i]
  if (!s.on || s.role !== 'leader') return
  const k = c.orders.length, what = PEOPLE[k % PEOPLE.length] + (k >= PEOPLE.length ? ` ${Math.floor(k / PEOPLE.length) + 1}` : '')
  c.orders.push({ what, index: end(s) + 1, term: s.term, confirmed: false, gone: false })
  say(c, `${name(i)} writes ${what}’s order on line ${end(s) + 1}.`)
  append(c, i, what)
})
/** Every leader calls the others, even if there's nothing new. */
export const call = (g: Group) => act(g, (c) => { say(c, leaders(c).length ? `${leaders(c).map(name).join(' and ')} ${leaders(c).length > 1 ? 'call' : 'calls'} the others.` : 'Nobody leads, so nobody calls.'); for (const i of leaders(c)) for (const to of all) if (to !== i) sendLog(c, i, to) })
/** Off keeps the term, the vote and the log: they're on the disk. */
export const power = (g: Group, i: number) => act(g, (c) => { const s = c.servers[i]; s.on = !s.on; s.role = 'follower'; s.votes = []; say(c, `${name(i)} is ${s.on ? 'on again, with everything that was on its disk' : 'off'}.`) })
export const move = (g: Group, i: number) => act(g, (c) => { const s = c.servers[i]; s.side = s.side ? 0 : 1; say(c, c.servers.every((x) => x.side === s.side) ? 'Everybody hears everybody again.' : `${name(i)} is on ${s.side ? 'the other' : 'this'} side of the cut now.`) })
/** Does a call of the leaders still change something? */
export const restless = (g: Group) => leaders(g).some((i) => all.some((j) => j !== i && hear(g, i, j) && (g.servers[j].term !== g.servers[i].term || end(g.servers[j]) !== end(g.servers[i]) || g.servers[j].commit !== g.servers[i].commit || g.servers[j].role !== 'follower' || last(g.servers[j])[0] !== last(g.servers[i])[0])))
export const solved = (g: Group) => g.seen.two && g.seen.only && g.seen.lost && g.seen.refused
