import { useId } from 'react'
import { formatCell } from '../lib/format'
import type { Cell } from '../lib/types'

interface Props {
  columns: string[]
  rows: Cell[][]
  caption: string
  /** Show the caption on screen (true for table charts) or only to screen readers. */
  showCaption?: boolean
}

/** Accessible table. The first column is the row header. Scrolls sideways on phones. */
export function DataTable({ columns, rows, caption, showCaption = false }: Props) {
  const id = useId()
  // A column is numeric when every filled cell holds a number. Its header is
  // right-aligned so it sits over its numbers.
  const numeric = columns.map(
    (_, j) =>
      j > 0 && rows.some((r) => typeof r[j] === 'number') && rows.every((r) => r[j] === null || typeof r[j] === 'number'),
  )
  return (
    <div className="table-scroll" role="region" aria-labelledby={id} tabIndex={0}>
      <table className="data-table">
        <caption id={id} className={showCaption ? 'table-caption' : 'sr-only'}>
          {caption}
        </caption>
        <thead>
          <tr>
            {columns.map((c, i) => (
              <th key={i} scope="col" className={numeric[i] ? 'num' : undefined}>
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
                  <th key={j} scope="row">
                    {formatCell(v, columns[j])}
                  </th>
                ) : (
                  <td key={j} className={typeof v === 'number' ? 'num' : undefined}>
                    {formatCell(v, columns[j])}
                  </td>
                ),
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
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

/** The "show the numbers" twin of every drawn chart, with a CSV download. */
export function TableView({ chartId, columns, rows, caption }: { chartId: string; columns: string[]; rows: Cell[][]; caption: string }) {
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
    </details>
  )
}
