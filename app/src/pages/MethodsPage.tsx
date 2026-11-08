import { Link } from 'react-router'
import { Markdown } from '../components/Markdown'
import { PageHeader, Placeholder, PrevNext } from '../components/PageParts'
import { parseCsv } from '../lib/csv'
import { loadText } from '../lib/data'
import { formatDate } from '../lib/format'
import { useAsync, usePageTitle } from '../lib/hooks'
import { METHODS_PATH, PROMPT_LOG_PATH } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'

interface ManifestRow {
  file: string
  source: string
  url: string
  retrieved: string
  rows: string
  notes: string
}

const CODE_GROUP = 'Made by our code (no download link)'
const isWebLink = (url: string) => /^https?:\/\//i.test(url)

/** Group key: the site's main domain (api.worldbank.org and data.worldbank.org become worldbank.org). */
function groupOf(url: string): string {
  if (!isWebLink(url)) return CODE_GROUP
  try {
    const parts = new URL(url).hostname.replace(/^www\./, '').split('.')
    return parts.length > 2 ? parts.slice(-2).join('.') : parts.join('.')
  } catch {
    return CODE_GROUP
  }
}

/** Short link text: host plus the last part of the path. */
function shortUrl(url: string): string {
  try {
    const u = new URL(url)
    const last = decodeURIComponent(u.pathname.split('/').filter(Boolean).pop() ?? '')
    const text = last ? `${u.hostname.replace(/^www\./, '')}/…/${last}` : u.hostname.replace(/^www\./, '')
    return text.length > 60 ? `${text.slice(0, 57)}…` : text
  } catch {
    return url
  }
}

function listNames(names: string[], max = 3): string {
  if (names.length <= max) return names.join(', ')
  return `${names.slice(0, max).join(', ')} and ${names.length - max} more`
}

function toRows(csv: string[][]): ManifestRow[] {
  const [header, ...rows] = csv
  if (!header) return []
  const col = (name: string) => header.findIndex((h) => h.trim().toLowerCase() === name)
  const idx = {
    file: col('file'),
    source: col('source'),
    url: col('url'),
    retrieved: col('retrieved'),
    rows: col('rows'),
    notes: col('notes'),
  }
  const at = (r: string[], i: number) => (i >= 0 ? (r[i] ?? '').trim() : '')
  return rows.map((r) => ({
    file: at(r, idx.file),
    source: at(r, idx.source) || 'Source not given',
    url: at(r, idx.url),
    retrieved: at(r, idx.retrieved),
    rows: at(r, idx.rows),
    notes: at(r, idx.notes),
  }))
}

/**
 * Data dictionary built from data/MANIFEST.csv (file, source, url, retrieved,
 * rows, notes), grouped by website so a long list stays readable. Rows whose
 * "url" is not a web link (files our scripts made) form their own last group.
 */
