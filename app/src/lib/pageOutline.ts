import { useMemo } from 'react'
import { loadText } from './data'
import { useAsync } from './hooks'
import { parsePageText, type PageHeading } from './pageText'
import type { PageBlock } from './pages'
import { useSiteData } from './useSiteData'

export interface PageOutline {
  /** The page text's "# " title (without its section number), or null to keep the default title. */
  title: string | null
  /** Entries of the "On this page" list. */
  toc: PageHeading[]
}

/**
 * The title and "On this page" list of a section page, read from its page
 * text: the first block's "# " title and "## " headings, plus the heading of
 * every later block (for example "Does trade follow gravity?" on page 3).
 * The text files are cached, so the blocks reuse the same download.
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
    blocks.slice(1).forEach((b) => {
      if (b.heading) toc.push({ id: b.id, text: b.heading })
    })
    return { title: first?.title ?? null, toc }
  }, [texts, blocks])
}
