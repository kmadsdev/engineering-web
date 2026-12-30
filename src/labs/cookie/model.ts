// "Cookies": which requests carry the login number 8131, by the rules of TR-09 to TR-11 and the browsers of DF-21 and DF-23.
export type SameSite = 'missing' | 'Strict' | 'Lax' | 'None'
export type Browser = 'Chrome' | 'Firefox' | 'Safari'
export interface Tag { domain: boolean; path: '/' | '/orders'; secure: boolean; httpOnly: boolean; sameSite: SameSite }
export const FIRST: Tag = { domain: true, path: '/', secure: false, httpOnly: false, sameSite: 'missing' }
export interface Req { id: 'own' | 'link' | 'form' | 'picture' | 'wifi' | 'shop' | 'script'; who: string; does: string; address: string; from: 'own' | 'other'; opens: boolean; get: boolean; wanted: boolean }
const HOST = 'dash.orchard.example'
export const REQUESTS: Req[] = [
  { id: 'own', who: 'Sami', does: 'opens his orders', address: `GET https://${HOST}/orders`, from: 'own', opens: true, get: true, wanted: true },
  { id: 'link', who: 'A colleague', does: 'sends him a link by web mail, and he clicks it', address: `GET https://${HOST}/orders/7`, from: 'other', opens: true, get: true, wanted: true },
  { id: 'form', who: 'A strange page', does: 'sends a hidden form that orders balloons', address: `POST https://${HOST}/orders`, from: 'other', opens: true, get: false, wanted: false },
  { id: 'picture', who: 'A strange page', does: 'loads a picture from the dashboard', address: `GET https://${HOST}/logo.png`, from: 'other', opens: false, get: true, wanted: false },
  { id: 'wifi', who: 'Somebody in the café', does: 'listens while Sami opens an address without encryption', address: `GET http://${HOST}/orders`, from: 'own', opens: true, get: true, wanted: false },
  { id: 'shop', who: 'A merchant’s shop', does: 'gets a visit from Sami', address: 'GET https://candles.orchard.example/orders', from: 'own', opens: true, get: true, wanted: false },
  { id: 'script', who: 'A hostile script', does: 'has got into the dashboard and asks for the cookies', address: 'document.cookie', from: 'own', opens: false, get: true, wanted: false },
]
export interface Answer { carries: boolean; why: string }

/** The browser doesn't store such a cookie at all. */
export const refused = (t: Tag, b: Browser) => t.sameSite === 'None' && !t.secure && b !== 'Safari'
/** `Path=/orders` fits /orders and /orders/7, but not /ordersheet. */
export const pathFits = (path: string, at: string) => path === '/' || at === path || at.startsWith(path + '/')
export const hostFits = (t: Tag, host: string) => host === HOST || (t.domain && host.endsWith('.orchard.example'))

export function carries(r: Req, t: Tag, b: Browser): Answer {
  const no = (why: string) => ({ carries: false, why }), yes = (why: string) => ({ carries: true, why })
  if (refused(t, b)) return no(`${b} refuses None without Secure. Nobody has a tag, not even Sami.`)
  if (r.id === 'script') return t.httpOnly ? no('HttpOnly: the browser doesn’t tell scripts about it.') : yes('Without HttpOnly, every script in the page can read it.')
  const url = new URL(r.address.split(' ')[1])
  if (!hostFits(t, url.hostname)) return no('Without Domain it stays with the host that set it.')
  if (!pathFits(t.path, url.pathname)) return no('The address is outside of the path.')
  if (t.secure && url.protocol === 'http:') return no('Secure: never on an address that begins with http://.')
  if (r.from === 'other') {
    const rule = t.sameSite === 'missing' ? (b === 'Chrome' ? 'Lax' : 'None') : t.sameSite
    const by = t.sameSite === 'missing' ? (b === 'Chrome' ? 'SameSite is missing, and Chrome takes it as Lax.' : `SameSite is missing, and ${b} lets it pass.`) : ''
    if (rule === 'Strict') return no('Strict: never, if another site sends you.')
    if (rule === 'Lax' && !(r.opens && r.get)) return no(by || 'Lax: only if you go there to look.')
    if (rule === 'Lax') return yes(by || 'Lax: a link that opens a page may carry it.')
    if (!r.opens && b !== 'Chrome') return no(b === 'Safari' ? 'Safari blocks cookies inside of other sites.' : 'Firefox keeps another jar for each site that you visit.')
    return yes(by || 'None: always.')
  }
  if (r.id === 'shop') return yes('With Domain, every host below orchard.example gets it.')
  if (r.id === 'wifi') return yes('Without Secure it travels in the open, and anybody on the way can read it.')
  return yes('It’s the same site.')
}
export const right = (r: Req, t: Tag, b: Browser) => carries(r, t, b).carries === r.wanted
export const BROWSERS: Browser[] = ['Chrome', 'Firefox', 'Safari']
export const wrongIn = (t: Tag, b: Browser) => REQUESTS.filter((r) => !right(r, t, b))
export function header(t: Tag): string {
  return ['Set-Cookie: session=8131', t.domain && 'Domain=orchard.example', `Path=${t.path}`, t.secure && 'Secure', t.httpOnly && 'HttpOnly', t.sameSite !== 'missing' && `SameSite=${t.sameSite}`].filter(Boolean).join('; ')
}