function ManifestTable({ path }: { path: string | null }) {
  const state = useAsync(async () => (path ? toRows(parseCsv((await loadText(path)) ?? '')) : null), [path])
  if (!path) return <Placeholder>The data file list (data/MANIFEST.csv) is not in the site yet.</Placeholder>
  if (state.status === 'loading') return <p className="loading-text">Loading the data file list…</p>
  if (state.status === 'error' || !state.value) return <Placeholder>The data file list could not be read.</Placeholder>
  const rows = state.value
  if (rows.length === 0) return <Placeholder>No raw data files are logged in data/MANIFEST.csv yet.</Placeholder>

  const groups = new Map<string, ManifestRow[]>()
  for (const r of rows) {
    const key = groupOf(r.url)
    groups.set(key, [...(groups.get(key) ?? []), r])
  }
  const sorted = [...groups.entries()].sort((a, b) =>
    a[0] === CODE_GROUP ? 1 : b[0] === CODE_GROUP ? -1 : a[0].localeCompare(b[0]),
  )
  const sites = sorted.filter(([k]) => k !== CODE_GROUP).length

  return (
    <div className="manifest">
      <p className="manifest-summary">
        {rows.length} {rows.length === 1 ? 'file' : 'files'} from {sites} {sites === 1 ? 'website' : 'websites'}. Open a
        website to see its files, links and download dates.
      </p>
      {sorted.map(([group, list]) => {
        const dates = [...new Set(list.map((r) => r.retrieved).filter(Boolean))].sort()
        const when = dates.length
          ? dates.length === 1
            ? formatDate(dates[0])
            : `${formatDate(dates[0])} to ${formatDate(dates[dates.length - 1])}`
          : 'date not given'
        const sources = [...new Set(list.map((r) => r.source))]
        return (
          <details key={group} className="manifest-group">
            <summary>
              <span className="manifest-source">{group}</span>
              <span className="manifest-meta">
                {list.length} {list.length === 1 ? 'file' : 'files'}, {group === CODE_GROUP ? 'made' : 'downloaded'} {when}
              </span>
              <span className="manifest-names">{listNames(sources)}</span>
            </summary>
            <div className="table-scroll" role="region" aria-label={`Files from ${group}`} tabIndex={0}>
              <table className="data-table manifest-table">
                <thead>
                  <tr>
                    <th scope="col">File</th>
                    <th scope="col">Source</th>
                    <th scope="col">{group === CODE_GROUP ? 'Made by' : 'Link'}</th>
                    <th scope="col">Date</th>
                    <th scope="col" className="num">
                      Rows
                    </th>
                    <th scope="col">Notes</th>
                  </tr>
                </thead>
                <tbody>
                  {list.map((r, i) => (
                    <tr key={i}>
                      <th scope="row">
                        <code>{r.file}</code>
                      </th>
                      <td>{r.source}</td>
                      <td className="manifest-link">
                        {isWebLink(r.url) ? (
                          <a href={r.url} target="_blank" rel="noopener noreferrer" title={r.url}>
                            {shortUrl(r.url)}
                          </a>
                        ) : (
                          <code>{r.url || 'not given'}</code>
                        )}
                      </td>
                      <td className="nowrap">{formatDate(r.retrieved)}</td>
                      <td className="num">{r.rows}</td>
                      <td>{r.notes}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </details>
        )
      })}
    </div>
  )
}

export function MethodsPage() {
  usePageTitle('Methods')
  const { index } = useSiteData()
  const hasText = !!index?.content.includes('methods')
  const text = useAsync(() => (hasText ? loadText('content/methods.md') : Promise.resolve(null)), [hasText])
  const repo = import.meta.env.VITE_REPO_URL

  return (
    <article className="page">
      <PageHeader
        kicker="Methods"
        title="Methods and data"
        lead="How we built the charts: the formulas, every data source with its link and download date, and how we used AI."
      />

      {text.status === 'ready' && text.value ? (
        <Markdown text={text.value} />
      ) : (
        index &&
        !hasText && <Placeholder>The formulas behind every measure on this site will be written up here.</Placeholder>
      )}

      <section aria-labelledby="sources-heading">
        <h2 id="sources-heading">Data sources</h2>
        <p>Every raw data file we downloaded, with where it came from and when.</p>
        {index && <ManifestTable path={index.docs.manifest} />}
      </section>

      <section aria-labelledby="code-heading">
        <h2 id="code-heading">Code</h2>
        <p>
          Every chart is drawn from one chart file in <code>charts/</code>, and each chart names the script that made it.{' '}
          {repo ? (
            <>
              The code, the chart files and the list of raw data files are{' '}
              <a href={repo} target="_blank" rel="noopener noreferrer">
                on GitHub
              </a>
              .
            </>
          ) : (
            <>The code, the chart files and the list of raw data files are in the project repository.</>
          )}
        </p>
      </section>

      <section aria-labelledby="ai-heading">
        <h2 id="ai-heading">How we used AI</h2>
        <p>
          The prompts we gave AI tools and our record of the AI mistakes we caught are on the{' '}
          <Link to={PROMPT_LOG_PATH}>Prompt Log</Link> page.
        </p>
      </section>

      <PrevNext path={METHODS_PATH} />
    </article>
  )
}
