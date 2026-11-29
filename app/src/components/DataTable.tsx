import { useId } from 'react'
import type { TableModel } from '../lib/figure'
import { formatCell } from '../lib/format'
import type { Cell } from '../lib/types'
import { ChartRefText } from './ChartRef'
import { TableScroll, type TableFit } from './TableScroll'

interface Props {
  columns: string[]
  rows: Cell[][]
  caption: string
  /** Show the caption on screen (true for table charts) or only to screen readers. */
  showCaption?: boolean
  /** Turn chart ids cited in text cells, such as "(s9-debt)", into links (table charts). */
  linkChartRefs?: boolean
  /** How far the table may go to fit a wide screen before it scrolls: "card" lets a table chart widen its card. */
  fit?: TableFit
}

/**
 * Accessible table. The first column is the row header. When it is wider than
 * its column on a wide screen it first tries to fit (components/TableScroll.tsx).
 * Otherwise, and always on a phone, it scrolls sideways with a hint.
 */
export function DataTable({ columns, rows, caption, showCaption = false, linkChartRefs = false, fit = 'columns' }: Props) {
  const id = useId()
  // A column is numeric when every filled cell holds a number. Its header is
  // right-aligned so it sits over its numbers.
  const numeric = columns.map(
    (_, j) =>
      j > 0 && rows.some((r) => typeof r[j] === 'number') && rows.every((r) => r[j] === null || typeof r[j] === 'number'),
  )
  // Long text columns get a minimum width, so they wrap into readable lines
  // instead of a narrow column of single words.
  const wide = columns.map((_, j) => rows.some((r) => typeof r[j] === 'string' && (r[j] as string).length > 60))
  const show = (v: Cell, j: number) => {
    const text = formatCell(v, columns[j])
    return linkChartRefs && typeof v === 'string' ? <ChartRefText text={text} /> : text
  }
  return (
    <TableScroll labelledBy={id} fit={fit}>
      <table className={`data-table${columns.length >= 7 ? ' is-dense' : ''}`}>
        <caption id={id} className={showCaption ? 'table-caption' : 'sr-only'}>
          {caption}
        </caption>
        <thead>
          <tr>
            {columns.map((c, i) => (
              <th key={i} scope="col" className={numeric[i] ? 'num' : wide[i] ? 'wide' : undefined}>
                {c}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>
              {r.map((v, j) =>
                j === 0 ? (
                  <th key={j} scope="row" className={wide[j] ? 'wide' : undefined}>
                    {show(v, j)}
                  </th>
                ) : (
                  <td key={j} className={typeof v === 'number' ? 'num' : wide[j] ? 'wide' : undefined}>
                    {show(v, j)}
                  </td>
                ),
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </TableScroll>
  )
}

function toCsv(columns: string[], rows: Cell[][]): string {
  const esc = (v: Cell) => {
    if (v === null || v === undefined) return ''
    const s = String(v)
    return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s
  }
  return [columns, ...rows].map((r) => r.map(esc).join(',')).join('\r\n') + '\r\n'
}

/**
 * The "show the numbers" twin of every drawn chart, with a CSV download.
 * "extra" adds a second table, for example the events marked on the chart.
 */
export function TableView({
  chartId,
  columns,
  rows,
  caption,
  extra = null,
}: {
  chartId: string
  columns: string[]
  rows: Cell[][]
  caption: string
  extra?: TableModel | null
}) {
  const download = () => {
    const blob = new Blob([toCsv(columns, rows)], { type: 'text/csv;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `${chartId}.csv`
    document.body.appendChild(a)
    a.click()
    a.remove()
    setTimeout(() => URL.revokeObjectURL(url), 1000)
  }
  return (
    <details className="table-view">
      <summary>Show the numbers as a table</summary>
      <DataTable columns={columns} rows={rows} caption={caption} showCaption />
      <button type="button" className="btn btn-quiet" onClick={download}>
        Download these numbers (CSV)
      </button>
      {extra && <DataTable columns={extra.columns} rows={extra.rows} caption={extra.caption} showCaption />}
    </details>
  )
}
