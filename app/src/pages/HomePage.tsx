// Home. The story comes first: right under the title, the five finding
// headings of content/home.md as a numbered strip, each linked to its finding
// further down, the case study marked as the destination. Then the page's
// opening note, "Senegal at a glance" with its three tables as tabs (one shows
// at a time, all stay in the page for search and screen readers), the five
// findings with their charts, and the section cards. The text is shown in its
// own order and words (lib/pageText.ts, splitHomeText). Site text rule: plain
// English, no em dashes, no semicolons.

import { useEffect, useId, useLayoutEffect, useMemo, useRef, useState, type KeyboardEvent } from 'react'
import { Link } from 'react-router'
import { ChartLoader } from '../components/Chart'
import { Markdown } from '../components/Markdown'
import { PageBlockView, renderParts } from '../components/PageParts'
import { PendingBanner, usePagePending } from '../components/PendingBanner'
import { chartsFor, loadText } from '../lib/data'
import { splitEmbeds } from '../lib/embeds'
import { useAsync, usePageTitle } from '../lib/hooks'
import { usePageOutline } from '../lib/pageOutline'
import { ANSWERS_PATH, HOME_PAGE, SECTION_PAGES } from '../lib/pages'
import { splitHomeText, type HomeText, type PageHeading } from '../lib/pageText'
import { useAnchorScroll } from '../lib/useAnchorScroll'
import { useSiteData } from '../lib/useSiteData'

const CASE_STUDY_PATH = SECTION_PAGES.find((p) => p.key === 's9')?.path ?? '/case-study'

/** The five finding headings as a numbered strip, each a link to its finding. */
function StoryStrip({ findings }: { findings: PageHeading[] }) {
  if (findings.length < 2) return null
  return (
    <section className="story-strip" aria-labelledby="story-title">
      <h2 id="story-title" className="story-title">
        The story in {findings.length} findings
      </h2>
      <ol className="story-list">
        {findings.map((f) => {
          const m = /^(\d+)\.\s+(.+)$/.exec(f.text)
          const words = m ? m[2] : f.text
          const destination = /^case study\b/i.test(words)
          return (
            <li key={f.id} className={destination ? 'is-destination' : undefined}>
              <a href={`#${f.id}`} className="story-item">
                <span className="story-num" aria-hidden="true">
                  {m ? m[1] : ''}
                </span>
                <span className="story-text">{words}</span>
              </a>
            </li>
          )
        })}
      </ol>
      <p className="story-actions">
        <Link to={CASE_STUDY_PATH} className="btn btn-primary">
          Read the case study
        </Link>
        <Link to={ANSWERS_PATH} className="btn">
          Answers by question
        </Link>
      </p>
    </section>
  )
}

/** "Senegal at a glance": its parts as tabs. Every panel stays in the page, the others hidden until chosen or found by search. */
function GlanceTabs({ label, tabs }: { label: string; tabs: HomeText['tabs'] }) {
  const [active, setActive] = useState(0)
  const tabRefs = useRef<(HTMLButtonElement | null)[]>([])
  const panelRefs = useRef<(HTMLDivElement | null)[]>([])
  const baseId = useId()

  // Hidden panels use hidden="until-found" where the browser has it, so its
  // find-in-page still reaches their text and opens the tab.
  useLayoutEffect(() => {
    const untilFound = 'onbeforematch' in document.body
    panelRefs.current.forEach((el, i) => {
      if (!el) return
      if (i === active) el.removeAttribute('hidden')
      else el.setAttribute('hidden', untilFound ? 'until-found' : '')
    })
  }, [active, tabs.length])

  useEffect(() => {
    const panels = [...panelRefs.current]
    const handlers = panels.map((_, i) => () => setActive(i))
    panels.forEach((el, i) => el?.addEventListener('beforematch', handlers[i]))
    return () => panels.forEach((el, i) => el?.removeEventListener('beforematch', handlers[i]))
  }, [tabs.length])

  const onKey = (e: KeyboardEvent<HTMLButtonElement>, i: number) => {
    const n = tabs.length
    const next = e.key === 'ArrowRight' ? (i + 1) % n : e.key === 'ArrowLeft' ? (i - 1 + n) % n : e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : -1
    if (next < 0) return
    e.preventDefault()
    setActive(next)
    tabRefs.current[next]?.focus()
  }

  return (
    <div className="glance-tabs">
      <div role="tablist" aria-label={label} className="glance-tablist">
        {tabs.map((t, i) => (
          <button
            key={i}
            ref={(el) => {
              tabRefs.current[i] = el
            }}
            type="button"
            role="tab"
            id={`${baseId}-tab-${i}`}
            aria-selected={i === active}
            aria-controls={`${baseId}-panel-${i}`}
            tabIndex={i === active ? 0 : -1}
            className="glance-tab"
            onClick={() => setActive(i)}
            onKeyDown={(e) => onKey(e, i)}
          >
            {t.title}
          </button>
        ))}
      </div>
      {tabs.map((t, i) => (
        <div
          key={i}
          ref={(el) => {
            panelRefs.current[i] = el
          }}
          role="tabpanel"
          id={`${baseId}-panel-${i}`}
          aria-labelledby={`${baseId}-tab-${i}`}
          className="glance-panel"
          tabIndex={0}
        >
          <Markdown text={t.text} headingOffset={1} pageText idUpTo={3} />
        </div>
      ))}
    </div>
  )
}

