// A cross-check chart shown as one line, "More detail: <chart title>", that
// draws the chart when opened (lib/pages.ts MORE_DETAIL_CHARTS). The chart
// is drawn on open, not before, because Plotly needs a visible box to size the
// plot. A link to the chart (#chart-<id>, from a citation, "Answers by
// question" or another page) opens the fold, and the page then scrolls to the
// chart once it is drawn (lib/useAnchorScroll.ts and Chart.tsx). Once drawn,
// the chart stays drawn if the fold is closed again.

import { useEffect, useState, type ReactNode } from 'react'
import { useLocation } from 'react-router'

export function ChartFold({ id, title, children }: { id: string; title: string; children: ReactNode }) {
  const { hash } = useLocation()
  const linked = hash === `#chart-${id}`
  const [open, setOpen] = useState(linked)
  const [drawn, setDrawn] = useState(linked)

  useEffect(() => {
    if (linked) {
      setOpen(true)
      setDrawn(true)
    }
  }, [linked])

  return (
    <details
      className="chart-fold"
      id={`fold-${id}`}
      open={open}
      onToggle={(e) => {
        const isOpen = e.currentTarget.open
        setOpen(isOpen)
        if (isOpen) setDrawn(true)
      }}
    >
      <summary>
        <span className="chart-fold-label">More detail:</span> <span className="chart-fold-title">{title}</span>
      </summary>
      {drawn && children}
    </details>
  )
}
