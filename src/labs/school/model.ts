// The ten families of the page Breadth-First Search (build/step1.py), and the calls that they make.
export const LISTS: Record<string, readonly string[]> = {
  Adebayo: ['Bela', 'Cem', 'Dara', 'Emil'], Bela: ['Adebayo', 'Cem', 'Fenna'], Cem: ['Adebayo', 'Bela', 'Fenna'], Dara: ['Adebayo', 'Fenna'], Emil: ['Adebayo', 'Fenna', 'Gitta'],
  Fenna: ['Bela', 'Cem', 'Dara', 'Emil', 'Gitta', 'Hugo'], Gitta: ['Emil', 'Fenna', 'Sibel'], Hugo: ['Fenna', 'Jurek'], Jurek: ['Hugo', 'Sibel'], Sibel: ['Gitta', 'Jurek'],
}
export const SCHOOL = 'Adebayo'
export const FAMILIES = Object.keys(LISTS)

export interface Town {
  /** Slips "call my friends", the oldest first. */
  pile: readonly string[]
  /** How many calls lie between the school and a family. Who isn't in it doesn't know yet. */
  calls: Readonly<Record<string, number>>
  /** Who told them. */
  by: Readonly<Record<string, string>>
}
export const START: Town = { pile: [SCHOOL], calls: { [SCHOOL]: 0 }, by: {} }
/** One slip is taken, and that family calls everybody on its list. Whoever hears it for the first time puts a slip on the pile in the same moment. */
export function take(t: Town, from: 'front' | 'top') {
  const who = from === 'front' ? t.pile[0] : t.pile.at(-1)!, calls = { ...t.calls }, by = { ...t.by }
  const heard = LISTS[who].filter((f) => !(f in calls))
  for (const f of heard) { calls[f] = calls[who] + 1; by[f] = who }
  return { who, heard, town: { pile: [...(from === 'front' ? t.pile.slice(1) : t.pile.slice(0, -1)), ...heard], calls, by } as Town }
}
export const longest = (t: Town) => FAMILIES.reduce((a, b) => ((t.calls[b] ?? 0) > (t.calls[a] ?? 0) ? b : a))
/** From a family back to the school, one note after the other. */
export const wayBack = (t: Town, from: string) => { const way = [from]; while (way.at(-1)! in t.by) way.push(t.by[way.at(-1)!]); return way }

export interface Round { does: 'tell' | 'ask'; who: string[]; calls: number; heard: string[] }
/** Those who know call for the first `tell` rounds. From then on those who don't know ask down their list until one yes (ID-03). */
export function rounds(tell: number): Round[] {
  const know = new Set([SCHOOL]), out: Round[] = []
  let fresh = [SCHOOL]
  while (out.length < tell ? fresh.length : know.size < FAMILIES.length) {
    if (out.length < tell) {
      const heard = [...new Set(fresh.flatMap((f) => LISTS[f]))].filter((f) => !know.has(f))
      out.push({ does: 'tell', who: fresh, calls: fresh.reduce((n, f) => n + LISTS[f].length, 0), heard })
      fresh = heard
    } else {
      const who = FAMILIES.filter((f) => !know.has(f)), heard = who.filter((f) => LISTS[f].some((x) => know.has(x)))
      out.push({ does: 'ask', who, calls: who.reduce((n, f) => { const yes = LISTS[f].findIndex((x) => know.has(x)); return n + (yes < 0 ? LISTS[f].length : yes + 1) }, 0), heard })
      fresh = heard
    }
    fresh.forEach((f) => know.add(f))
  }
  return out
}
export const total = (r: Round[]) => r.reduce((n, x) => n + x.calls, 0)
/** Everybody knows after this round. */
export const lastNews = (r: Round[]) => r.findLastIndex((x) => x.heard.length) + 1
