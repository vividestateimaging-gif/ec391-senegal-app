// The box around every table on the site: page text tables, table charts,
// "Show the numbers as a table" views, the Methods data dictionary and the
// All charts index. A table wider than its column scrolls sideways inside
// the box. macOS and phones hide scrollbars until you scroll, so a box that
// scrolls also shows a hint line above the table and a fade on each edge
// that has more to see (styles.css, "Tables"). Both go away when the table
// fits, and come back if the window gets narrower.
//
// Chart tables (components/DataTable.tsx) first try to fit, so that no column
// is hidden on a laptop. A step is kept only when the whole table then fits
// its box, so a table that already fits never changes:
//   1. "columns": cells drop the minimum widths that keep a scrolling table
//      readable. Long text still wraps in lines of at least 9em.
//   2. "card", table charts only: the chart card also spans the whole main
//      column instead of the page column, and the table uses smaller type.
// A box narrower than FIT_FROM (a phone) never relaxes its columns. There a
// wide table keeps its widths and scrolls sideways, with the hint and fades.

import { useId, useLayoutEffect, useRef, useState, type ReactNode } from 'react'

/** How far a table wider than its box may go to fit it (see above). */
export type TableFit = 'columns' | 'card'

interface Props {
  children: ReactNode
  /** Accessible name of the scroll region, used when no caption names it. */
  label?: string
  /** Id of the element that names the region, such as the table's caption. */
  labelledBy?: string
  /** Let a table wider than its box try to fit before it scrolls. Off for page text, the data dictionary and the chart index. */
  fit?: TableFit
}

interface Overflow {
  /** The table is wider than the box. */
  wide: boolean
  /** There is more to see on the left (the reader has scrolled). */
  left: boolean
  /** There is more to see on the right. */
  right: boolean
}

const FITS: Overflow = { wide: false, left: false, right: false }

/** Narrowest box, in px, in which a wide table may relax its columns to fit. A phone's is narrower. */
const FIT_FROM = 560

/** The narrowest width the table can take with its current styles (its min-content width). */
function minTableWidth(table: HTMLElement): number {
  const before = table.style.width
  table.style.width = '1px'
  const width = table.getBoundingClientRect().width
  table.style.width = before
  return width
}

/** The step in use, on the frame as data-fit (styles.css reads it). */
function setStep(frame: HTMLElement, step: TableFit | null) {
  if (step) frame.dataset.fit = step
  else delete frame.dataset.fit
}

/**
 * Sets the first step that makes the table fit its box, or none. Every try
 * starts from the table's usual layout, so the answer depends only on the
 * room there is, not on the step chosen last time. The tries all happen
 * before the browser paints, so the reader only sees the result.
 */
function chooseStep(frame: HTMLElement, box: HTMLElement, fit: TableFit) {
  setStep(frame, null)
  const table = box.firstElementChild
  if (!(table instanceof HTMLElement)) return
  const room = box.clientWidth
  if (room < FIT_FROM || minTableWidth(table) <= room + 1) return
  const steps: TableFit[] = fit === 'card' ? ['columns', 'card'] : ['columns']
  for (const step of steps) {
    setStep(frame, step)
    // The card step makes the box wider, so measure the box again.
    if (minTableWidth(table) <= box.clientWidth + 1) return
  }
  setStep(frame, null)
}

export function TableScroll({ children, label, labelledBy, fit }: Props) {
  const frameRef = useRef<HTMLDivElement>(null)
  const box = useRef<HTMLDivElement>(null)
  const hintId = useId()
  const [over, setOver] = useState<Overflow>(FITS)

  useLayoutEffect(() => {
    const el = box.current
    const frame = frameRef.current
    if (!el || !frame) return
    let raf = 0
    // A change of size can change the fit step. A scroll only moves the fades.
    let resized = true
    const measure = () => {
      raf = 0
      if (resized && fit) chooseStep(frame, el, fit)
      resized = false
      const max = el.scrollWidth - el.clientWidth
      const wide = max > 1
      const next = { wide, left: wide && el.scrollLeft > 1, right: wide && el.scrollLeft < max - 1 }
      setOver((o) => (o.wide === next.wide && o.left === next.left && o.right === next.right ? o : next))
    }
    const schedule = (sizeChanged: boolean) => {
      if (sizeChanged) resized = true
      if (!raf) raf = requestAnimationFrame(measure)
    }
    measure()
    const onScroll = () => schedule(false)
    el.addEventListener('scroll', onScroll, { passive: true })
    // The box changes size with the window, and from nothing to its full size
    // when a folded "Show the numbers" view or data dictionary group opens.
    // The table itself changes when the year slider moves.
    const resize = typeof ResizeObserver === 'function' ? new ResizeObserver(() => schedule(true)) : null
    resize?.observe(el)
    if (el.firstElementChild) resize?.observe(el.firstElementChild)
    return () => {
      el.removeEventListener('scroll', onScroll)
      resize?.disconnect()
      if (raf) cancelAnimationFrame(raf)
      setStep(frame, null)
    }
  }, [fit])

  const classes = ['table-frame']
  if (over.wide) classes.push('is-wide')
  if (over.left) classes.push('more-left')
  if (over.right) classes.push('more-right')

  return (
    <div ref={frameRef} className={classes.join(' ')}>
      {over.wide && (
        <p className="table-hint" id={hintId}>
          <span className="table-hint-arrow" aria-hidden="true">
            ↔
          </span>{' '}
          Scroll sideways to see the whole table.
        </p>
      )}
      <div
        ref={box}
        className="table-scroll"
        role="region"
        aria-label={labelledBy ? undefined : label}
        aria-labelledby={labelledBy}
        aria-describedby={over.wide ? hintId : undefined}
        tabIndex={0}
      >
        {children}
      </div>
    </div>
  )
}
