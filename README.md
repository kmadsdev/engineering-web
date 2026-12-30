# Engineering Archive, the website

A study guide to how big systems work. It takes a reader from a scene in real life down to the bytes, with labs to play with. The texts come from the Engineering Archive. This repository turns them into a website of finished HTML files, which React takes over in the browser.

## Run it

You need Node 24.2 or later, pnpm, and Chrome for the browser test.

```bash
pnpm install
pnpm build     # content/ -> dist/, a few seconds
pnpm serve     # http://127.0.0.1:4173, with the same rules as GitHub Pages
```

There is no development server: `pnpm build` is fast enough to run after every change.

| Command | What it does |
|---|---|
| `pnpm sync` | copies the areas of `src/areas.ts` from the archive into `content/`, turns Mermaid diagrams into SVG and photos into WebP. `ARCHIVE_DIR` says where the archive is (default `../../..`). `CHROME_BIN` is the Chrome that draws the diagrams |
| `pnpm build` | writes `dist/`. `SITE_BASE=/folder` puts the site under a folder |
| `pnpm check` | types, unit tests, a build under a folder, the build, dead links in both, and the browser test |
| `pnpm browser labs` | one part of the browser test: `pages`, `reading`, `moving`, `search`, `table`, `motion`, `figures`, `quiz` or `labs` |

## A page was finished in the archive

```bash
pnpm sync && pnpm check
git add content && git commit
```

The new page, its place in the lists, its slow motion and its questions appear without a change in the code. If a number changes on which a lab is built, `pnpm test` fails and names it.

## Where things are

| Path | What |
|---|---|
| `content/` | copy of the archive. Don't edit it here |
| `scripts/lib/parse.ts` | reads the archive's Markdown |
| `scripts/lib/figures.ts` | makes the dark version of a drawing |
| `scripts/build.ts` | writes one HTML file per address |
| `src/` | the application. `frame.tsx` is the frame, `pages/` the pages, `motion.tsx` the player |
| `src/areas.ts` | the areas and all of their texts |
| `src/labs/<lab>/model.ts` | what a lab calculates, without any drawing |
| `src/labs/<lab>/Lab.tsx` | how it looks |
| `src/labs/registry.ts` | the list of labs and the topics where they stand |
| `docs/DECISIONS.md` | why it's built this way |
| `docs/ADD-AN-AREA.md` | the steps for the next area |

## Deploy

A push to `main` runs `.github/workflows/deploy.yml`: `pnpm check`, then the upload to GitHub Pages.

## License

[MIT](LICENSE) for the code, the texts, the drawings and the programs on the pages. The photos aren't covered: each has its own license, with its author and source in `content/photos.json` and below the photo on the site.
