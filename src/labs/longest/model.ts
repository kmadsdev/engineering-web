// "Routing Tables" ID-01 and RT-05: of all labels that fit, the longest wins. And "BGP & Autonomous Systems" RC-29: YouTube's lost hour.
export interface Label { net: number; len: number; to: string }
export const ip = (s: string) => s.split('.').reduce((n, x) => n * 256 + Number(x), 0)
export const dots = (n: number) => [24, 16, 8, 0].map((s) => (n >>> s) & 255).join('.')
export const label = (s: string, to: string): Label => { const [a, l] = s.split('/'); return { net: ip(a), len: Number(l), to } }
export const written = (l: Label) => (l.len ? `${dots(l.net)}/${l.len}` : 'no label')
export const lamps = (n: number) => Array.from({ length: 32 }, (_, i) => ((n >>> (31 - i)) & 1) === 1)
/** The first `len` lamps are the same. JavaScript doesn't shift by 32, so the empty label needs a line of its own. */
export const fits = (a: number, l: Label) => l.len === 0 || (a ^ l.net) >>> (32 - l.len) === 0
/** The first lamp in which the two differ, or -1. */
export const differs = (a: number, l: Label) => { const d = Math.clz32(a ^ l.net); return d < l.len ? d : -1 }
export const winner = (wall: readonly Label[], a: number) => wall.filter((l) => fits(a, l)).reduce<Label | undefined>((b, l) => (!b || l.len > b.len ? l : b), undefined)

/** The wall of router A. */
export const WALL = [label('10.20.7.192/26', 'the file servers'), label('10.20.0.0/20', 'São Paulo'), label('10.0.0.0/8', 'all other offices'), label('0.0.0.0/0', 'the internet')]
export const LETTERS = ['10.20.7.200', '10.20.7.130', '10.99.0.1', '198.51.100.80', '10.20.15.9', '10.20.16.9'].map(ip)

/** The big sack of 10.0.0.0/8, and the one letter in it that should get a bag of its own. */
export const SACK = ['10.99.0.200', '10.99.0.201', '10.99.0.1', '10.99.5.5', '10.20.16.9', '10.4.0.9'].map(ip), WANTED = SACK[0]
export const cutTo = (a: number, len: number) => (len === 0 ? 0 : (a & (-1 << (32 - len))) >>> 0)
export const own = (len: number): Label => ({ net: cutTo(WANTED, len), len, to: 'your bag' })
/** Which letters of the sack go to a new label of this length. With the same length as the old one it's the same label, and nothing changes. */
export const takes = (len: number) => SACK.filter((a) => winner([...WALL, own(len)], a)!.to === 'your bag')

export type Answer = 'none' | 'same' | 'two'
export const YOURS = label('208.65.152.0/22', 'YouTube'), THEIRS = label('208.65.153.0/24', 'Pakistan')
export const ANSWERS: Record<Answer, Label[]> = { none: [], same: [label('208.65.153.0/24', 'YouTube')], two: [label('208.65.153.0/25', 'YouTube'), label('208.65.153.128/25', 'YouTube')] }
export const VISITORS = ['208.65.152.20', '208.65.153.30', '208.65.153.200', '208.65.154.40', '208.65.155.50'].map(ip)
/** Where a letter goes, or 'both' if the same label hangs there twice. */
export function arrives(a: number, stranger: boolean, answer: Answer) {
  const wall = [YOURS, ...(stranger ? [THEIRS] : []), ...ANSWERS[answer]], best = winner(wall, a)!
  return new Set(wall.filter((l) => l.len === best.len && l.net === best.net).map((l) => l.to)).size > 1 ? 'both' : best.to
}