/** The home text as one block (the test reads its headings and tables there), laid out from its parts. */
function HomeBlock({ home }: { home: HomeText }) {
  const { index } = useSiteData()
  const block = HOME_PAGE.blocks[0]
  const restParts = useMemo(() => splitEmbeds(home.rest), [home.rest])
  const placed = new Set(restParts.flatMap((p) => (p.kind === 'chart' ? [p.id] : [])))
  const others = chartsFor(index, block.sections).filter((c) => !placed.has(c.id))
  return (
    <section className="page-block" id={block.id} data-content={block.content}>
      <Markdown text={home.glanceIntro} headingOffset={1} pageText idUpTo={3} />
      <GlanceTabs label={home.glanceTitle} tabs={home.tabs} />
      {renderParts(restParts, 1, 'rest', 3)}
      {others.length > 0 && (
        <div className="chart-list">
          {others.map((e) => (
            <ChartLoader key={e.id} entry={e} />
          ))}
        </div>
      )}
    </section>
  )
}

export function HomePage() {
  usePageTitle('')
  const { status, index } = useSiteData()
  const outline = usePageOutline(HOME_PAGE.blocks)
  const pending = usePagePending(HOME_PAGE.blocks, outline)
  const block = HOME_PAGE.blocks[0]
  const hasText = !!index?.content.includes(block.content)
  const text = useAsync(() => (hasText ? loadText(`content/${block.content}.md`) : Promise.resolve(null)), [hasText, block.content])
  const home = useMemo(() => (text.status === 'ready' && text.value ? splitHomeText(text.value) : null), [text])
  useAnchorScroll(status === 'ready' && text.status !== 'loading')

  return (
    <article className="page page-home">
      <header className="page-header home-hero">
        <p className="page-kicker">{HOME_PAGE.kicker}</p>
        <h1 className="page-title">{HOME_PAGE.title}</h1>
        <p className="page-lead">{HOME_PAGE.lead}</p>
      </header>
      {home && <StoryStrip findings={home.findings} />}
      {home && home.note.trim() && <Markdown text={home.note} pageText className="home-note" />}
      {status === 'ready' && <PendingBanner ids={pending} />}

      {status === 'ready' && text.status === 'loading' && <p className="loading-text">Loading text…</p>}
      {status === 'ready' && text.status !== 'loading' &&
        (home ? (
          <HomeBlock home={home} />
        ) : (
          <PageBlockView
            block={block}
            withClassLinks={false}
            emptyText="Senegal at a glance and our five headline findings will appear here."
          />
        ))}

      <section className="section-cards" aria-labelledby="sections-heading">
        <h2 id="sections-heading">Sections</h2>
        <ol className="card-grid">
          {SECTION_PAGES.map((p) => (
            <li key={p.key}>
              <Link to={p.path} className="card">
                <span className="card-kicker">{p.kicker}</span>
                <span className="card-title">{p.title}</span>
                <span className="card-lead">{p.lead}</span>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </article>
  )
}
