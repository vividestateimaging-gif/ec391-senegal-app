import { useMemo, type ReactNode } from 'react'
import { Link } from 'react-router'
import { chartsFor, loadText } from '../lib/data'
import { splitEmbeds, type Part } from '../lib/embeds'
import { useAsync } from '../lib/hooks'
import { parsePageText, splitIntro, type PageHeading } from '../lib/pageText'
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

/** The "On this page" list: the page's h2 sections. Shown when there are at least two. */
export function PageToc({ items }: { items: PageHeading[] }) {
  if (items.length < 2) return null
  return (
    <nav className="page-toc" aria-labelledby="page-toc-title">
      <p className="page-toc-title" id="page-toc-title">
        On this page
      </p>
      <ol>
        {items.map((h) => (
          <li key={h.id}>
            <a href={`#${h.id}`}>{h.text}</a>
          </li>
        ))}
      </ol>
    </nav>
  )
}

function renderParts(parts: Part[], offset: number, keyPrefix: string) {
  return parts.map((p, i) =>
    p.kind === 'md' ? (
      <Markdown key={`${keyPrefix}-md-${i}`} text={p.text} headingOffset={offset} pageText />
    ) : (
      <ChartById key={`${keyPrefix}-chart-${i}-${p.id}`} id={p.id} />
    ),
  )
}

/**
 * One block of a page: its text from content/<name>.md (if the file exists)
 * and every chart whose "section" belongs to the block. Charts placed in the
 * text with [[chart:id]] appear there. The others follow the text.
 *
 * With titleFromText (the first block of a section page), the text's leading
 * "# " heading is the page title, so it is left out here and the "## "
 * headings become the page's h2 sections. The From class box sits after the
 * text's opening paragraphs, right before its first heading.
 */
export function PageBlockView({
  block,
  emptyText,
  withClassLinks = true,
  titleFromText = false,
}: {
  block: PageBlock
  emptyText?: string
  withClassLinks?: boolean
  titleFromText?: boolean
}) {
  const { index } = useSiteData()
  const charts = useMemo(() => chartsFor(index, block.sections), [index, block.sections])
  const hasText = !!index?.content.includes(block.content)
  const text = useAsync(
    () => (hasText ? loadText(`content/${block.content}.md`) : Promise.resolve(null)),
    [hasText, block.content],
  )
  const body = text.status === 'ready' && text.value ? (titleFromText ? parsePageText(text.value).body : text.value) : null
  const { introParts, restParts } = useMemo(() => {
    if (!body) return { introParts: [] as Part[], restParts: [] as Part[] }
    const { intro, rest } = splitIntro(body)
    return {
      introParts: intro.trim() ? splitEmbeds(intro) : [],
      restParts: rest.trim() ? splitEmbeds(rest) : [],
    }
  }, [body])
  const placed = new Set([...introParts, ...restParts].flatMap((p) => (p.kind === 'chart' ? [p.id] : [])))
  const rest = charts.filter((c) => !placed.has(c.id))
  const headingId = `${block.id}-heading`
  const empty = !hasText && charts.length === 0
  const textLoading = hasText && text.status === 'loading'
  const offset = titleFromText ? 0 : 1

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
      {renderParts(introParts, offset, 'intro')}
      {withClassLinks && !textLoading && <FromClass sections={block.sections} />}
      {textLoading && <p className="loading-text">Loading text…</p>}
      {renderParts(restParts, offset, 'rest')}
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
