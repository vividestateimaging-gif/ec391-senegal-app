// The box around every table on the site: page text tables, table charts,
// "Show the numbers as a table" views, the Methods data dictionary and the
// All charts index. A table wider than its column scrolls sideways inside
// the box. macOS and phones hide scrollbars until you scroll, so a box that
// scrolls also shows a hint line above the table and a fade on each edge
// that has more to see (styles.css, "Tables"). Both go away when the table
// fits, and come back if the window gets narrower.

import { useId, useLayoutEffect, useRef, useState, type ReactNode } from 'react'

interface Props {
  children: ReactNode
  /** Accessible name of the scroll region, used when no caption names it. */
  label?: string
  /** Id of the element that names the region, such as the table's caption. */
  labelledBy?: string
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

export function TableScroll({ children, label, labelledBy }: Props) {
  const box = useRef<HTMLDivElement>(null)
  const hintId = useId()
  const [over, setOver] = useState<Overflow>(FITS)

  useLayoutEffect(() => {
    const el = box.current
    if (!el) return
    let frame = 0
    const measure = () => {
      frame = 0
      const max = el.scrollWidth - el.clientWidth
      const wide = max > 1
      const next = { wide, left: wide && el.scrollLeft > 1, right: wide && el.scrollLeft < max - 1 }
      setOver((o) => (o.wide === next.wide && o.left === next.left && o.right === next.right ? o : next))
    }
    const schedule = () => {
      if (!frame) frame = requestAnimationFrame(measure)
    }
    measure()
    el.addEventListener('scroll', schedule, { passive: true })
    // The box changes size with the window, and from nothing to its full size
    // when a folded "Show the numbers" view or data dictionary group opens.
    // The table itself changes when the year slider moves.
    const resize = typeof ResizeObserver === 'function' ? new ResizeObserver(schedule) : null
    resize?.observe(el)
    if (el.firstElementChild) resize?.observe(el.firstElementChild)
    return () => {
      el.removeEventListener('scroll', schedule)
      resize?.disconnect()
      if (frame) cancelAnimationFrame(frame)
    }
  }, [])

  const classes = ['table-frame']
  if (over.wide) classes.push('is-wide')
  if (over.left) classes.push('more-left')
  if (over.right) classes.push('more-right')

  return (
    <div className={classes.join(' ')}>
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
