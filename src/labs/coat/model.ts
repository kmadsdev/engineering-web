// The cloakroom of the page Hash Maps & Sets: 1,000 hooks, the last three digits of the phone number, and the next free hook. The five guests are those of its drawings.
export interface Guest { name: string; number: string }
export const GUESTS: readonly Guest[] = [{ name: 'Eva', number: '5480' }, { name: 'Ben', number: '9487' }, { name: 'Ana', number: '2483' }, { name: 'Cleo', number: '7483' }, { name: 'Dan', number: '1483' }]
export const guest = (name: string) => GUESTS.find((g) => g.name === name)!
/** The part of the rail that the lab shows. */
export const SHOWN = [480, 481, 482, 483, 484, 485, 486, 487]
export const CLIP = 'clip'
/** hook -> number on the slip, or a red clip. A hook without an entry is empty. */
export type Rail = Readonly<Record<number, string>>
export const home = (number: string, digits: number) => Number(number.slice(-digits))

/** The hooks that the attendant walks along for a number: until its slip, or until an empty hook. */
export function walk(rail: Rail, number: string, digits = 3) {
  const seen: number[] = []
  for (let h = home(number, digits); ; h++) {
    seen.push(h)
    if (rail[h] === number) return { seen, found: true }
    if (rail[h] === undefined) return { seen, found: false }
  }
}
/** Where a new coat goes: the first hook of its walk with nothing on it, or only a clip. */
export function place(rail: Rail, number: string, digits = 3) { let h = home(number, digits); while (rail[h] !== undefined && rail[h] !== CLIP) h++; return h }
export const hang = (rail: Rail, number: string, digits = 3): Rail => ({ ...rail, [place(rail, number, digits)]: number })
export const FULL: Rail = GUESTS.reduce((r, g) => hang(r, g.number), {} as Rail)
/** Cleo goes home. */
export const without = (clip: boolean): Rail => { const { [place({ 483: '2483' }, '7483')]: _, ...rest } = FULL; return clip ? { ...rest, 484: CLIP } : rest }

export type Moves = 'none' | 'shifted' | 'all'
/** The rail with 10,000 hooks and four digits. The old hooks keep their numbers. */
export function longRail(moves: Moves): Rail {
  let r: Rail = moves === 'all' ? {} : FULL
  for (const g of GUESTS) {
    const old = Number(Object.keys(FULL).find((h) => FULL[Number(h)] === g.number))
    if (moves === 'all' || (moves === 'shifted' && old !== home(g.number, 3))) { const { [old]: _, ...rest } = r; r = hang(rest, g.number, 4) }
  }
  return r
}
