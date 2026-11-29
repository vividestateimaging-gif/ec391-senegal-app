// Links to charts cited by id in notes and table cells (see lib/chartRefs.ts),
// and the "(pending clearance)" marks in chart text (lib/pending.ts).

import { Fragment, useMemo } from 'react'
import { Link, useLocation } from 'react-router'
import { chartRefTooltip, splitChartRefs, useChartHref, useChartTitle } from '../lib/chartRefs'
import { splitPendingMarks } from '../lib/pending'

/** A link to a chart. On its own page it only changes the #anchor, so the page does not reload. */
export function ChartRefLink({ id, href }: { id: string; href: string }) {
  const { pathname } = useLocation()
  const titleOf = useChartTitle()
  const samePage = href.startsWith(`${pathname}#`)
  return (
    <Link to={href} className="chart-ref" title={chartRefTooltip(titleOf(id), samePage)}>
      {id}
    </Link>
  )
}

/**
 * The exact words "(pending clearance)" as a small badge. The words do not
 * change: the brackets stay in the text for screen readers and copying, and
 * the badge shape stands in for them on screen.
 */
export function PendingMark() {
  return (
    <span className="pending-mark">
      <span className="pending-paren">(</span>pending clearance<span className="pending-paren">)</span>
    </span>
  )
}

/** Plain text with every "(pending clearance)" shown as a badge (chart takeaways). */
export function PendingText({ text }: { text: string }) {
  const parts = useMemo(() => splitPendingMarks(text), [text])
  if (parts.length === 1 && typeof parts[0] === 'string') return <>{text}</>
  return <>{parts.map((p, i) => (typeof p === 'string' ? <Fragment key={i}>{p}</Fragment> : <PendingMark key={i} />))}</>
}

/**
 * One chart id as a link to its chart (the Methods page). Ids not in the site
 * index stay plain code, so a missing chart never makes a dead link.
 */
export function ChartIdLink({ id }: { id: string }) {
  const resolve = useChartHref()
  const href = resolve(id)
  return href ? <ChartRefLink id={id} href={href} /> : <code>{id}</code>
}

/** Plain text with the chart ids it cites turned into links, and "(pending clearance)" shown as a badge. */
export function ChartRefText({ text }: { text: string }) {
  const resolve = useChartHref()
  const parts = useMemo(() => splitChartRefs(text, resolve), [text, resolve])
  if (parts.length === 1 && 'text' in parts[0]) return <PendingText text={text} />
  return (
    <>
      {parts.map((p, i) =>
        'id' in p ? <ChartRefLink key={i} id={p.id} href={p.href} /> : <PendingText key={i} text={p.text} />,
      )}
    </>
  )
}
