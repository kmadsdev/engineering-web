// The archive's drawings are made for a white card. This turns their colors into a dark version.

const CARD = [22, 29, 38] // color-background-container-content, dark
const rgb = (hex: string) => {
  const h = hex.length === 4 ? [...hex.slice(1)].map((c) => c + c).join('') : hex.slice(1)
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16))
}
const hex = (c: number[]) => '#' + c.map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('')
const mix = (a: number[], b: number[], t: number) => a.map((v, i) => v + (b[i] - v) * t)

/** A color of a drawing on white -> the color that plays the same part on the dark card. */
export function darkColor(color: string): string {
  const c = rgb(color)
  const max = Math.max(...c), min = Math.min(...c)
  const chroma = (max - min) / 255
  const light = (max + min) / 2 / 255
  if (chroma < 0.09) {
    // Gray: white becomes the card, black becomes nearly white. Lines in between stay visible.
    if (light > 0.99) return hex(CARD)
    return hex(mix(CARD, [235, 235, 240], Math.min(1, Math.pow(1 - light, 0.62) * 1.02)))
  }
  if (light > 0.72) {
    // A tint: the full color, thinned with white. Thin the same color with the card instead.
    const strength = 1 - min / 255
    const full = c.map((v) => 255 - (255 - v) / strength)
    return hex(mix(CARD, full, 0.1 + strength * 0.55))
  }
  // A strong color: only dark ones have to become lighter to be read on the card.
  const lum = (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255
  return hex(mix(c, [255, 255, 255], lum < 0.45 ? 0.62 * (0.62 - lum) + 0.06 : 0))
}

/** White text stays white: it stands on a colored box and not on the card. */
export function darkSvg(svg: string): string {
  return svg
    .replace(/<text\b[^>]*>/g, (tag) => tag.replace(/fill="(#fff|#ffffff|white)"/i, 'fill="KEEPWHITE"'))
    .replace(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g, (m, at: number, all: string) => (all[at - 1] === '&' ? m : darkColor(m)))
    .replace(/(fill|stroke)="(white|black)"/g, (_, a: string, c: string) => `${a}="${darkColor(c === 'white' ? '#ffffff' : '#000000')}"`)
    .replaceAll('KEEPWHITE', '#ffffff')
}

/** Mermaid's settings with the colors of the console. SVG text instead of HTML, because the diagrams are shown as images. */
export function mermaidTheme(mode: 'light' | 'dark') {
  const l = mode === 'light'
  const text = l ? '#0f141a' : '#dedee3', line = l ? '#656871' : '#a4a4ad', card = l ? '#ffffff' : '#161d26'
  const box = l ? '#f0fbff' : '#001129', edge = l ? '#006ce0' : '#42b4ff', soft = l ? '#f6f6f9' : '#232b37'
  return {
    startOnLoad: false, theme: 'base', securityLevel: 'strict', htmlLabels: false,
    flowchart: { htmlLabels: false, useMaxWidth: false }, sequence: { useMaxWidth: false }, state: { useMaxWidth: false }, er: { useMaxWidth: false },
    fontFamily: 'Arial, Helvetica, sans-serif',
    themeVariables: {
      darkMode: !l, background: card, fontFamily: 'Arial, Helvetica, sans-serif', fontSize: '15px',
      primaryColor: box, primaryBorderColor: edge, primaryTextColor: text, secondaryColor: soft, tertiaryColor: soft,
      lineColor: line, textColor: text, mainBkg: box, nodeBorder: edge, clusterBkg: soft, clusterBorder: line,
      edgeLabelBackground: card, actorBkg: box, actorBorder: edge, actorTextColor: text, actorLineColor: line,
      signalColor: text, signalTextColor: text, labelBoxBkgColor: soft, labelBoxBorderColor: line, labelTextColor: text, loopTextColor: text,
      noteBkgColor: l ? '#fffef0' : '#191100', noteBorderColor: l ? '#855900' : '#fbd332', noteTextColor: text,
      activationBkgColor: soft, activationBorderColor: line, sequenceNumberColor: l ? '#ffffff' : '#0f141a',
      attributeBackgroundColorOdd: card, attributeBackgroundColorEven: soft,
    },
  }
}

export const svgSize = (svg: string): [number, number] => {
  const m = /<svg[^>]*viewBox="([^"]+)"/.exec(svg)
  const v = m ? m[1].trim().split(/[\s,]+/).map(Number) : [0, 0, 860, 480]
  return [Math.ceil(v[2]), Math.ceil(v[3])]
}

/** The smallest width at which every text of a drawing is still 10 px high. A phone doesn't show it smaller, it scrolls. */
export function readableWidth(svg: string): number {
  const sizes = [...svg.matchAll(/font-size[=:]\s*"?([\d.]+)/g)].map((m) => Number(m[1]))
  const [w] = svgSize(svg)
  return sizes.length ? Math.min(w, Math.ceil((w * 10) / Math.min(...sizes))) : 0
}
