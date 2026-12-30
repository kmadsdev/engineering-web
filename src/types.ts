export type Depth = 'plan' | 'base' | 'deep'
export interface LinkRef { title: string; href: string | null }
export interface MotionStep { at: number; time: string; text: string }
export interface TopicRow { code: string; title: string; answers: string; written: boolean }
export interface Group { name: string; sub: string; topics?: TopicRow[] }
export interface Motion { t: 'motion'; src: string; w: number; h: number; need: number; seconds: number; steps: MotionStep[]; title: string; caption: string }
export type Block = { t: 'html'; html: string } | Motion
export interface Section { id: string; code: string | null; title: string; titleHtml: string; answers: string; group: string; level: number; blocks: Block[] }
export interface Level { id: string; title: string; tab: string; number: number | null; audience: string; minutes: number | null; intro: Block[]; sections: Section[] }
export interface Program { file: string; name: string; bytes: number; lines: number; about: string }

/** One subject as the menus and lists know it. */
export interface SubjectRef { path: string; code: string; title: string; depth: Depth; minutes: number | null; topics: number }
export interface GroupRef { name: string; section: string; subjects: SubjectRef[] }
export interface AreaRef { slug: string; code: string; name: string; groups: GroupRef[] }

interface Base { path: string; title: string; description: string }
export interface SubjectPage extends Base {
  kind: 'subject'; area: string; code: string; depth: Depth; minutes: number | null; group: string; section: string
  intro: Block[]; needs: LinkRef[]; needsNote: string; leads: LinkRef[]
  levels: Level[]; groups: Group[]; programs: Program[]; quiz: { says: string; truth: string }[]
}
export interface OverviewPage extends Base {
  kind: 'overview'; area: string
  start: { path: string; question: string; needs: number[] }[]
  questions: Record<string, string>
  cases: { title: string; answers: string; subject: string; href: string }[]
}
export interface HomePage extends Base { kind: 'home' }
export interface LabsPage extends Base { kind: 'labs'; area: string }
export interface LabPage extends Base { kind: 'lab'; area: string; lab: string }
export interface AboutPage extends Base { kind: 'about'; photos: { title: string; author: string; licence: string; licenceUrl: string; page: string; changes: string; subject: string; href: string }[] }
export interface MissingPage extends Base { kind: 'missing' }
export type PageData = SubjectPage | OverviewPage | HomePage | LabsPage | LabPage | AboutPage | MissingPage
/** Below a drawing that's wider than its frame. */
export const SWIPE = 'Swipe sideways to see the rest'
