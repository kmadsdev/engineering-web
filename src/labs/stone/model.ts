// "Congestion Control": Line and Sender of step1.py, Carmen (Reno) of step2.py and Esteban (a small BBR) of step4.py, line by line.
// The home line of the page runs through the same code in the tests.
export interface Shape { serve: number; trip: number; room: number }
export const MILL: Shape = { serve: 2, trip: 10, room: 20 }, HOME: Shape = { serve: (1538 * 8) / 50e6, trip: 0.04, room: 650 }

type Event = [time: number, n: number, call: () => void]
/** Everything goes through here in turn. What finds the queue full is thrown away, and nobody says so. */
export class Line {
  now = 0; free = 0; dropped = 0
  /** When each lost one fell. */
  falls: number[] = []
  private heap: Event[] = []; private n = 0
  constructor(readonly shape: Shape) {}
  at(time: number, call: () => void) {
    const h = this.heap, e: Event = [time, ++this.n, call]
    let i = h.length
    for (; i > 0; ) { const up = (i - 1) >> 1; if (!before(e, h[up])) break; h[i] = h[up]; i = up }
    h[i] = e
  }
  private pop(): Event {
    const h = this.heap, top = h[0], e = h.pop()!
    if (h.length) {
      let i = 0
      for (let c = 1; c < h.length; c = 2 * i + 1) { if (c + 1 < h.length && before(h[c + 1], h[c])) c++; if (!before(h[c], e)) break; h[i] = h[c]; i = c }
      h[i] = e
    }
    return top
  }
  run(until: number) {
    while (this.heap.length && this.heap[0][0] <= until) { const [time, , call] = this.pop(); this.now = time; call() }
    this.now = until
  }
  /** In front of a newcomer: the one that is being served, and all that wait. */
  waiting() { return Math.max(0, this.free - this.now) / this.shape.serve }
  arrive(sender: Sender, number: number) {
    if (this.waiting() > this.shape.room) { this.dropped++; this.falls.push(this.now) }
    else { this.free = Math.max(this.free, this.now) + this.shape.serve; this.at(this.free, () => sender.bell(number)) }
  }
}
const before = (a: Event, b: Event) => a[0] < b[0] || (a[0] === b[0] && a[1] < b[1])

