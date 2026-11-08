import { Link } from 'react-router'
import { PageHeader } from '../components/PageParts'
import { usePageTitle } from '../lib/hooks'

export function NotFoundPage() {
  usePageTitle('Page not found')
  return (
    <article className="page">
      <PageHeader kicker="Error 404" title="Page not found" lead="There is no page at this address." />
      <p>
        <Link to="/">Go to the home page</Link>.
      </p>
    </article>
  )
}
