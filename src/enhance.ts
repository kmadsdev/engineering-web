import { SWIPE } from './types'

/** A table that is wider than its frame says so in a line above it. Below, a reader of a long table would see it too late. All widths are read before anything is written. */
export function markWide(root: HTMLElement) {
  const word = innerWidth < 720 ? SWIPE : SWIPE.replace('Swipe', 'Scroll')
  const wide = [...root.querySelectorAll<HTMLElement>('.table-frame')].filter((t) => t.clientWidth).map((t) => [t, t.scrollWidth > t.clientWidth + 1] as const)
  for (const [t, yes] of wide) {
    if (yes) t.dataset.more = word; else delete t.dataset.more
    // The right edge has a shadow until the reader has reached the end
    t.onscroll = yes ? () => t.toggleAttribute('data-end', t.scrollLeft + t.clientWidth >= t.scrollWidth - 2) : null
    t.removeAttribute('data-end')
  }
}

// Buttons that stand inside the archive's texts: copy a program, open a drawing in full size.
export function enhance(e: MouseEvent) {
  const el = e.target as Element
  const copy = el.closest<HTMLButtonElement>('[data-copy]')
  if (copy) {
    const text = copy.closest('.code')!.querySelector('code')!.textContent!
    navigator.clipboard.writeText(text).then(() => { copy.textContent = 'Copied' }, () => { copy.textContent = "Didn't work" })
    setTimeout(() => { copy.textContent = 'Copy' }, 1600)
    return
  }
  const frame = el.closest('.fig')
  if (!frame || !(el.closest('.fig-open') || (el.tagName === 'IMG' && el.closest('.fig-frame')))) return
  const button = frame.querySelector<HTMLButtonElement>('.fig-open')!
  const img = [...frame.querySelectorAll('img')].find((i) => getComputedStyle(i).display !== 'none')!
  const photo = button.dataset.kind === 'photo'
  const box = document.createElement('dialog')
  box.className = 'full'
  box.setAttribute('aria-label', 'Picture in full size')
  const close = document.createElement('button')
  close.type = 'button'; close.className = 'button'; close.textContent = 'Close'
  close.onclick = () => box.close()
  const big = document.createElement('img')
  big.src = photo ? button.dataset.full! : img.src
  big.alt = img.alt
  big.width = Number(img.getAttribute('width')); big.height = Number(img.getAttribute('height'))
  const room = document.createElement('div')
  room.className = 'full-room'; room.tabIndex = 0
  room.append(big)
  box.append(close, room)
  box.onclick = (x) => { if (x.target === box) box.close() }
  box.onclose = () => { box.remove(); button.focus() }
  document.body.append(box)
  box.showModal()
}
