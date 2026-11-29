// "Answers by question": every numbered question of the course guidelines
// (1.1 to 9.2), grouped by section, with the heading that answers it on its
// page, the lead chart's rank line and full takeaway, and the charts that
// answer it. Built only from what the pages already show (lib/answers.ts):
// page text headings, chart titles, takeaways, ranks and rubric_rows. No new
// claims or numbers. Site text rule: plain English, no ids, no em dashes, no
// semicolons.

import { useMemo } from 'react'
import { Link } from 'react-router'
import { PendingText } from '../components/ChartRef'
import { PageHeader } from '../components/PageParts'
import { answerRows, useAllOutlines, type AnswerGroup, type AnswerRow } from '../lib/answers'
import { chartHref } from '../lib/chartRefs'
import { loadJson } from '../lib/data'
import { useAsync, usePageTitle } from '../lib/hooks'
import { answersGroupId, METHODS_PATH, PROMPT_LOG_PATH, SECTION_PAGES, shortPageLabel } from '../lib/pages'
import { regionName } from '../lib/peers'
import { NO_WORLD_RANK, rankWords } from '../lib/rank'
import type { SiteIndex } from '../lib/types'
import { useAnchorScroll } from '../lib/useAnchorScroll'
import { useSiteData } from '../lib/useSiteData'
import { isObj } from '../lib/validate'

/** How many chart titles a row lists before "and N more". */
const SHOW_CHARTS = 5

function ChartLinks({ row, index }: { row: AnswerRow; index: SiteIndex }) {
  const shown = row.charts.slice(0, SHOW_CHARTS)
  const more = row.charts.length - shown.length
  return (
    <div className="answer-charts">
      <span className="chart-label">{row.charts.length > 1 ? 'Charts:' : 'Chart:'}</span>{' '}
      <ul className="answer-chart-list">
        {shown.map((c) => {
          const href = chartHref(c.id, index)
          return <li key={c.id}>{href ? <Link to={href}>{c.title ?? c.id}</Link> : (c.title ?? c.id)}</li>
        })}
      </ul>
      {more > 0 && <span className="answer-more"> and {more} more on the page</span>}
    </div>
  )
}

function Row({ row, index, takeaway, region }: { row: AnswerRow; index: SiteIndex; takeaway: string | null; region: string }) {
  const words = row.lead?.rank ? rankWords(row.lead.rank, region) : null
  return (
    <li className="answer-row" data-question={row.question}>
      <h3 className="answer-q">
        <Link to={row.href}>{row.heading}</Link>
      </h3>
      {words && (
        <p className="answer-rank">
          <span className="chart-label">{words.label}</span> {words.places}
          {words.regionalOnly && ` ${NO_WORLD_RANK}`}
        </p>
      )}
      {takeaway && (
        <p className="answer-takeaway">
          <span className="chart-label">Takeaway.</span> <PendingText text={takeaway} />
        </p>
      )}
      {row.charts.length > 0 ? (
        <ChartLinks row={row} index={index} />
      ) : (
        <p className="answer-none">
          No chart for this question. <Link to={row.href}>The answer is in the page text.</Link>
        </p>
      )}
    </li>
  )
}

export function AnswersPage() {
  usePageTitle('Answers by question')
  const { index, peers, status } = useSiteData()
  const outlines = useAllOutlines()
  const groups: AnswerGroup[] | null = useMemo(() => {
    if (!index || !outlines) return null
    return SECTION_PAGES.map((page) => {
      const outline = outlines.get(page.key)
      return { page, rows: outline ? answerRows(index, page, outline) : [] }
    })
  }, [index, outlines])

  // The lead charts' takeaways, in full, from their chart files (already cached when a page was visited).
  const leads = groups ? [...new Set(groups.flatMap((g) => g.rows.flatMap((r) => (r.lead ? [r.lead.file] : []))))] : []
  const files = useAsync(
    () => Promise.all(leads.map((f) => loadJson(f).catch(() => null))),
    [leads.join('|')],
  )
  const takeaways = useMemo(() => {
    const out = new Map<string, string>()
    if (files.status !== 'ready') return out
    leads.forEach((f, i) => {
      const raw = files.value[i]
      if (isObj(raw) && typeof raw.takeaway === 'string') out.set(f, raw.takeaway)
    })
    return out
    // `leads` is derived from `groups` and listed through its joined key in useAsync.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [files])
  const ready = !!groups && files.status !== 'loading'
  useAnchorScroll(ready)
  const region = regionName(peers)

  return (
    <article className="page page-answers">
      <PageHeader
        kicker="Rubric map"
        title="Answers by question"
        lead="Every numbered question from the course guidelines, with the place on the site that answers it. Each row gives the lead chart's rank and takeaway and links to the charts for that question."
      />
      <nav className="toc" aria-label="Sections">
        <ul>
          {SECTION_PAGES.map((p) => (
            <li key={p.key}>
              <a href={`#${answersGroupId(p)}`}>{shortPageLabel(p)}</a>
            </li>
          ))}
        </ul>
      </nav>
      {(status === 'loading' || (status === 'ready' && !ready)) && <p className="loading-text">Loading…</p>}
      {index &&
        groups?.map((g) => (
          <section key={g.page.key} className="answers-group" id={answersGroupId(g.page)} aria-labelledby={`${answersGroupId(g.page)}-title`}>
            <h2 id={`${answersGroupId(g.page)}-title`} className="answers-group-title">
              <Link to={g.page.path}>{shortPageLabel(g.page)}</Link>
            </h2>
            <ol className="answer-list">
              {g.rows.map((r) => (
                <Row key={r.question} row={r} index={index} takeaway={r.lead ? (takeaways.get(r.lead.file) ?? null) : null} region={region} />
              ))}
            </ol>
          </section>
        ))}
      <section className="answers-group answers-more" aria-labelledby="answers-more-title">
        <h2 id="answers-more-title" className="answers-group-title">
          Also on this site
        </h2>
        <ul>
          <li>
            <Link to={METHODS_PATH}>Methods</Link>: every source, every formula and how ranks are counted.
          </li>
          <li>
            <Link to={PROMPT_LOG_PATH}>Prompt Log</Link>: our prompts and how we checked AI output.
          </li>
        </ul>
      </section>
    </article>
  )
}
