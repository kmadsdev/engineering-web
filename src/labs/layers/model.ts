// Five layers around the page “Today”, from the page Decorator: build/step2.py, step3.py and step4.py, written again line by line.
export const LAYERS = ['count', 'login', 'cache', 'retry', 'limit'] as const
export type Layer = (typeof LAYERS)[number]
export type Order = readonly Layer[]
export const PROMISES = ['private', 'recovers', 'patient', 'truthful', 'modest'] as const
export type Promised = (typeof PROMISES)[number]
export const PATIENCE = 2500, TRIES = 3, PAUSE = 200

type Answer = readonly [ms: number, works: boolean]
type Call = (ticket: string, path: string) => string
export const ERROR: Answer = [100, false], SILENCE: Answer = [60_000, true], FINE: Answer = [200, true]
/** No page this time. Another try may help, unless it's `final`. */
class Failed { readonly text: string; readonly final: boolean; constructor(text: string, final = false) { this.text = text; this.final = final } }
/** A limit has ended this call. The layers inside that limit pass it on. */
class CutOff { readonly alarm: object; constructor(alarm: object) { this.alarm = alarm } }

class World {
  now = 0; asked = 0; calls = 0; alarms: { at: number }[] = []; plan: Answer[] = []; notes: [boolean, number][] = []
  wait(ms: number) {
    const first = this.alarms.reduce<{ at: number } | null>((a, b) => (a && a.at <= b.at ? a : b), null)
    if (first && first.at < this.now + ms) { this.now = first.at; throw new CutOff(first) }
    this.now += ms
  }
  server: Call = (_, path) => {
    this.calls++
    const [ms, works] = this.plan.shift() ?? FINE
    this.wait(ms)
    if (!works) throw new Failed('error 503')
    return `page of ${path}`
  }
}
const FAMILIES: Record<string, string> = { gaspar: '/fatou', ines: '/leo' }
const wrap: Record<Layer, (inner: Call, w: World, limit: number) => Call> = {
  count: (inner, w) => (ticket, path) => { const start = w.now; let works = false; try { const r = inner(ticket, path); works = true; return r } finally { w.notes.push([works, w.now - start]) } },
  login: (inner, w) => (ticket, path) => { w.asked++; w.wait(20); if (!FAMILIES[ticket]) throw new Failed('please log in', true); return inner(ticket, FAMILIES[ticket] + path) },
  cache: (inner) => { const kept = new Map<string, string>(); return (ticket, path) => { if (!kept.has(path)) kept.set(path, inner(ticket, path)); return kept.get(path)! } },
  retry: (inner, w) => (ticket, path) => { for (let left = TRIES - 1; ; left--) { try { return inner(ticket, path) } catch (e) { if (!(e instanceof Failed) || e.final || !left) throw e; w.wait(PAUSE) } } },
  limit: (inner, w, ms) => (ticket, path) => {
    const alarm = { at: w.now + ms }
    w.alarms.push(alarm)
    try { return inner(ticket, path) } catch (e) { if (e instanceof CutOff && e.alarm === alarm) throw new Failed(`no answer within ${ms} ms`); throw e } finally { w.alarms.pop() }
  },
}
const VISITS: [string, string, Answer[]][] = [['gaspar', '/today', [ERROR, SILENCE, FINE]], ['gaspar', '/today', []], ['ines', '/today', []], ['nobody', '/today', []], ['gaspar', '/photos', [SILENCE, SILENCE, SILENCE]]]
export interface Visit { result: string; ms: number; asked: number; calls: number }
export interface Day { visits: Visit[]; notes: [boolean, number][]; kept: Record<Promised, boolean> }

const isPage = (v: Visit) => v.result.startsWith('page of')
/** The five visits through the layers, named from the outside to the inside. */
export function play(order: Order, limit = 1000): Day {
  const w = new World(), call = order.reduceRight((inner, name) => wrap[name](inner, w, limit), w.server)
  const visits = VISITS.map(([ticket, path, plan]) => {
    w.plan = [...plan]; w.calls = 0; w.asked = 0
    const start = w.now
    let result: string
    try { result = call(ticket, path) } catch (e) { if (!(e instanceof Failed)) throw e; result = e.text }
    return { result, ms: w.now - start, asked: w.asked, calls: w.calls }
  })
  return { visits, notes: w.notes, kept: {
    private: visits[2].result === 'page of /leo/today' && !isPage(visits[3]),
    recovers: isPage(visits[0]),
    patient: Math.max(...visits.map((v) => v.ms)) <= PATIENCE,
    truthful: w.notes.length === visits.length && visits.every((v, i) => w.notes[i][0] === isPage(v) && w.notes[i][1] === v.ms),
    modest: Math.max(...visits.map((v) => v.asked)) <= 1,
  } }
}
/** The layers that stand wrong when a promise is broken, the outer one first: the pairs of the page's table in "All 120 Orders". Empty if the order isn't the reason, because the limit ends even a visit that goes well. */
export function wrong(order: Order, p: Promised): Layer[] {
  const out = (a: Layer, b: Layer) => order.indexOf(a) < order.indexOf(b)
  if (p === 'truthful') return (['login', 'cache', 'retry'] as const).filter((l) => out(l, 'count'))
  const [a, b] = ({ private: ['cache', 'login'], modest: ['retry', 'login'], recovers: ['limit', 'retry'], patient: ['retry', 'limit'] } as const)[p]
  return out(a, b) ? [a, b] : []
}
export const keeps = (d: Day) => PROMISES.filter((p) => d.kept[p]).length
export const allOrders = (list: Order = LAYERS): Order[] => (list.length < 2 ? [list] : list.flatMap((x) => allOrders(list.filter((y) => y !== x)).map((rest) => [x, ...rest])))
