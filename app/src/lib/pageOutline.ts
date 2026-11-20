import { useMemo } from 'react'
import { loadText } from './data'
import { useAsync } from './hooks'
import { liftFirstHeading, parsePageText, type PageHeading } from './pageText'
import type { PageBlock } from './pages'
import { useSiteData } from './useSiteData'

export interface PageOutline {
  /** The page text's "# " title (without its section number), or null to keep the default title. */
  title: string | null
  /** Entries of the "On this page" list. */
  toc: PageHeading[]
}

/** The heading a later block shows: its text's first "## " heading when it takes one, else its own. */
export function blockHeading(block: PageBlock, text: string | null): string | null {
  const lifted = block.headingFromText && text ? liftFirstHeading(text).heading : null
  return lifted ?? block.heading ?? null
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
  return useMemo(() => {
    if (texts.status !== 'ready') return { title: null, toc: [] }
    const first = texts.value[0] ? parsePageText(texts.value[0]) : null
    const toc: PageHeading[] = [...(first?.headings ?? [])]
    blocks.slice(1).forEach((b, i) => {
      const heading = blockHeading(b, texts.value[i + 1])
      if (heading) toc.push({ id: b.id, text: heading })
    })
    return { title: first?.title ?? null, toc }
  }, [texts, blocks])
}
