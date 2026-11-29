import { PageBlockView, PageHeader, PageToc, PrevNext } from '../components/PageParts'
import { PendingBanner, usePagePending } from '../components/PendingBanner'
import { usePageTitle } from '../lib/hooks'
import { usePageOutline } from '../lib/pageOutline'
import type { PageDef } from '../lib/pages'
import { useAnchorScroll } from '../lib/useAnchorScroll'
import { useSiteData } from '../lib/useSiteData'

/**
 * Sections 1 to 7 and the case study. The page title comes from the page
 * text's "# " heading when there is one (content/s9.md gives the case study
 * its full title), otherwise from lib/pages.ts. Then come the "On this page"
 * list and each block: its page text from content/<name>.md, its From class
 * box and its charts.
 */
export function SectionPage({ page }: { page: PageDef }) {
  const { status } = useSiteData()
  const outline = usePageOutline(page.blocks)
  const pending = usePagePending(page.blocks, outline)
  const title = outline.title ?? page.title
  usePageTitle(page.num ? `${page.num}. ${title}` : title)
  useAnchorScroll(status === 'ready')
  return (
    <article className="page" data-page={page.key}>
      <PageHeader kicker={page.kicker} title={title} lead={page.lead} />
      {status === 'loading' && <p className="loading-text">Loading…</p>}
      {status === 'ready' && <PendingBanner ids={pending} />}
      {status === 'ready' && <PageToc items={outline.toc} />}
      {status === 'ready' &&
        page.blocks.map((b, i) => <PageBlockView key={b.id} block={b} titleFromText={i === 0} />)}
      <PrevNext path={page.path} />
    </article>
  )
}
