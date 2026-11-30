// Page text can place a chart with a line like [[chart:s3-openness]], a page
// can show a named sub-heading and its paragraph as a box, and a page section
// such as "## A note on the data" can be folded under its heading.

import { plainHeading, withoutInternalId } from './pageText'

export type Part =
  | { kind: 'md'; text: string }
  | { kind: 'chart'; id: string }
  /** A sub-heading and the paragraph under it, shown as a box. `depth` is the heading's "#" count. */
  | { kind: 'box'; title: string; depth: number; text: string }
  /** A page section folded under its heading (lib/pages.ts FOLDED_SECTION), with its own parts. */
  | { kind: 'fold'; title: string; depth: number; parts: Part[] }

const SECTION_HEADING = /^(#{1,2})\s+(.+?)\s*#*\s*$/

/**
 * A "## " section whose heading `isFolded` accepts ("A note on the data")
 * becomes a fold: the heading shows on the fold's line and the section's
 * text, boxes and charts go inside. The section runs to the next "# " or
 * "## " heading. `inner` splits the text of each part further (placed charts
 * and boxes). Text outside folds comes back exactly as `inner` splits it.
 */
export function splitFolds(text: string, isFolded: (title: string) => boolean, inner: (md: string) => Part[]): Part[] {
  const lines = text.split('\n')
  const out: Part[] = []
  let start = 0
  let fold: { title: string; depth: number } | null = null
  let fence = false
  const close = (end: number) => {
    const chunk = lines.slice(start, end).join('\n')
    const parts = chunk.trim() ? inner(chunk) : []
    if (fold) out.push({ kind: 'fold', title: fold.title, depth: fold.depth, parts })
    else out.push(...parts)
  }
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*(```|~~~)/.test(lines[i])) fence = !fence
    if (fence) continue
    const m = SECTION_HEADING.exec(lines[i])
    if (!m) continue
    const title = withoutInternalId(plainHeading(m[2]))
    const folded = m[1].length === 2 && isFolded(title)
    // Outside a fold, a heading that is not folded is ordinary text.
    if (!fold && !folded) continue
    close(i)
    // A folded heading is drawn on the fold's line, so its own line is left out of the text.
    fold = folded ? { title, depth: m[1].length } : null
    start = folded ? i + 1 : i
  }
  close(lines.length)
  return out
}

/** Every chart id placed in the parts, folds included, in order. */
export function chartIdsIn(parts: Part[]): string[] {
  return parts.flatMap((p) => (p.kind === 'chart' ? [p.id] : p.kind === 'fold' ? chartIdsIn(p.parts) : []))
}

const EMBED = /^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$/gm

/**
 * Splits page text at lines like [[chart:s3-openness]], so a writer can place
 * a chart inside the text. Charts not placed this way go after the text.
 */
export function splitEmbeds(text: string): Part[] {
  const parts: Part[] = []
  let last = 0
  for (const m of text.matchAll(EMBED)) {
    const start = m.index ?? 0
    const before = text.slice(last, start)
    if (before.trim()) parts.push({ kind: 'md', text: before })
    parts.push({ kind: 'chart', id: m[1] })
    last = start + m[0].length
  }
  const rest = text.slice(last)
  if (rest.trim()) parts.push({ kind: 'md', text: rest })
  return parts
}

const SUBHEADING = /^(#{3,6})\s+(.+?)\s*#*\s*$/
const norm = (s: string) => s.toLowerCase().replace(/\s+/g, ' ').trim()

/**
 * A sub-heading ("### The sources disagree") whose text is listed in the
 * block's `boxes` (lib/pages.ts) becomes a box holding that heading and the
 * paragraph right under it. The text after that paragraph carries on as
 * normal page text. A listed heading with no paragraph under it stays a
 * normal heading.
 */
export function splitBoxes(parts: Part[], titles: string[] | undefined): Part[] {
  if (!titles?.length) return parts
  const wanted = new Set(titles.map(norm))
  return parts.flatMap((p) => (p.kind === 'md' ? splitBoxText(p.text, wanted) : [p]))
}

function splitBoxText(text: string, wanted: Set<string>): Part[] {
  const lines = text.split('\n')
  const out: Part[] = []
  let start = 0
  let fence = false
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*(```|~~~)/.test(lines[i])) fence = !fence
    if (fence) continue
    const m = SUBHEADING.exec(lines[i])
    if (!m) continue
    const title = withoutInternalId(plainHeading(m[2]))
    if (!wanted.has(norm(title))) continue
    let first = i + 1
    while (first < lines.length && lines[first].trim() === '') first++
    let end = first
    while (end < lines.length && lines[end].trim() !== '' && !/^#{1,6}\s/.test(lines[end])) end++
    if (end === first) continue
    const before = lines.slice(start, i).join('\n')
    if (before.trim()) out.push({ kind: 'md', text: before })
    out.push({ kind: 'box', title, depth: m[1].length, text: lines.slice(first, end).join('\n') })
    start = end
    i = end - 1
  }
  const rest = lines.slice(start).join('\n')
  if (rest.trim()) out.push({ kind: 'md', text: rest })
  return out
}
