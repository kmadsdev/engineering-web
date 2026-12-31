# Add an area

For the next area of the archive. Every area since Backend & APIs was added this way.

## By hand

1. **Texts**: one entry in `src/areas.ts`, at its place in the order: System Design, Backend & APIs, Distributed Systems, Cloud, Networking, Data Structures & Algorithms, Low-Level Design, Data Storage, Reliability & Performance, AI Engineering. `slug` is the folder in the archive, `code` its code. `big` says what the reader will be able to do. `line` and `description` say what it's about. Move `fresh: true` to the new entry, so that the start page and the menus write "New" next to it.
2. **The lab at the top** (`hero`): the one that somebody without knowledge understands in five seconds. The overview needs it, so build this lab first.
3. **More labs**: `src/labs/<id>/model.ts` calculates, `Lab.tsx` draws, one entry in `src/labs/registry.ts`. The first topic of the entry is where the lab stands on its page. Names, people and numbers come from the pages.
4. **Tests of a lab**: its numbers against the page in `tests/labs.test.ts`, its way to the solution under `labs` in `scripts/browser.ts`.
5. **Decisions**: what somebody could ask about goes into `docs/DECISIONS.md`.

## Commands

```bash
ARCHIVE_DIR=/path/to/archive pnpm sync   # prints files of an unknown kind
pnpm generate                            # prints what the parser can't read
pnpm build && pnpm browser room          # prints the real height of each new lab, for the registry
pnpm check                               # needs CHROME_BIN
```

- A file of an unknown kind: add its ending to `PROGRAMS` in `scripts/sync.ts`. A language without colors: add it to `LANGS` in `scripts/lib/highlight.ts`.
- Something that the parser can't read: repair `scripts/lib/parse.ts` and add a test. Never change `content/`.
- A lab with more than two steps shows them with `Goals` from `src/labs/kit.tsx`.
- A lab whose parts can be done in any order uses `usePart` and `useParts` from the kit: tabs, ticks, and the keyboard's place when a button disappears.
- A lab with rules of its own (an election, a protocol) also gets random runs, as in `tests/leader.test.ts`.
- A lab that runs a program of the page is written again line by line, and a test compares it with the output that the page prints.
- Class names in `labs.css` must not repeat those of `frame.css` and `page.css`.

## Comes by itself

- The menu, the start page, the overview with its chapters, map and table, the search, the About page and the sitemap.
- All subject pages, their dark drawings, diagrams, photos with credits, slow motions and programs.
- Links from other areas that said "not on the site yet".
- "Check yourself", if a page has a table that starts with "People say" or "People think".

## Look at it

Each finished page at 1,440 and 390 px, light and dark, every level. Compare the number of questions, drawings and slow motions with the page in the archive. A page with fewer of them than the archive has a form that the parser takes for something else: a slow motion shown as a picture, or a table of mistakes with another heading.

## The search

`search/pages.json` holds the names of all pages, 41 KB compressed with seven areas. `search/<area>.json` holds the topics of one area, 31 to 91 KB. The search loads the names first, then the topics of the open area, then all others (decision 111). A new area adds about 5 to 9 KB to the first file and only makes the last step longer.
