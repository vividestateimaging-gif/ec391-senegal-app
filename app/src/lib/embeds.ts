// Page text can place a chart with a line like [[chart:s3-openness]].

export type Part = { kind: 'md'; text: string } | { kind: 'chart'; id: string }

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
