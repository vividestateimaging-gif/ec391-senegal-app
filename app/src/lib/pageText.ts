// Reads the structure of a page text file (content/<name>.md): its title,
// its body and its "## " headings. The page template shows the title as the
// page's h1 (so the title is not printed twice), the "## " headings become
// h2 sections, and the "On this page" list links to them.

import { PENDING_PHRASE, splitPendingMarks } from './pending'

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

/**
 * Checklist and decision ids (X1, G2, G1.8, T1.5, D11) are internal (Gate 2,
 * D11). A heading that starts with one, such as "X1 Our regression in plain
 * English", shows without it. Question numbers such as "3.7" or "1." start
 * with a digit, so they stay.
 */
const ID_PREFIX = /^(?:[GX]\d{1,2}(?:\.\d+)?|T\d+\.\d+[a-z]?|D\d{1,2})\s+(?=\S)/

export function withoutInternalId(heading: string): string {
  return heading.replace(ID_PREFIX, '')
}

/**
 * Page text cites lectures as "(class, Sep 8, config/class_links.json)". The
 * file path means nothing to a reader (the From class box on the page holds
 * the lecture), so it reads "(class, Sep 8)". The text file is not changed.
 */
export function withoutClassFile(text: string): string {
  if (!text.includes('config/class_links.json')) return text
  return text
    .replace(/\s*\(\s*config\/class_links\.json\s*\)/g, '')
    .replace(/\(\s*config\/class_links\.json\s*,\s*/g, '(')
    .replace(/,\s*config\/class_links\.json(?=\s*[,)])/g, '')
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
      const text = withoutInternalId(plainHeading(m[1]))
      headings.push({ id: slugify(text), text })
    }
  }
  return { title, body: lines.join('\n'), headings }
}

interface MdNode {
  type: string
  value?: string
  children?: MdNode[]
}

/**
 * remark plugin for page text: a heading drops a leading internal id and a
 * class citation drops the file path (see above). Code stays as written.
 */
export function remarkReaderText() {
  return (tree: MdNode) => {
    const walk = (node: MdNode) => {
      if (node.type === 'code' || node.type === 'inlineCode') return
      const first = node.children?.[0]
      if (node.type === 'heading' && first?.type === 'text' && typeof first.value === 'string') {
        first.value = withoutInternalId(first.value)
      }
      if (node.type === 'text' && typeof node.value === 'string') node.value = withoutClassFile(node.value)
      node.children?.forEach(walk)
    }
    walk(tree)
  }
}

interface MarkNode {
  type: string
  value?: string
  children?: MarkNode[]
  data?: Record<string, unknown>
}

const MARK_SKIP = new Set(['link', 'linkReference', 'inlineCode', 'code', 'definition', 'heading'])

/** A <span class="..."> node for the Markdown tree (mdast-util-to-hast reads data.hName). */
function span(className: string, children: MarkNode[]): MarkNode {
  return { type: 'pendingSpan', data: { hName: 'span', hProperties: { className: [className] } }, children }
}

/**
 * remark plugin for page text: the exact words "(pending clearance)" show as
 * a small badge (DECISIONS.md G1.6, G1.8, G1.9 ask for the label on every such
 * fact). The words do not change: the brackets stay in the text, hidden on
 * screen where the badge shape stands in for them. Not inside links, code or
 * headings.
 */
export function remarkPendingMarks() {
  return (tree: MarkNode) => {
    const walk = (node: MarkNode) => {
      if (!node.children || MARK_SKIP.has(node.type)) return
      const out: MarkNode[] = []
      for (const child of node.children) {
        if (child.type === 'text' && typeof child.value === 'string' && child.value.includes(PENDING_PHRASE)) {
          for (const p of splitPendingMarks(child.value)) {
            if (typeof p === 'string') out.push({ type: 'text', value: p })
            else
              out.push(
                span('pending-mark', [
                  span('pending-paren', [{ type: 'text', value: '(' }]),
                  { type: 'text', value: 'pending clearance' },
                  span('pending-paren', [{ type: 'text', value: ')' }]),
                ]),
              )
          }
        } else {
          walk(child)
          out.push(child)
        }
      }
      node.children = out
    }
    walk(tree)
  }
}

export interface LiftedHeading {
  /** The first "## " heading (plain text, no internal id), or null when the text has none. */
  heading: string | null
  /** The text before that heading line. */
  before: string
  /** The text after it. */
  after: string
}

/**
 * A later block on a page can take its heading from its own text (gravity on
 * page 3): the first "## " heading moves to the top of the block, so the
 * block is not titled twice, and the From class box takes its place.
 */
export function liftFirstHeading(raw: string): LiftedHeading {
  const lines = raw.replace(/\r\n?/g, '\n').split('\n')
  let fence = false
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*(```|~~~)/.test(lines[i])) fence = !fence
    if (fence) continue
    const m = H2.exec(lines[i])
    if (m) {
      return {
        heading: withoutInternalId(plainHeading(m[1])),
        before: lines.slice(0, i).join('\n'),
        after: lines.slice(i + 1).join('\n'),
      }
    }
  }
  return { heading: null, before: '', after: raw }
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
