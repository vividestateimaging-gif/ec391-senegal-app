import { PageBlockView, PageHeader, PrevNext } from '../components/PageParts'
import { usePageTitle } from '../lib/hooks'
import type { PageDef } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'

/**
 * Sections 1 to 7 and the case study. Each block shows its From class box,
 * its page text from content/<name>.md, and its charts.
 */
export function SectionPage({ page }: { page: PageDef }) {
  usePageTitle(page.num ? `${page.num}. ${page.title}` : page.title)
  const { status } = useSiteData()
  return (
    <article className="page" data-page={page.key}>
      <PageHeader kicker={page.kicker} title={page.title} lead={page.lead} />
      {status === 'loading' && <p className="loading-text">Loading…</p>}
      {status === 'ready' && page.blocks.map((b) => <PageBlockView key={b.id} block={b} />)}
      <PrevNext path={page.path} />
    </article>
  )
}
