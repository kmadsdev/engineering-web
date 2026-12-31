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
const TB = 'subjects/apis-backend/rate-limiting/token-bucket'
const PG = 'subjects/apis-backend/contract-design/pagination'
const WF = 'subjects/apis-backend/binary-contracts/field-numbers-the-wire-format'
const CK = 'subjects/apis-backend/http-messages/cookies'
const CP = 'subjects/distributed-systems/fundamental-limits/cap-theorem'
const RA = 'subjects/distributed-systems/consensus/raft'
const LK = 'subjects/distributed-systems/coordination-services/distributed-locks-fencing-tokens'
const LS = 'subjects/distributed-systems/coordination-services/leases'
const QU = 'subjects/distributed-systems/replication-mechanics/quorums'
const DN = 'subjects/networking/dns/dns-resolution'
const HL = 'subjects/networking/tcp/head-of-line-blocking'
const CC = 'subjects/networking/tcp/congestion-control'
const BW = 'subjects/networking/network-models/bandwidth-latency-jitter-packet-loss'
const RT = 'subjects/networking/routing/routing-tables'
const BG = 'subjects/networking/routing/bgp-autonomous-systems'
const SU = 'subjects/networking/ip-addressing/subnetting-cidr'
const BS = 'subjects/data-structures-algorithms/algorithm-paradigms/binary-search'
const BF = 'subjects/data-structures-algorithms/graph-algorithms/breadth-first-search'
const DF = 'subjects/data-structures-algorithms/graph-algorithms/depth-first-search'
const HM = 'subjects/data-structures-algorithms/hash-based-structures/hash-maps-sets'
const QS = 'subjects/data-structures-algorithms/sorting-selection/quicksort-quickselect'
const DP = 'subjects/data-structures-algorithms/algorithm-paradigms/dynamic-programming'
const RC = 'subjects/low-level-design/concurrency-basics/race-conditions-critical-sections'
const DR = 'subjects/low-level-design/structural-patterns/decorator'
const LR = 'subjects/low-level-design/medium-problems/design-an-lru-cache'
const SD = 'subjects/low-level-design/uml-diagrams/state-machine-diagrams'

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
    id: 'jar', area: 'apis-backend', title: 'Fill the jar',
    task: 'Empty the jar and wait for a token. Then let two friends ride with a single one, and find the rule that ends it.',
    about: 'A jar of tokens decides who may ride and who may ask a server. Then two people share its lid.',
    topics: [{ path: TB, id: 'al-05', title: 'Rate & Burst' }, { path: TB, id: 'sm-16', title: 'Burst of 350 in Slow Motion' }, { path: TB, id: 'al-07', title: '429 & Retry-After' }, { path: TB, id: 'ra-17', title: 'Check-Then-Act Race' }],
    height: [1045, 1790], load: () => import('./jar/Lab'),
  },
  {
    id: 'pages', area: 'apis-backend', title: 'Turn the page',
    task: 'Get one card into two pictures, and miss one that hung there all the time. Then repair Ida’s rule.',
    about: 'A long list is copied ten at a time, while somebody adds to it and takes away from it.',
    topics: [{ path: PG, id: 'sm-13', title: 'Four Pages in Slow Motion' }, { path: PG, id: 'ps-05', title: 'Offset Pagination' }, { path: PG, id: 'ps-06', title: 'Keyset Pagination' }],
    height: [552, 750], load: () => import('./pages/Lab'),
  },
  {
    id: 'telegram', area: 'apis-backend', title: 'Take a message apart',
    task: 'Make the warehouse read a wrong value without any error. Then order the fertilizer so that nothing breaks.',
    about: 'An order in a dozen bytes, and two programs that don’t have the same card.',
    topics: [{ path: WF, id: 'bd-14', title: 'Annotated Message Dump' }, { path: WF, id: 'ev-10', title: 'Schema Changes' }, { path: WF, id: 'ev-11', title: 'Reserved Numbers' }],
    height: [889, 1023], load: () => import('./telegram/Lab'),
  },
  {
    id: 'cookie', area: 'apis-backend', title: 'Who gets the cookie?',
    task: 'Let Sami and his colleague’s link through, and give the number to nobody else. In every browser.',
    about: 'Five rules on the back of a login number, six requests and one script that want to see it.',
    topics: [{ path: CK, id: 'tr-11', title: 'SameSite' }, { path: CK, id: 'tr-09', title: 'Domain & Path' }, { path: CK, id: 'tr-10', title: 'Secure & HttpOnly' }, { path: CK, id: 'df-21', title: 'Lax by Default' }, { path: CK, id: 'df-23', title: 'Third-Party Cookies' }],
    height: [1168, 2091], load: () => import('./cookie/Lab'),
  },
  {
    id: 'cut', area: 'distributed-systems', title: 'Cut the line',
    task: 'Promise one seat to two people. Then prevent it, and see who is sent away.',
    about: 'Two offices sell the seats of one ferry, and a storm tears the line between them.',
    topics: [{ path: CP, id: 'id-02', title: 'Forty-Two Tickets' }, { path: CP, id: 'cu-13', title: '43 Seconds, Copy by Copy' }, { path: CP, id: 'pr-11', title: 'Gilbert-Lynch Proof' }],
    height: [600, 1000], load: () => import('./cut/Lab'),
  },
  {
    id: 'leader', area: 'distributed-systems', title: 'Choose a leader',
    task: 'Get two machines that both believe they lead. Then lose an order, and try to lose a confirmed one.',
    about: 'Five machines, one list of orders, and every message in your hands.',
    topics: [{ path: RA, id: 'fl-08', title: 'Leader Election' }, { path: RA, id: 'sl-12', title: 'Leader Cut Off Mid-Entry' }, { path: RA, id: 'me-14', title: 'RequestVote & Up-to-Date Check' }, { path: RA, id: 'sp-22', title: 'Leader Completeness' }],
    height: [950, 1370], load: () => import('./leader/Lab'),
  },
  {
    id: 'late', area: 'distributed-systems', title: 'The late writer',
    task: 'Let a sleeping program destroy a file. Try to prevent it with a longer lock, then with a number.',
    about: 'A lock that runs out, and a program that stands still and doesn’t know it.',
    topics: [{ path: LK, id: 'lw-12', title: 'Late Write in Slow Motion' }, { path: LK, id: 'fe-08', title: 'Fencing Tokens' }, { path: LK, id: 'lw-14', title: 'Pause Length vs Lease' }, { path: LS, id: 'lt-15', title: 'Holder Pauses' }],
    height: [690, 1220], load: () => import('./late/Lab'),
  },
  {
    id: 'quorum', area: 'distributed-systems', title: 'How many have to answer?',
    task: 'Read an old note although it was changed. Make that impossible, then see what it costs.',
    about: 'Copies on three to six machines, and every group of them that a reader can ask.',
    topics: [{ path: QU, id: 'ov-06', title: 'R + W > N' }, { path: QU, id: 'sz-09', title: 'Choosing R and W' }, { path: QU, id: 'sz-10', title: 'Availability & Odd Groups' }, { path: QU, id: 'li-16', title: 'Half-Done Writes' }],
    height: [650, 1040], load: () => import('./quorum/Lab'),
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
  {
    id: 'number', area: 'networking', title: 'Ask your way to a number',
    task: 'Find somebody you’ve never heard of with one telephone number. Then see what happens when he moves.',
    about: 'A night porter, three offices that each know a little, and a notebook that’s sometimes wrong.',
    topics: [{ path: DN, id: 'id-02', title: 'The Notebook' }, { path: DN, id: 'id-01', title: 'A Night Porter’s Telephone' }, { path: DN, id: 'ca-11', title: 'TTL & Cache Hit Rate' }, { path: DN, id: 'wa-14', title: 'Iterative Resolution' }],
    height: [460, 830], load: () => import('./number/Lab'),
  },
  {
    id: 'lost-car', area: 'networking', title: 'One car is missing',
    task: 'Lose one packet out of 420 and make six pictures wait. Then find out who really had to.',
    about: 'A page with six pictures, one lost packet, and three ways to stand in line.',
    topics: [{ path: HL, id: 'sm-08', title: 'One Loss, Three Designs' }, { path: HL, id: 'id-01', title: 'The Driver of Car 4' }, { path: HL, id: 'id-02', title: 'Six Lanes, or No Lanes' }],
    height: [760, 1200], load: () => import('./lost-car/Lab'),
  },
  {
    id: 'stone', area: 'networking', title: 'Keep the stone busy',
    task: 'Find the number of baskets that keeps the stone busy and lets nobody wait. Then see how two people find it who can’t look.',
    about: 'A millstone behind a wall, a chute that fills, and a bell that rings late.',
    topics: [{ path: CC, id: 'id-02', title: 'Two at One Chute' }, { path: CC, id: 'id-01', title: 'The Bell Behind the Wall' }, { path: CC, id: 'sm-11', title: 'First Second in Slow Motion' }, { path: BW, id: 'dl-06', title: 'Bufferbloat' }, { path: BW, id: 'ca-08', title: 'Bandwidth-Delay Product' }],
    height: [830, 1330], load: () => import('./stone/Lab'),
  },
  {
    id: 'longest', area: 'networking', title: 'Which label wins?',
    task: 'Sort six letters by their lamps, take one out of the big sack, and see how a stranger takes some of yours.',
    about: 'Addresses as rows of lamps, labels of different length, and one rule that every router follows.',
    topics: [{ path: RT, id: 'rt-05', title: 'Longest Prefix Match' }, { path: RT, id: 'id-01', title: 'Sorting Wall on the Night Train' }, { path: SU, id: 'pl-05', title: 'Prefix Length & Subnet Masks' }, { path: BG, id: 'rc-29', title: 'YouTube & Pakistan Telecom, February 24, 2008' }],
    height: [600, 760], load: () => import('./longest/Lab'),
  },
  {
    id: 'cake', area: 'data-structures-algorithms', title: 'Who took the cake?',
    task: 'Find one picture among 480 with nine looks. Then repair a rule that never ends, and see when the search lies.',
    about: 'A shop window, a camera that takes a picture every minute, and a cake that’s gone in the morning.',
    topics: [{ path: BS, id: 'id-01', title: 'Who Took the Cake?' }, { path: BS, id: 'id-02', title: 'Two Fingers & a Promise' }, { path: BS, id: 'id-03', title: 'The Repaired Rose' }, { path: BS, id: 'lo-14', title: 'Endless Loops & Loop Forms' }, { path: BS, id: 'lo-16', title: 'More Than One Change' }],
    height: [640, 1067], load: () => import('./cake/Lab'),
  },
  {
    id: 'school', area: 'data-structures-algorithms', title: 'School is closed',
    task: 'Tell ten families with the shortest chains of calls. Then make one chain too long, and find the rule that saves the most calls.',
    about: 'It has snowed all night, and every family calls its friends. You decide who’s next.',
    topics: [{ path: BF, id: 'id-01', title: 'School Is Closed' }, { path: BF, id: 'lo-06', title: 'Parents & Paths' }, { path: BF, id: 'id-03', title: 'Sibel Asks Instead' }, { path: DF, id: 'id-01', title: 'A Cave with Circles' }],
    height: [788, 1130], load: () => import('./school/Lab'),
  },
  {
    id: 'coat', area: 'data-structures-algorithms', title: 'Whose coat is it?',
    task: 'Hang up five coats without a list. Then lose one that’s still there, and find out what was missing.',
    about: 'A cloakroom without tickets, three guests who want the same hook, and a red clip.',
    topics: [{ path: HM, id: 'id-01', title: 'Theatre Cloakroom' }, { path: HM, id: 'id-02', title: 'Two Guests, One Hook' }, { path: HM, id: 'mo-05', title: 'Insert, Lookup & Delete' }, { path: HM, id: 'mo-06', title: 'Load Factor & Growth' }],
    height: [607, 947], load: () => import('./coat/Lab'),
  },
  {
    id: 'kids', area: 'data-structures-algorithms', title: 'Pick a child',
    task: 'Sort eight children with few looks. Then find the row that ruins a good rule, and the habit that nobody can ruin.',
    about: 'Sports day without a ruler: one child is the measure, the shorter ones go left, the others right.',
    topics: [{ path: QS, id: 'id-01', title: 'The First in Line' }, { path: QS, id: 'id-02', title: 'Two Helpers, One Field' }, { path: QS, id: 'id-03', title: 'Monday, Shortest First' }, { path: QS, id: 'id-04', title: 'Medals and the Ten Tallest' }],
    height: [669, 918], load: () => import('./kids/Lab'),
  },
  {
    id: 'coins', area: 'data-structures-algorithms', title: 'Coins of 1, 4 and 6',
    task: 'Give 8 back with two coins, and fill a strip that knows every answer. Then find out what it forgot at noon.',
    about: 'A market stall, a strip of paper on the counter, and a till with a single 4.',
    topics: [{ path: DP, id: 'id-01', title: 'Eight in Change' }, { path: DP, id: 'id-02', title: 'The Strip on the Counter' }, { path: DP, id: 'id-03', title: 'Reading Backwards' }, { path: DP, id: 'id-04', title: 'The Last Coin of 4' }],
    height: [506, 727], load: () => import('./coins/Lab'),
  },
  {
    id: 'bank', area: 'low-level-design', title: 'Break the bank',
    task: 'Get 160 out of an account with 100, only by choosing who calls next. Then find the rules that nobody can break.',
    about: 'Two counters, one card, and a man with one telephone. Everybody tells the truth, and the bank still pays twice.',
    topics: [{ path: RC, id: 'id-01', title: 'Two Surprises, One Account' }, { path: RC, id: 'id-02', title: 'Look Again, One Sentence, Stay on the Line' }, { path: RC, id: 'sm-14', title: 'The Number of Orders' }, { path: RC, id: 'by-23', title: 'Break It: One Teller Keeps the Old Way' }],
    height: [810, 1140], load: () => import('./bank/Lab'),
  },
  {
    id: 'layers', area: 'low-level-design', title: 'Fatou’s page, please',
    task: 'Put five layers in an order that keeps every promise. First, show a mother somebody else’s child.',
    about: 'A kindergarten’s app, five layers that each do their job, and 120 ways to stack them.',
    topics: [{ path: DR, id: 'id-03', title: 'From Clothes to Layers' }, { path: DR, id: 'lo-08', title: 'Retry & Timeout Order' }, { path: DR, id: 'lo-09', title: 'Cache & Login Order' }, { path: DR, id: 'lo-10', title: 'Where to Count' }, { path: DR, id: 'ao-14', title: 'All 120 Orders' }],
    height: [871, 1490], load: () => import('./layers/Lab'),
  },
  {
    id: 'dancers', area: 'low-level-design', title: 'Who has to go?',
    task: 'Choose who leaves the line when somebody new comes in. Then move one child to the front, and lose nobody.',
    about: 'A birthday party with room for four dancers, an aunt with a simple rule, and six hands that have to change.',
    topics: [{ path: LR, id: 'id-01', title: 'Cyprian’s Line' }, { path: LR, id: 'id-02', title: 'Board on the Wall' }, { path: LR, id: 'ma-07', title: 'Six Pointers' }, { path: LR, id: 'sm-16', title: 'Order of the Writes' }],
    height: [563, 800], load: () => import('./dancers/Lab'),
  },
  {
    id: 'desk', area: 'low-level-design', title: 'Buttons that do nothing',
    task: 'Decide which of 25 buttons work on the desk of a roller coaster. Let something go wrong first, and then make it safe.',
    about: 'Five buttons, five places for the train, and a card on which most things are missing on purpose.',
    topics: [{ path: SD, id: 'id-01', title: 'Buttons That Do Nothing' }, { path: SD, id: 'id-02', title: 'Four Lamps' }, { path: SD, id: 'id-03', title: 'A Raised Finger' }, { path: SD, id: 'sm-07', title: 'Flags or States' }],
    height: [673, 802], load: () => import('./desk/Lab'),
  },
]
export const labById = (id: string) => LABS.find((l) => l.id === id)
export const labsAt = (path: string, topic: string) => LABS.filter((l) => l.topics[0].path === path && l.topics[0].id === topic)
