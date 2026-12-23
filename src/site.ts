import raw from './generated/site.json'
import type { AreaRef, Depth } from './types'

const DEPTH: Record<string, Depth> = { p: 'plan', b: 'base', d: 'deep' }
type Raw = [string, string, string, [string, string, [string, string, string, string, number, number][]][]][]

export const AREAS: AreaRef[] = (raw as unknown as Raw).map(([slug, code, name, groups]) => ({
  slug, code, name,
  groups: groups.map(([g, section, subjects]) => ({
    name: g, section,
    subjects: subjects.map(([path, n, title, depth, minutes, topics]) => ({ path, code: `${code}.${n}`, title, depth: DEPTH[depth], minutes: minutes || null, topics })),
  })),
}))
export const area = (slug: string) => AREAS.find((a) => a.slug === slug)!
export const subjectsOf = (a: AreaRef) => a.groups.flatMap((g) => g.subjects)
export const subjectAt = (path: string) => {
  const [, slug, ...rest] = path.split('/')
  const a = AREAS.find((x) => x.slug === slug)
  return a && subjectsOf(a).find((s) => s.path === rest.join('/'))
}

export const DEPTHS: Record<Depth, { word: string; means: string }> = {
  deep: { word: 'Learning path', means: 'A finished page. It starts with a scene from real life and goes down to the bytes. Its numbers have sources or are computed.' },
  base: { word: 'Facts', means: 'The facts that hold the subject up, with their sources. It has no scene at the start and nothing to build yet.' },
  plan: { word: 'Outline', means: 'Only a list of what the subject will cover. Nothing in it has been checked against sources yet.' },
}

export const BASE = import.meta.env.BASE_URL.replace(/\/$/, '')
export const url = (path: string) => `${BASE}/${path}`
export const plural = (n: number, one: string, many = one + 's') => `${n.toLocaleString('en-US')} ${n === 1 ? one : many}`