/** A fixed number under way: the reader's own hand. */
export class Sender {
  sent = 0; done = 0; trip = 0; underWay: [number, number][] = []
  constructor(readonly line: Line, public window: number) {}
  fill() { while (this.underWay.length < Math.trunc(this.window)) this.send() }
  send() {
    const number = ++this.sent, { line } = this
    this.underWay.push([number, line.now])
    line.at(line.now + line.shape.trip - line.shape.serve, () => line.arrive(this, number))
  }
  bell(number: number) {
    let lost = 0
    while (this.underWay[0][0] < number) { this.underWay.shift(); lost++ }
    this.done++
    this.trip = this.line.now - this.underWay.shift()![1]
    this.news(number, lost)
    this.fill()
  }
  news(_number: number, _lost: number) {}
}
/** Carmen: two for each bell at first, half after a missing one, then one more per round. */
export class Reno extends Sender {
  limit = Infinity; cutAt = 0; heard = -1; cuts: { t: number; from: number; to: number }[] = []; log: [t: number, window: number, trip: number][] = []
  news(number: number, lost: number) {
    this.heard = this.line.now
    if (lost && number - 1 > this.cutAt) this.cut()
    else if (this.window < this.limit) this.window += 1
    else this.window += 1 / this.window
    this.log.push([this.line.now, this.window, this.trip])
  }
  cut() {
    const from = this.window
    this.window = this.limit = Math.max(2, this.window * 0.5)
    this.cutAt = this.sent
    this.log.push([this.line.now, this.window, this.trip])
    this.cuts.push({ t: this.line.now, from, to: this.window })
  }
  /** The last resort: nothing heard for 25 round trips. */
  watch() {
    const pause = 25 * this.line.shape.trip
    if (this.underWay.length && this.line.now - this.heard >= pause) { this.underWay = []; this.limit = Math.max(2, this.window / 2); this.window = 1; this.cutAt = this.sent }
    this.fill()
    this.line.at(this.line.now + pause, () => this.watch())
  }
}
const GAINS = [1.25, 0.75, 1, 1, 1, 1, 1, 1], MARGIN = 0.99
/** Esteban: he measures how fast the bells come and how late, and sends at that pace. */
export class Bbr extends Reno {
  rates: [round: number, rate: number][] = []; best = 0; least = Infinity; leastAt = 0
  state: 'startup' | 'drain' | 'cruise' | 'look' = 'startup'
  gain = 2.885; flat = 0; goal = 0; roundEnd = 0; rounds = 0; phase = 0; phaseAt = 0; pauseEnd = 0; running = false
  notes: [number, number, number][] = []
  fill() { if (!this.running) { this.running = true; this.tick() } }
  tick() {
    if (this.underWay.length < Math.trunc(this.window)) { this.notes.push([this.sent + 1, this.done, this.line.now]); this.send() }
    const pace = MARGIN * this.gain * (this.best || 10 / this.line.shape.trip)
    this.line.at(this.line.now + 1 / pace, () => this.tick())
  }
  news(number: number, _lost: number) {
    const now = (this.heard = this.line.now)
    while (this.notes[0][0] < number) this.notes.shift()
    const [, doneThen, then] = this.notes.shift()!
    const newRound = number > this.roundEnd
    if (newRound) { this.roundEnd = this.sent; this.rounds++ }
    const rate = (this.done - doneThen) / (now - then)
    while (this.rates.length && this.rates[this.rates.length - 1][1] <= rate) this.rates.pop()
    this.rates.push([this.rounds, rate])
    while (this.rates[0][0] < this.rounds - 10) this.rates.shift()
    this.best = this.rates[0][1]
    const expired = now - this.leastAt > 250 * this.line.shape.trip
    if (this.trip <= this.least || expired) { this.least = this.trip; this.leastAt = now }
    this.steer(now, newRound, expired)
    const fit = this.best * this.least
    this.window = this.state === 'look' ? 4 : Math.max(4, this.state === 'startup' ? 2.885 * fit : 2 * fit)
    this.log.push([now, this.underWay.length, this.trip])
  }
  steer(now: number, newRound: boolean, expired: boolean) {
    const fit = this.best * this.least
    if (this.state === 'startup' && newRound) {
      this.flat = this.best > this.goal * 1.25 ? 0 : this.flat + 1
      if (this.flat === 0) this.goal = Math.max(this.goal, this.best)
      if (this.flat >= 3) { this.state = 'drain'; this.gain = 1 / 2.885 }
    } else if (this.state === 'drain' && this.underWay.length <= fit) { this.state = 'cruise'; this.phase = 2; this.phaseAt = now }
    else if (this.state === 'look' && now >= this.pauseEnd) { this.state = 'cruise'; this.phase = 2; this.phaseAt = this.leastAt = now }
    else if (this.state === 'cruise') {
      if (expired) { this.state = 'look'; this.gain = 1; this.pauseEnd = now + 5 * this.line.shape.trip + this.least; return }
      if (now - this.phaseAt > this.least) { this.phase = (this.phase + 1) % 8; this.phaseAt = now }
      this.gain = GAINS[this.phase]
    }
  }
}

export type Who = 'you' | 'carmen' | 'esteban'
export const LONG = 1800
export interface Second { underWay: number; /** In the chute, without the one under the stone. */ chute: number; /** Is one being ground? */ grinds: boolean; slides: number; bell: number; done: number; fallen: number }
export interface Day { seconds: Second[]; cuts: Reno['cuts']; falls: number[] }
/** Half an hour at the mill, second by second. */
export function day(who: Who, window: number, room: number): Day {
  const line = new Line({ ...MILL, room }), s = who === 'you' ? new Sender(line, window) : who === 'carmen' ? new Reno(line, 2) : new Bbr(line, 2)
  if (s instanceof Reno) s.watch(); else s.fill()
  const seconds: Second[] = []
  for (let t = 0; t <= LONG; t++) {
    line.run(t)
    const inside = Math.ceil(line.waiting() - 1e-9)
    seconds.push({ underWay: s.underWay.length, chute: Math.max(0, inside - 1), grinds: inside > 0, slides: s.sent - s.done - line.dropped - inside, bell: s.trip, done: s.done, fallen: line.dropped })
  }
  return { seconds, cuts: s instanceof Reno ? s.cuts : [], falls: line.falls }
}
/** Share of the last minute in which the stone had something to grind. */
export const busy = (d: Day, t: number) => { const part = d.seconds.slice(Math.max(1, t - 59), t + 1); return part.length ? part.filter((s) => s.grinds).length / part.length : 0 }
/** How long a single small basket takes if somebody tips it now: it stands behind all that are on the way already. */
export const single = (s: Second) => Math.max(MILL.trip, (s.slides + s.chute + (s.grinds ? 1 : 0) + 1) * MILL.serve)
