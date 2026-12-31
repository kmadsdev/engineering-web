// Every area of the site with all of its texts, in the order of the menus. Nothing else in the code knows how many there are, or which.
export interface AreaText {
  /** Folder in the archive and in the address. */
  slug: string
  code: string
  name: string
  /** The first sentence of the overview: what the reader will be able to do. */
  big: string
  /** What the area is about, for the start page. */
  line: string
  /** For search engines and shared links. */
  description: string
  /** The lab at the top of the overview. */
  hero: string
  /** The area that came last. The start page writes “New” next to its name. */
  fresh?: boolean
}

export const AREAS: readonly AreaText[] = [
  {
    slug: 'system-design', code: 'AD-07', name: 'System Design', hero: 'request-path',
    big: 'Say how many machines an app needs, where it breaks first, and what to do about it.',
    line: 'How to plan a system before you build it: numbers, trade-offs, caches, and complete designs.',
    description: 'System design from a scene in real life down to the bytes: estimates, trade-offs, caches and complete designs, with labs you can play with.',
  },
  {
    slug: 'apis-backend', code: 'ENG-14', name: 'Backend & APIs', hero: 'lost-answer',
    big: 'Build an API that charges once, says what went wrong, and still works for last year’s app.',
    line: 'How programs talk to each other: requests, answers, errors, money, and changes that break nobody.',
    description: 'Backend and APIs from a scene in real life down to the bytes: HTTP, contracts, payments that count once, limits and webhooks, with labs you can play with.',
  },
  {
    slug: 'distributed-systems', code: 'AD-08', name: 'Distributed Systems', hero: 'cut',
    big: 'Know what a machine may promise while it can’t hear the others, and prove that no order gets lost.',
    line: 'How several computers act as one: copies, votes, clocks, queues, and what happens when the line is cut.',
    description: 'Distributed systems from a scene in real life down to the bytes: copies, elections, clocks, locks and queues, with labs you can play with.',
  },
  {
    slug: 'cloud', code: 'NW-13', name: 'Cloud', hero: 'zones',
    big: 'Know what you rent, what it costs, and what still works when a building goes dark.',
    line: 'What is behind a rented server: buildings, private networks, permissions and the bill.',
    description: 'Cloud from a scene in real life down to the bytes: zones, private networks, permissions and the bill, with labs you can play with.',
  },
  {
    slug: 'networking', code: 'NW-11', name: 'Networking', hero: 'number',
    big: 'Follow one message from a finger on a phone to the other side of the world, and say where it waits.',
    line: 'How computers find each other and talk: names, addresses, packets, routes, and lines that are full.',
    description: 'Networking from a scene in real life down to the bytes: names, addresses, routes, packets and full lines, with labs you can play with.',
  },
  {
    slug: 'data-structures-algorithms', code: 'HP-04', name: 'Data Structures & Algorithms', hero: 'cake',
    big: 'Find one thing among a million with twenty looks, and say how long a program will take before you run it.',
    line: 'How programs find, sort and remember things, and why one way takes a second and another one years.',
    description: 'Data structures and algorithms from a scene in real life down to the bytes: searching, sorting, hash maps, trees and graphs, with labs you can play with.',
  },
  {
    slug: 'low-level-design', code: 'HP-05', name: 'Low-Level Design', hero: 'bank', fresh: true,
    big: 'Cut a program into parts that somebody else can change, and prove that it’s right when two things happen at once.',
    line: 'How the inside of one program is built: its parts, its states, and threads that share things.',
    description: 'Low-level design from a scene in real life down to the bytes: classes, patterns, state machines, locks and complete designs, with labs you can play with.',
  },
]
export const areaText = (slug: string) => AREAS.find((a) => a.slug === slug)!
/** The title of the start page. */
export const SITE_TITLE = 'Engineering Archive: learn how big systems work'
