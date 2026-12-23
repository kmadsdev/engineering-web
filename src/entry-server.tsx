import { renderToString } from 'react-dom/server'
import { App } from './app'
import type { PageData } from './types'
export { LABS } from './labs/registry'
export { rawBlocks } from './router'

/** React knows only `hidden`. With `until-found` the browser's own search looks into the closed levels too. */
export const render = (page: PageData) => renderToString(<App initial={page} />).replaceAll('data-closed=""', 'data-closed="" hidden="until-found"')
