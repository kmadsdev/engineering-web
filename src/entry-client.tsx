import { hydrateRoot } from 'react-dom/client'
import { App } from './app'
import type { PageData } from './types'
import './styles/index.css'

const page = JSON.parse(document.getElementById('page-data')!.textContent!) as PageData
hydrateRoot(document.getElementById('app')!, <App initial={page} />)
