import { useMemo } from 'react'
import { citedChartIds } from './chartRefs'
import { loadText } from './data'
import { useAsync } from './hooks'
import { PENDING_PHRASE } from './pending'
import { liftFirstHeading, parsePageText, plainHeading, slugify, withoutInternalId, type PageHeading } from './pageText'
import type { PageBlock } from './pages'
import { useSiteData } from './useSiteData'

/** One h2 section of a page, with the charts its text places under it. */
export interface OutlineSection extends PageHeading {
  /** The question number the heading starts with ("3.1"), or null ("A note on the data"). */
  question: string | null
  /** Ids of the charts placed with [[chart:id]] under this heading, in order. */
  charts: string[]
}

export interface PageOutline {
  /** The page text's "# " title (without its section number), or null to keep the default title. */
  title: string | null
  /** Entries of the "On this page" list. */
  toc: PageHeading[]
  /** The same entries with their question numbers and placed charts. */
  sections: OutlineSection[]
  /** Every chart placed in the page's text, in page order. */
  placed: string[]
  /** Charts cited in a paragraph that carries a "(pending clearance)" mark (the page banner names what waits). */
  marked: string[]
}

const EMPTY: PageOutline = { title: null, toc: [], sections: [], placed: [], marked: [] }

/** The heading a later block shows: its text's first "## " heading when it takes one, else its own. */
export function blockHeading(block: PageBlock, text: string | null): string | null {
  const lifted = block.headingFromText && text ? liftFirstHeading(text).heading : null
  return lifted ?? block.heading ?? null
}

const EMBED_LINE = /^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$/
const H2_LINE = /^##\s+(.+?)\s*#*\s*$/
const QUESTION = /^(\d+\.\d+)(?=\s|$)/

/** The question number a heading starts with ("3.7 Does ..." gives "3.7"). */
export function questionOf(heading: string): string | null {
  return QUESTION.exec(heading.trim())?.[1] ?? null
}

/** Chart ids placed in a text, in order, outside code blocks. */
function placedIn(text: string): string[] {
  const ids: string[] = []
  let fence = false
  for (const line of text.split('\n')) {
    if (/^\s*(```|~~~)/.test(line)) fence = !fence
    if (fence) continue
    const m = EMBED_LINE.exec(line)
    if (m) ids.push(m[1])
  }
  return ids
}

/** Chart ids cited in the paragraphs of a text that carry a "(pending clearance)" mark. */
function markedIn(text: string): string[] {
  return text
    .split(/\n\s*\n/)
    .filter((p) => p.includes(PENDING_PHRASE))
    .flatMap((p) => citedChartIds(p))
}

/**
 * The first block's h2 sections, each with the charts placed under it. Charts
 * placed before the first heading belong to no section.
 */
function sectionsOf(body: string): OutlineSection[] {
  const out: OutlineSection[] = []
  let fence = false
  for (const line of body.replace(/\r\n?/g, '\n').split('\n')) {
    if (/^\s*(```|~~~)/.test(line)) fence = !fence
    if (fence) continue
    const h = H2_LINE.exec(line)
    if (h) {
      const text = withoutInternalId(plainHeading(h[1]))
      out.push({ id: slugify(text), text, question: questionOf(text), charts: [] })
      continue
    }
    const m = EMBED_LINE.exec(line)
    if (m && out.length) out[out.length - 1].charts.push(m[1])
  }
  return out
}

/** The outline of a page from its text files (null for a block without text): title, sections, placed and marked charts. */
export function outlineOf(blocks: PageBlock[], texts: (string | null)[]): PageOutline {
  const first = texts[0] ? parsePageText(texts[0]) : null
  const sections = first ? sectionsOf(first.body) : []
  blocks.slice(1).forEach((b, i) => {
    const text = texts[i + 1]
    const heading = blockHeading(b, text)
    if (heading) sections.push({ id: b.id, text: heading, question: questionOf(heading), charts: text ? placedIn(text) : [] })
  })
  const all = texts.filter((t): t is string => !!t)
  return {
    title: first?.title ?? null,
    toc: sections.map(({ id, text }) => ({ id, text })),
    sections,
    placed: all.flatMap(placedIn),
    marked: all.flatMap(markedIn),
  }
}

/**
 * The title and "On this page" list of a section page, read from its page
 * text: the first block's "# " title and "## " headings, plus the heading of
 * every later block (for example "3.7 Does Senegal's trade follow gravity?"
 * on page 3). The text files are cached, so the blocks reuse the same download.
 */
export function usePageOutline(blocks: PageBlock[]): PageOutline {
  const { index } = useSiteData()
  const names = blocks.map((b) => (index?.content.includes(b.content) ? b.content : null))
  const texts = useAsync(
    () => Promise.all(names.map((n) => (n ? loadText(`content/${n}.md`) : Promise.resolve(null)))),
    [names.join('|')],
  )
  return useMemo(() => (texts.status === 'ready' ? outlineOf(blocks, texts.value) : EMPTY), [texts, blocks])
}
