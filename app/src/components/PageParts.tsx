import { createElement, useMemo, useState, type ReactNode } from 'react'
import { Link, useLocation } from 'react-router'
import { chartsFor, loadText } from '../lib/data'
import { chartIdsIn, splitBoxes, splitEmbeds, splitFolds, type Part } from '../lib/embeds'
import { useAsync, useMediaQuery } from '../lib/hooks'
import { liftFirstHeading, parsePageText, slugify, splitIntro, type PageHeading } from '../lib/pageText'
import { isFoldedSection, MORE_DETAIL_CHARTS, READING_ORDER, type PageBlock } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'
import { ChartById, ChartLoader } from './Chart'
import { ChartFold } from './ChartFold'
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
 * The "On this page" list: the page's h2 sections. Shown when there are at
 * least two. Beside a question sits the rank line of the chart that leads its
 * answer (lib/answers.ts), outside the link, in the card's own words. On a
 * phone it starts folded to one line ("On this page, 8 parts"), so the first
 * question is near the top of the first screen.
 */
export function PageToc({ items, ranks }: { items: PageHeading[]; ranks?: Map<string, string> }) {
  const phone = useMediaQuery('(max-width: 640px)')
  if (items.length < 2) return null
  const list = (
    <ol>
      {items.map((h) => (
        <li key={h.id}>
          <a href={`#${h.id}`}>{h.text}</a>
          {ranks?.get(h.id) && <span className="toc-rank">{ranks.get(h.id)}</span>}
        </li>
      ))}
    </ol>
  )
  return (
    <nav className="page-toc" aria-labelledby="page-toc-title">
      {phone ? (
        <details className="page-toc-fold">
          <summary>
            <span className="page-toc-title" id="page-toc-title">
              On this page
            </span>
            <span className="page-toc-count">{items.length} parts</span>
          </summary>
          {list}
        </details>
      ) : (
        <>
          <p className="page-toc-title" id="page-toc-title">
            On this page
          </p>
          {list}
        </>
      )}
    </nav>
  )
}

/** A sub-heading and its paragraph as a box (a block's `boxes` in lib/pages.ts). */
function TextBox({ title, depth, text, offset }: { title: string; depth: number; text: string; offset: number }) {
  const id = slugify(title)
  const tag = `h${Math.min(6, Math.max(2, depth + offset))}`
  return (
    <aside className="text-box" id={id} aria-labelledby={`${id}-title`}>
      {createElement(tag, { className: 'text-box-title', id: `${id}-title` }, title)}
      <Markdown text={text} headingOffset={offset} pageText />
    </aside>
  )
}

/**
 * Page text parts in order: Markdown, boxes, folded sections and placed
 * charts. `idUpTo` is the deepest heading level with an anchor id. With
 * `drawCharts` false (inside a fold that has never been opened) placed charts
 * wait, except "More detail" charts, which have their own fold.
 */
export function renderParts(parts: Part[], offset: number, keyPrefix: string, idUpTo = 2, drawCharts = true): ReactNode[] {
  return parts.map((p, i) => {
    if (p.kind === 'md') {
      return <Markdown key={`${keyPrefix}-md-${i}`} text={p.text} headingOffset={offset} pageText idUpTo={idUpTo} />
    }
    if (p.kind === 'box') {
      return <TextBox key={`${keyPrefix}-box-${i}`} title={p.title} depth={p.depth} text={p.text} offset={offset} />
    }
    if (p.kind === 'fold') {
      return (
        <TextFold key={`${keyPrefix}-fold-${i}`} title={p.title} depth={p.depth} parts={p.parts} offset={offset} keyPrefix={`${keyPrefix}-fold-${i}`} />
      )
    }
    if (!drawCharts && !MORE_DETAIL_CHARTS.has(p.id)) return null
    return <PlacedChart key={`${keyPrefix}-chart-${i}-${p.id}`} id={p.id} />
  })
}

/** The element id an address points to ("#chart-s3-openness" gives "chart-s3-openness"), or null. */
function hashTarget(hash: string): string | null {
  if (hash.length < 2) return null
  try {
    return decodeURIComponent(hash.slice(1))
  } catch {
    return hash.slice(1)
  }
}

/**
 * A page section folded under its heading ("A note on the data",
 * lib/pages.ts FOLDED_SECTION), closed at first (DECISIONS.md G3.17). It is a
 * native details element, so the heading line works with the keyboard (Tab,
 * then Enter or Space) and tells screen readers whether it is open. The
 * heading keeps its anchor id, so "On this page" and the side navigation
 * still find it, and the text stays in the page for the browser's find. A
 * link to the heading or to a chart inside opens the fold. Charts inside are
 * drawn once it has been opened, because Plotly needs a visible box.
 */
