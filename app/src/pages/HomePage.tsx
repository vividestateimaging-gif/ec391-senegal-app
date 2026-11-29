import { Link } from 'react-router'
import { PageBlockView } from '../components/PageParts'
import { PendingBanner, usePagePending } from '../components/PendingBanner'
import { usePageTitle } from '../lib/hooks'
import { usePageOutline } from '../lib/pageOutline'
import { HOME_PAGE, SECTION_PAGES } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'

export function HomePage() {
  usePageTitle('')
  const { status } = useSiteData()
  const outline = usePageOutline(HOME_PAGE.blocks)
  const pending = usePagePending(HOME_PAGE.blocks, outline)
  return (
    <article className="page page-home">
      <header className="page-header home-hero">
        <p className="page-kicker">{HOME_PAGE.kicker}</p>
        <h1 className="page-title">{HOME_PAGE.title}</h1>
        <p className="page-lead">{HOME_PAGE.lead}</p>
      </header>
      {status === 'ready' && <PendingBanner ids={pending} />}

      {status === 'ready' &&
        HOME_PAGE.blocks.map((b) => (
          <PageBlockView
            key={b.id}
            block={b}
            withClassLinks={false}
            emptyText="Senegal at a glance and our five headline findings will appear here."
          />
        ))}

      <section className="section-cards" aria-labelledby="sections-heading">
        <h2 id="sections-heading">Sections</h2>
        <ol className="card-grid">
          {SECTION_PAGES.map((p) => (
            <li key={p.key}>
              <Link to={p.path} className="card">
                <span className="card-kicker">{p.kicker}</span>
                <span className="card-title">{p.title}</span>
                <span className="card-lead">{p.lead}</span>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </article>
  )
}
