// Perla's strip from the page Dynamic Programming: the coins 1, 4 and 6, and the fewest coins for each amount.
export const COINS = [1, 4, 6] as const
export type Coin = (typeof COINS)[number]
export interface Place { coins: number; last: Coin | null }
/** Under each amount: how many coins it takes at best, and the last one. With `fours` it's the strip for a till with so many coins of 4. */
export function strip(to: number, fours = Infinity): Place[] {
  const less = fours > 0 && fours < Infinity ? strip(to, fours - 1) : null, out: Place[] = [{ coins: 0, last: null }]
  for (let amount = 1; amount <= to; amount++) {
    let best: Place = { coins: Infinity, last: null }
    for (const last of COINS) {
      if (last > amount || (last === 4 && fours === 0)) continue
      const coins = 1 + (last === 4 && less ? less : out)[amount - last].coins
      if (coins < best.coins) best = { coins, last }
    }
    out.push(best)
  }
  return out
}
/** What it takes if this coin is the last one. */
export const withLast = (s: readonly Place[], amount: number, last: Coin) => 1 + s[amount - last].coins
/** Enno: always the largest coin that fits. */
export function enno(amount: number): Coin[] { const out: Coin[] = []; while (amount) { const c = COINS.findLast((x) => x <= amount)!; out.push(c); amount -= c } return out }
/** The coins that the strip gives, read from right to left. */
export function readBack(s: readonly Place[], amount: number): Coin[] { const out: Coin[] = []; while (amount) { const c = s[amount].last!; out.push(c); amount -= c } return out }
