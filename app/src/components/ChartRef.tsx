// Links to charts cited by id in notes and table cells (see lib/chartRefs.ts).

import { Fragment, useMemo } from 'react'
import { Link, useLocation } from 'react-router'
import { splitChartRefs, useChartHref } from '../lib/chartRefs'

/** A link to a chart. On its own page it only changes the #anchor, so the page does not reload. */
export function ChartRefLink({ id, href }: { id: string; href: string }) {
  const { pathname } = useLocation()
  const samePage = href.startsWith(`${pathname}#`)
  return (
    <Link to={href} className="chart-ref" title={samePage ? 'Go to this chart' : 'Go to this chart on its page'}>
      {id}
    </Link>
  )
}

/** Plain text with the chart ids it cites turned into links. */
export function ChartRefText({ text }: { text: string }) {
  const resolve = useChartHref()
  const parts = useMemo(() => splitChartRefs(text, resolve), [text, resolve])
  if (parts.length === 1 && 'text' in parts[0]) return <>{text}</>
  return (
    <>
      {parts.map((p, i) =>
        'id' in p ? <ChartRefLink key={i} id={p.id} href={p.href} /> : <Fragment key={i}>{p.text}</Fragment>,
      )}
    </>
  )
}