function TextFold({
  title,
  depth,
  parts,
  offset,
  keyPrefix,
}: {
  title: string
  depth: number
  parts: Part[]
  offset: number
  keyPrefix: string
}) {
  const id = slugify(title)
  const target = hashTarget(useLocation().hash)
  const charts = useMemo(() => chartIdsIn(parts), [parts])
  const linked = !!target && (target === id || charts.some((c) => target === `chart-${c}` || target === `fold-${c}`))
  const [open, setOpen] = useState(linked)
  const [drawn, setDrawn] = useState(linked)
  // A new link to the heading or a chart inside opens the fold. The state
  // follows the address during render, as React advises, not in an effect.
  const [seenTarget, setSeenTarget] = useState(target)
  if (target !== seenTarget) {
    setSeenTarget(target)
    if (linked) {
      setOpen(true)
      setDrawn(true)
    }
  }

  const tag = `h${Math.min(6, Math.max(2, depth + offset))}`
  return (
    <details
      className="text-fold"
      open={open}
      onToggle={(e) => {
        const isOpen = e.currentTarget.open
        setOpen(isOpen)
        if (isOpen) setDrawn(true)
      }}
    >
      <summary>
        {createElement(tag, { className: 'text-fold-title', id }, title)}
        <span className="text-fold-hint" aria-hidden="true">
          {open ? 'Hide' : 'Show'}
        </span>
      </summary>
      <div className="text-fold-body">{renderParts(parts, offset, keyPrefix, 2, drawn)}</div>
    </details>
  )
}

/** A chart placed in the text: drawn in place, or behind a "More detail" line for a cross-check chart. */
function PlacedChart({ id }: { id: string }) {
  const { index } = useSiteData()
  if (!MORE_DETAIL_CHARTS.has(id)) return <ChartById id={id} />
  const title = index?.charts.find((c) => c.id === id)?.title ?? id
  return (
    <ChartFold id={id} title={title}>
      <ChartById id={id} />
    </ChartFold>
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
 *
 * A later block with headingFromText (gravity on page 3) shows its text's
 * first "## " heading as the block heading, and the From class box takes
 * that heading's place in the text. Sub-headings listed in `boxes` show as a
 * box with the paragraph under them.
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
  const { introParts, restParts, liftedHeading } = useMemo(() => {
    if (!body) return { introParts: [] as Part[], restParts: [] as Part[], liftedHeading: null }
    const lifted = block.headingFromText ? liftFirstHeading(body) : null
    const { intro, rest } = lifted?.heading ? { intro: lifted.before, rest: lifted.after } : splitIntro(body)
    const inner = (md: string) => splitBoxes(splitEmbeds(md), block.boxes)
    // "## A note on ..." sections are folded under their heading.
    const parts = (md: string) => (md.trim() ? splitFolds(md, isFoldedSection, inner) : [])
    return { introParts: parts(intro), restParts: parts(rest), liftedHeading: lifted?.heading ?? null }
  }, [body, block.headingFromText, block.boxes])
  const placed = new Set(chartIdsIn([...introParts, ...restParts]))
  const rest = charts.filter((c) => !placed.has(c.id))
  const headingId = `${block.id}-heading`
  const empty = !hasText && charts.length === 0
  const textLoading = hasText && text.status === 'loading'
  const offset = titleFromText ? 0 : 1
  // Wait for the text before showing a heading it may replace, so the heading does not flicker.
  const heading = block.headingFromText && textLoading ? null : (liftedHeading ?? block.heading ?? null)

  return (
    <section
      className={`page-block${heading ? ' has-heading' : ''}`}
      id={block.id}
      aria-labelledby={heading ? headingId : undefined}
      data-content={hasText ? block.content : undefined}
    >
      {heading && (
        <h2 className="block-heading" id={headingId}>
          {heading}
        </h2>
      )}
      {renderParts(introParts, offset, 'intro')}
      {withClassLinks && !textLoading && <FromClass sections={block.sections} level={heading ? 3 : 2} />}
      {textLoading && <p className="loading-text">Loading text…</p>}
      {renderParts(restParts, offset, 'rest')}
      {rest.length > 0 && (
        <div className="chart-list">
          {rest.map((e) =>
            MORE_DETAIL_CHARTS.has(e.id) ? (
              <ChartFold key={e.id} id={e.id} title={e.title ?? e.id}>
                <ChartLoader entry={e} />
              </ChartFold>
            ) : (
              <ChartLoader key={e.id} entry={e} />
            ),
          )}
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
