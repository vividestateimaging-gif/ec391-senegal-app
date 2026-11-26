import { Link } from 'react-router'
import { PageHeader, Placeholder } from '../components/PageParts'
import { TableScroll } from '../components/TableScroll'
import { chartsFor } from '../lib/data'
import { usePageTitle } from '../lib/hooks'
import { HOME_PAGE, SECTION_PAGES } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'

const TYPE_NAMES: Record<string, string> = {
  line: 'Line',
  bar: 'Bar',
  stacked_bar: 'Stacked bar',
  scatter: 'Scatter',
  heatmap: 'Heatmap',
  radar: 'Radar',
  table: 'Table',
  treemap: 'Treemap',
}

/** Every chart file, grouped by the page it appears on. Linked from the footer. */
export function AllChartsPage() {
  usePageTitle('All charts')
  const { index, status } = useSiteData()
  const groups = [HOME_PAGE, ...SECTION_PAGES]
    .map((page) => ({ page, charts: chartsFor(index, page.blocks.flatMap((b) => b.sections)) }))
    .filter((g) => g.charts.length > 0)

  return (
    <article className="page">
      <PageHeader
        kicker="Index"
        title="All charts"
        lead="Every chart file on the site, grouped by page. Each file passes the schema check before the site is built."
      />
      {status === 'ready' && groups.length === 0 && <Placeholder>No chart files have been added yet.</Placeholder>}
      {groups.map(({ page, charts }) => (
        <section key={page.key} aria-labelledby={`all-${page.key}`} className="all-charts-group">
          <h2 id={`all-${page.key}`}>
            <Link to={page.path}>{page.num ? `${page.num}. ${page.title}` : page.title}</Link>
          </h2>
          <TableScroll label={`Charts on ${page.title}`}>
            <table className="data-table">
              <thead>
                <tr>
                  <th scope="col">Chart</th>
                  <th scope="col">Type</th>
                  <th scope="col">File</th>
                </tr>
              </thead>
              <tbody>
                {charts.map((c) => (
                  <tr key={c.id}>
                    <th scope="row">
                      <Link to={`${page.path}#chart-${c.id}`}>{c.title ?? c.id}</Link>
                      {c.mock && <span className="tag-mock">mock</span>}
                    </th>
                    <td>{(c.type && TYPE_NAMES[c.type]) ?? c.type ?? 'unknown'}</td>
                    <td>
                      <code>{c.source}</code>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </TableScroll>
        </section>
      ))}
    </article>
  )
}
