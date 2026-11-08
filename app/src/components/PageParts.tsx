import { useMemo, type ReactNode } from 'react'
import { Link } from 'react-router'
import { chartsFor, loadText } from '../lib/data'
import { splitEmbeds } from '../lib/embeds'
import { useAsync } from '../lib/hooks'
import { READING_ORDER, type PageBlock } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'
import { ChartById, ChartLoader } from './Chart'
import { FromClass } from './FromClass'
import { Markdown } from './Markdown'

export function PageHeader({ kicker, title, lead }: { kicker: string; title: string; lead?: string }) {
  return (
    <header className="page-header">
      <p className="page-kicker">{kicker}</p>
      <h1 className="page-title">{title}</h1>
      {lead && <p className="page-lead">{lead}</p>}
    </header>
  )
}

export function Placeholder({ children }: { children: ReactNode }) {
  return <p className="placeholder">{children}</p>
}

/**
 * One block of a page: its text from content/<name>.md (if the file exists)
 * and every chart whose "section" belongs to the block. Charts placed in the
 * text with [[chart:id]] appear there. The others follow the text.
 */
export function PageBlockView({
  block,
  emptyText,
  withClassLinks = true,
}: {
  block: PageBlock
  emptyText?: string
  withClassLinks?: boolean
}) {
  const { index } = useSiteData()
  const charts = useMemo(() => chartsFor(index, block.sections), [index, block.sections])
  const hasText = !!index?.content.includes(block.content)
  const text = useAsync(
    () => (hasText ? loadText(`content/${block.content}.md`) : Promise.resolve(null)),
    [hasText, block.content],
  )
  const parts = useMemo(() => (text.status === 'ready' && text.value ? splitEmbeds(text.value) : []), [text])
  const placed = new Set(parts.flatMap((p) => (p.kind === 'chart' ? [p.id] : [])))
  const rest = charts.filter((c) => !placed.has(c.id))
  const headingId = `${block.id}-heading`
  const empty = !hasText && charts.length === 0

  return (
    <section
      className={`page-block${block.heading ? ' has-heading' : ''}`}
      id={block.id}
      aria-labelledby={block.heading ? headingId : undefined}
      data-content={hasText ? block.content : undefined}
    >
      {block.heading && (
        <h2 className="block-heading" id={headingId}>
          {block.heading}
        </h2>
      )}
      {withClassLinks && <FromClass sections={block.sections} />}
      {hasText && text.status === 'loading' && <p className="loading-text">Loading text…</p>}
      {parts.map((p, i) =>
        p.kind === 'md' ? <Markdown key={`md-${i}`} text={p.text} /> : <ChartById key={`chart-${i}-${p.id}`} id={p.id} />,
      )}
      {rest.length > 0 && (
        <div className="chart-list">
          {rest.map((e) => (
            <ChartLoader key={e.id} entry={e} />
          ))}
        </div>
      )}
      {empty && (
        <Placeholder>{emptyText ?? 'This part of the site is still being built. Its text and charts will appear here.'}</Placeholder>
      )}
    </section>
  )
}

export function PrevNext({ path }: { path: string }) {
  const i = READING_ORDER.findIndex((p) => p.path === path)
  if (i < 0) return null
  const prev = READING_ORDER[i - 1]
  const next = READING_ORDER[i + 1]
  return (
    <nav className="prev-next" aria-label="Previous and next page">
      {prev && (
        <Link className="pn pn-prev" to={prev.path}>
          <span className="pn-dir">Previous</span>
          <span className="pn-label">{prev.label}</span>
        </Link>
      )}
      {next && (
        <Link className="pn pn-next" to={next.path}>
          <span className="pn-dir">Next</span>
          <span className="pn-label">{next.label}</span>
        </Link>
      )}
    </nav>
  )
}
