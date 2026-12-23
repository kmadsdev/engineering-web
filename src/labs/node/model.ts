// Maré's cluster from "Distributed Caches": Reference cluster, CL-08 and DL-28.
export const CLUSTER = { reads: 100_000, miss: 0.01, limit: 12_000, gb: 120, slots: 16_384 }
/** Loads per second that reach the database: every question for a lost node, and the usual misses of the others. */
export const loads = (nodes: number, lost: number) => CLUSTER.reads * (lost / nodes + (1 - lost / nodes) * CLUSTER.miss)
/** The smallest cluster in which the loss of one node fits. */
export const enough = Math.ceil((CLUSTER.reads - CLUSTER.reads * CLUSTER.miss) / (CLUSTER.limit - CLUSTER.reads * CLUSTER.miss) - 1e-9)

/** The place of a key: CRC16 (XMODEM) of its name, modulo 16,384. Only the part in braces counts, if there is one. */
export function slotOf(key: string): number {
  const open = key.indexOf('{'), close = key.indexOf('}', open + 1)
  const part = open >= 0 && close > open + 1 ? key.slice(open + 1, close) : key
  let crc = 0
  for (const byte of new TextEncoder().encode(part)) {
    crc ^= byte << 8
    for (let i = 0; i < 8; i++) crc = crc & 0x8000 ? ((crc << 1) ^ 0x1021) & 0xffff : (crc << 1) & 0xffff
  }
  return crc % CLUSTER.slots
}
export const nodeOf = (slot: number, nodes: number) => Math.floor((slot * nodes) / CLUSTER.slots)
