// What the reader has done. It stays in this browser and goes nowhere else.
import { useSyncExternalStore } from 'react'

export interface Saved {
  read: Record<string, string[]>
  labs: string[]
  quiz: Record<string, number[]>
  last: { path: string; title: string; topic: string; topicTitle: string } | null
  theme?: 'light' | 'dark'
  nav?: 'open' | 'closed'
  panel?: 'open' | 'closed'
}
const KEY = 'engineering-archive'
const EMPTY: Saved = { read: {}, labs: [], quiz: {}, last: null }
let state: Saved = EMPTY
let loaded = false
const listeners = new Set<() => void>()

function load(): Saved {
  if (loaded) return state
  loaded = true
  try { state = { ...EMPTY, ...JSON.parse(localStorage.getItem(KEY) ?? '{}') } } catch { /* no storage: progress lasts until the page is closed */ }
  return state
}
export function save(change: Partial<Saved>) {
  state = { ...load(), ...change }
  try { localStorage.setItem(KEY, JSON.stringify(state)) } catch { /* as above */ }
  listeners.forEach((f) => f())
}
if (typeof window !== 'undefined') addEventListener('storage', (e) => { if (e.key === KEY) { loaded = false; load(); listeners.forEach((f) => f()) } })

export const getSaved = load
export const useSaved = () => useSyncExternalStore((f) => { listeners.add(f); return () => listeners.delete(f) }, load, () => EMPTY)

export function toggleRead(path: string, id: string, on?: boolean) {
  const old = load().read[path] ?? []
  const add = on ?? !old.includes(id)
  save({ read: { ...load().read, [path]: add ? [...new Set([...old, id])] : old.filter((x) => x !== id) } })
}
export const finishLab = (id: string) => { if (!load().labs.includes(id)) save({ labs: [...load().labs, id] }) }
