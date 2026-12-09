import { useDeferredValue, useId, useMemo, useState } from 'react'
import { Placeholder } from '../../components/PageParts'
import { TableScroll } from '../../components/TableScroll'
import { parseCsv } from '../../lib/csv'
import { loadText } from '../../lib/data'
import { formatDate } from '../../lib/format'
import { useAsync } from '../../lib/hooks'
import {
  CODE_GROUP,
  STATUS_LABEL,
  dateRange,
  formatRows,
  groupRows,
  isWebLink,
  listNames,
  madeBy,
  siteOf,
  toRows,
  type ManifestGroup,
  type ManifestRow,
} from './manifest'

const plural = (n: number, one: string, many: string) => `${n.toLocaleString('en-US')} ${n === 1 ? one : many}`

/** Short link text: host plus the last part of the path. */
function shortUrl(url: string): string {
  try {
    const u = new URL(url)
    const host = u.hostname.replace(/^www\./, '')
    const last = decodeURIComponent(u.pathname.split('/').filter(Boolean).pop() ?? '')
    const text = last ? `${host}/…/${last}` : host
    return text.length > 60 ? `${text.slice(0, 57)}…` : text
  } catch {
    return url
  }
}

function matches(r: ManifestRow, q: string): boolean {
  return `${r.file}\n${r.source}\n${r.url}\n${r.notes}`.toLowerCase().includes(q)
}

// Column classes set the widths in styles.css ("Methods: data file list"), so a
// group fits the page column of a laptop and scrolls, with a hint, on a phone.
function RawTable({ group, rows }: { group: ManifestGroup; rows: ManifestRow[] }) {
  return (
    <TableScroll label={`Files from ${group.name}`}>
      <table className="data-table manifest-table">
        <thead>
          <tr>
            <th scope="col">File</th>
            <th scope="col">Source</th>
            <th scope="col">Link</th>
            <th scope="col">Date</th>
            <th scope="col" className="num">
              Rows
            </th>
            <th scope="col">Notes</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>
              <th scope="row" className="manifest-file">
                <code>{r.file}</code>
              </th>
              <td className="manifest-src">{r.source}</td>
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
              <td className="num">{formatRows(r.rows)}</td>
              <td className="manifest-notes">{r.notes}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </TableScroll>
  )
}

function CodeTable({ rows }: { rows: ManifestRow[] }) {
  return (
    <TableScroll label="Files made by our code">
      <table className="data-table manifest-table">
        <thead>
          <tr>
            <th scope="col">File</th>
            <th scope="col">What it holds</th>
            <th scope="col">Made by</th>
            <th scope="col">Date</th>
            <th scope="col" className="num">
              Rows
            </th>
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>
              <th scope="row" className="manifest-file">
                <code>{r.file}</code>
              </th>
              <td className="manifest-notes">{r.notes || r.source}</td>
              <td className="manifest-link">
                <code>{madeBy(r) || 'not given'}</code>
              </td>
              <td className="nowrap">{formatDate(r.retrieved)}</td>
              <td className="num">{formatRows(r.rows)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </TableScroll>
  )
}

function Group({ group, rows, forceOpen }: { group: ManifestGroup; rows: ManifestRow[]; forceOpen: boolean }) {
  const isCode = group.status === 'code'
  const names = [...new Set(rows.map((r) => r.source))]
  return (
    <details className={`manifest-group manifest-${group.status}`} open={forceOpen || undefined}>
      <summary>
        <span className="manifest-sum">
          <span className="manifest-source">{group.name}</span>
          {!isCode && <span className={`status-badge status-${group.status}`}>{STATUS_LABEL[group.status]}</span>}
          <span className="manifest-meta">
            {plural(rows.length, 'file', 'files')}, {isCode ? 'made' : 'downloaded'} {dateRange(rows, formatDate)}
          </span>
          <span className="manifest-names">
            {isCode ? 'Tidy tables our scripts made from the downloads, which the analysis code reads.' : listNames(names)}
          </span>
        </span>
      </summary>
      {isCode ? <CodeTable rows={rows} /> : <RawTable group={group} rows={rows} />}
    </details>
  )
}

/**
 * The data dictionary: every row of data/MANIFEST.csv, grouped by publisher
 * with its approval status, then the tidy tables our scripts made.
 * officialTexts are the official texts outside the approved list that charts
 * cite (index.json "official_texts"), so their publishers read "used only for
 * labeled facts".
 */
export function DataDictionary({ path, officialTexts }: { path: string | null; officialTexts: readonly string[] }) {
  const state = useAsync(async () => (path ? toRows(parseCsv((await loadText(path)) ?? '')) : null), [path])
  const [query, setQuery] = useState('')
  const q = useDeferredValue(query.trim().toLowerCase())
  const inputId = useId()
  const rows = state.status === 'ready' ? state.value : null
  const groups = useMemo(() => (rows ? groupRows(rows, officialTexts) : []), [rows, officialTexts])

  if (!path) return <Placeholder>The data file list is not in the site yet.</Placeholder>
  if (state.status === 'loading') return <p className="loading-text">Loading the data file list…</p>
  if (state.status === 'error' || !rows) return <Placeholder>The data file list could not be read.</Placeholder>
  if (rows.length === 0) return <Placeholder>No data files are logged in the data manifest yet.</Placeholder>

  const code = groups.find((g) => g.key === CODE_GROUP)?.rows.length ?? 0
  const raw = rows.length - code
  const sites = new Set(rows.map((r) => siteOf(r.url)).filter((s): s is string => !!s)).size
  const shown = groups
    .map((g) => ({ group: g, rows: q ? g.rows.filter((r) => matches(r, q)) : g.rows }))
    .filter((x) => x.rows.length > 0)
  const hits = shown.reduce((n, x) => n + x.rows.length, 0)

  return (
    <div className="manifest">
      <p className="manifest-summary">
        {plural(rows.length, 'file', 'files')} from {plural(sites, 'website', 'websites')}
        {code > 0 ? ' and our own code' : ''}. {raw.toLocaleString('en-US')} came from the web and{' '}
        {raw === 1 ? 'is' : 'are'} grouped below by who published {raw === 1 ? 'it' : 'them'}.
        {code > 0 && <> {plural(code, 'is a tidy table', 'are tidy tables')} our scripts made from those downloads.</>}
      </p>
      <div className="manifest-tools">
        <label htmlFor={inputId}>Find a file, source or note</label>
        <input
          id={inputId}
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="for example BACI, WGI or GDP"
          autoComplete="off"
        />
        <p className="manifest-hits" aria-live="polite">
          {q ? `${plural(hits, 'file matches', 'files match')}. Groups with a match are open.` : ''}
        </p>
      </div>
      {shown.map(({ group, rows: list }) => (
        <Group key={group.key} group={group} rows={list} forceOpen={!!q} />
      ))}
    </div>
  )
}
