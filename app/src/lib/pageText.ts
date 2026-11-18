// Reads the structure of a page text file (content/<name>.md): its title,
// its body and its "## " headings. The page template shows the title as the
// page's h1 (so the title is not printed twice), the "## " headings become
// h2 sections, and the "On this page" list links to them.

export interface PageHeading {
  id: string
  text: string
}

export interface ParsedPageText {
  /** The leading "# " heading without its section number ("9. ..." becomes "..."), or null. */
  title: string | null
  /** The text without the title line. */
  body: string
  /** The "## " headings of the body, outside code blocks, in order. */
  headings: PageHeading[]
}

/** Inline Markdown removed: links keep their text, emphasis and code marks go. */
export function plainHeading(md: string): string {
  return md
    .replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`]+/g, '')
    .replace(/\s+/g, ' ')
    .trim()
}

/** Anchor id for a heading. Kept short and stable: lowercase words joined by "-". */
export function slugify(text: string): string {
  const slug = text
    .toLowerCase()
    .normalize('NFKD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
  if (slug.length <= 60) return slug || 'section'
  const cut = slug.slice(0, 60)
  return cut.slice(0, cut.lastIndexOf('-') > 20 ? cut.lastIndexOf('-') : 60)
}

const TITLE = /^#\s+(.+?)\s*#*\s*$/
const H2 = /^##\s+(.+?)\s*#*\s*$/

export function parsePageText(raw: string): ParsedPageText {
  const lines = raw.replace(/\r\n?/g, '\n').split('\n')
  let title: string | null = null
  const first = lines.findIndex((l) => l.trim() !== '')
  if (first >= 0) {
    const m = TITLE.exec(lines[first].trim())
    if (m) {
      title = plainHeading(m[1]).replace(/^\d+\.?\s+(?=\S)/, '')
      lines.splice(first, 1)
    }
  }
  const headings: PageHeading[] = []
  let fence = false
  for (const line of lines) {
    if (/^\s*(```|~~~)/.test(line)) fence = !fence
    if (fence) continue
    const m = H2.exec(line)
    if (m) {
      const text = plainHeading(m[1])
      headings.push({ id: slugify(text), text })
    }
  }
  return { title, body: lines.join('\n'), headings }
}

/**
 * Splits text before its first heading ("# " or "## "), so the From class box
 * can sit between a page's opening paragraphs and its first question.
 */
export function splitIntro(text: string): { intro: string; rest: string } {
  const m = /^#{1,2}\s/m.exec(text)
  if (!m) return { intro: '', rest: text }
  return { intro: text.slice(0, m.index), rest: text.slice(m.index) }
}
