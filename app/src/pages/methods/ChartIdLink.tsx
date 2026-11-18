import { Link } from 'react-router'
import { pageForSection } from '../../lib/pages'
import { useSiteData } from '../../lib/useSiteData'

/**
 * A chart id, linked to the chart on the page that shows it
 * ("/trade#chart-s3-openness"). Ids not in the site index stay plain text.
 */
export function ChartIdLink({ id }: { id: string }) {
  const { index } = useSiteData()
  const entry = index?.charts.find((c) => c.id === id)
  const page = entry ? pageForSection(entry.section) : null
  if (!page) return <code>{id}</code>
  return (
    <Link to={`${page.path}#chart-${id}`} className="chart-ref" title="Go to this chart on its page">
      {id}
    </Link>
  )
}
