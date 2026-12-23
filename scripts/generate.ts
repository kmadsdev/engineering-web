// Writes src/generated/, which the type check and the tests need. `pnpm build` does the same.
import { loadContent, writeGenerated } from './lib/content.ts'
const { areas, pages, problems } = await loadContent()
writeGenerated(areas)
console.log(`${pages.length} pages. ${problems.length ? 'Problems:\n' + problems.join('\n') : 'No problems.'}`)
