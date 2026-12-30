import type { ComponentType } from 'react'

export interface LabProps {
  /** The reader has done what the task asks. The text says what it means. */
  onSolved(meaning: string): void
}
export interface Lab {
  id: string
  area: string
  title: string
  /** One sentence on what to try. */
  task: string
  /** What the lab is about, for lists. */
  about: string
  /** Topics where it stands, the first one is where its numbers come from. */
  topics: { path: string; id: string; title: string }[]
  /** Room that is kept until the lab has loaded: [wide, phone] in px. */
  height: [number, number]
  load(): Promise<{ default: ComponentType<LabProps> }>
}
const CA = 'subjects/system-design/caching-strategies/cache-aside'
const RZ = 'subjects/cloud/cloud-models/regions-availability-zones'
const BE = 'subjects/system-design/capacity-estimation/back-of-the-envelope-math'
const LN = 'subjects/system-design/capacity-estimation/latency-numbers'
const SA = 'subjects/system-design/core-trade-offs/synchronous-vs-asynchronous-communication'

const IAM = 'subjects/cloud/accounts-access/cloud-iam-roles-policies'
const DC = 'subjects/system-design/cache-operations/distributed-caches'
const SG = 'subjects/cloud/cloud-networking/security-groups-network-acls'
const ID = 'subjects/apis-backend/correctness-patterns/idempotency'
const PO = 'subjects/apis-backend/http-methods/post'

export const LABS: Lab[] = [
  {
    id: 'request-path', area: 'system-design', title: 'Request path',
    task: 'Find the hit ratio at which the database gives up.',
    about: 'A web shop with 100,000 questions a second. Turn the cache down and see who is sent away.',
    topics: [{ path: CA, id: 'dl-08', title: 'Load by Hit Ratio' }, { path: CA, id: 'rw-04', title: 'Hit & Miss Path' }],
    height: [884, 1422], load: () => import('./request-path/Lab'),
  },
  {
    id: 'race', area: 'system-design', title: 'Race in your hands',
    task: 'Leave the wrong price in the cache, although everybody follows the rules.',
    about: 'You decide who goes next: Ana, who looks a price up, or Clara, who changes it.',
    topics: [{ path: CA, id: 'rr-10', title: 'Stale-Set Race' }, { path: CA, id: 'rr-11', title: 'Lease Tokens' }],
    height: [584, 990], load: () => import('./race/Lab'),
  },
  {
    id: 'zones', area: 'cloud', title: 'Break a zone',
    task: 'Place your servers and copies so that the shop goes on when a whole zone goes dark.',
    about: 'Three zones, a ticket shop and a power cut. See what still works, what is lost and for how long.',
    topics: [{ path: RZ, id: 'cp-07', title: 'Multi-Zone Placement' }, { path: RZ, id: 'mz-08', title: 'N+1 Zone Capacity' }, { path: RZ, id: 'zf-14', title: 'Failover After a Zone Loss' }, { path: RZ, id: 'zf-17', title: 'Losing Two of Three Zones' }],
    height: [596, 1504], load: () => import('./zones/Lab'),
  },
  {
    id: 'estimator', area: 'system-design', title: 'Estimator',
    task: 'Six guesses make this bill. Find the one that moves it most.',
    about: 'From people a day to machines, disks and dollars, with every line of the calculation.',
    topics: [{ path: BE, id: 'nu-05', title: 'Six Lines for Praça' }, { path: BE, id: 'sm-14', title: 'Dominant Input' }],
    height: [760, 1578], load: () => import('./estimator/Lab'),
  },
  {
    id: 'latency', area: 'system-design', title: 'Latency ladder',
    task: 'Build a request that stays under the 100 ms at which a person feels no delay.',
    about: 'Every wait from the nearest memory to another continent on one scale, and a request that you build from them.',
    topics: [{ path: LN, id: 'nu-06', title: 'Latency Table' }, { path: LN, id: 'rt-09', title: 'Serial vs Parallel Calls' }],
    height: [988, 1634], load: () => import('./latency/Lab'),
  },
  {
    id: 'slow-mail', area: 'system-design', title: 'Slow mail',
    task: 'Make the mail server so slow that nobody can buy anything, then save the shop.',
    about: 'A shop that waits for its mail server, and the same shop with an order book.',
    topics: [{ path: SA, id: 'sm-13', title: 'Full Pool' }, { path: SA, id: 'fb-15', title: 'Full Buffer' }],
    height: [468, 952], load: () => import('./slow-mail/Lab'),
  },
  {
    id: 'node', area: 'system-design', title: 'Lose a node',
    task: 'Find the smallest cluster that can lose one node without drowning the database.',
    about: 'The same copies on few large nodes or on many small ones, and the database behind them.',
    topics: [{ path: DC, id: 'dl-28', title: 'Node Loss & Database Load' }, { path: DC, id: 'cl-08', title: 'Hash Slots' }],
    height: [540, 862], load: () => import('./node/Lab'),
  },
  {
    id: 'lost-answer', area: 'apis-backend', title: 'Lose the answer',
    task: 'Make Ben pay twice for one cake. Then make that impossible, whenever the line goes dead.',
    about: 'One order by phone, seven moments at which it can break, and two books that don’t say the same.',
    topics: [{ path: ID, id: 'cr-23', title: 'Crash Points' }, { path: ID, id: 'co-05', title: 'Ambiguous Timeouts' }, { path: PO, id: 'sm-12', title: 'Lost Answer Timeline' }],
    height: [635, 1305], load: () => import('./lost-answer/Lab'),
  },
  {
    id: 'policy', area: 'cloud', title: 'Test a policy',
    task: 'A thief has copied the shop’s keys. Shut the thief out, and let the shop go on.',
    about: 'Eight sentences of permission that you turn on and off, and four callers who want the same file.',
    topics: [{ path: IAM, id: 'pe-15', title: 'One Read, Check by Check' }, { path: IAM, id: 'pe-18', title: 'Policy Evaluation Order' }],
    height: [1260, 2258], load: () => import('./policy/Lab'),
  },
  {
    id: 'packet', area: 'cloud', title: 'Follow a packet',
    task: 'The database answers, and nobody hears it. Repair the rules until both computers get through.',
    about: 'A gate that forgets everything, a door with a notebook, and a packet that has to pass both twice.',
    topics: [{ path: SG, id: 'pw-13', title: 'Missing Return Rule' }, { path: SG, id: 'na-08', title: 'Ephemeral Ports' }, { path: SG, id: 'rm-11', title: 'Connection Failure Symptoms' }],
    height: [824, 1244], load: () => import('./packet/Lab'),
  },
]
export const labById = (id: string) => LABS.find((l) => l.id === id)
export const labsAt = (path: string, topic: string) => LABS.filter((l) => l.topics[0].path === path && l.topics[0].id === topic)
