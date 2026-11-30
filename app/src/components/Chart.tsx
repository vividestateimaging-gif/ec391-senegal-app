// Renders any chart file that follows charts/SCHEMA.md: line, bar,
// stacked_bar, scatter, heatmap (with an optional year slider), radar, table
// and treemap. Every card has one layout: the question it answers, the title,
// the plot, the takeaway right under the chart, the rank line, the pending
// clearance line (never folded), the footnote's first sentence (never
// folded, DECISIONS.md G3.15) and one short line with the units and the
// first source. One toggle under it holds the full footnote, every source
// with its link and retrieval date, the numbers as a table and the chart
// file. Folded text stays in the page (a native details element), so search
// and screen readers still find it, and it opens for print. A file that
// breaks the schema shows a visible error box instead of a chart.

import { useCallback, useEffect, useId, useMemo, useRef, useState } from 'react'
import { useLocation } from 'react-router'
import { loadJson } from '../lib/data'
import { buildFigure, sortedFrameKeys, startFrame, type EventKeyItem } from '../lib/figure'
import { formatDate, listValues } from '../lib/format'
import { splitNoteLead } from '../lib/noteLead'
import { NO_WORLD_RANK, rankWords } from '../lib/rank'
import { useAsync, useMediaQuery } from '../lib/hooks'
import { pendingNotes } from '../lib/pending'
import { assignStyles, focusName, regionName, seriesKey, type StyleInput } from '../lib/peers'
import { useSiteData } from '../lib/useSiteData'
import { SERIES_TYPES, type ChartIndexEntry, type ChartSpec, type Rank } from '../lib/types'
import { isObj, validateChart } from '../lib/validate'
import { ChartError } from './ChartError'
import { ChartLegend } from './ChartLegend'
import { ChartRefText, PendingText } from './ChartRef'
import { DataTable, TableView } from './DataTable'
import { usePeerSelection } from '../lib/peerSelection'
import { PeerSwitcher } from './PeerSwitcher'
import { PlotlyFigure, type PlotState } from './PlotlyFigure'
import { YearSlider } from './YearSlider'

/** Loads one chart file listed in the site index and renders it. */
export function ChartLoader({ entry }: { entry: ChartIndexEntry }) {
  const state = useAsync(() => loadJson(entry.file), [entry.file])
  if (state.status === 'loading') {
    return (
      <figure className="chart chart-loading" id={`chart-${entry.id}`} data-state="loading" aria-busy="true">
        <p className="chart-loading-text">Loading chart…</p>
      </figure>
    )
  }
  if (state.status === 'error') {
    return <ChartError id={entry.id} sourcePath={entry.source} errors={[state.error]} />
  }
  return <Chart raw={state.value} entry={entry} />
}

/** Renders a chart by id (used by the [[chart:id]] marker in page text). */
export function ChartById({ id }: { id: string }) {
  const { index } = useSiteData()
  const entry = index?.charts.find((c) => c.id === id)
  if (!entry) {
    return (
      <ChartError
        id={id}
        errors={[`No chart with the id '${id}' is in the site index. Check the id in the page text and that charts/${id}.json exists.`]}
      />
    )
  }
  return <ChartLoader entry={entry} />
}

/** Validates a parsed chart file, then draws it or shows the error box. */
export function Chart({ raw, entry }: { raw: unknown; entry?: ChartIndexEntry }) {
  const result = useMemo(() => validateChart(raw, entry?.id), [raw, entry?.id])
  if (!result.ok) {
    const id = entry?.id ?? (isObj(raw) && typeof raw.id === 'string' ? raw.id : 'unknown')
    return <ChartError id={id} sourcePath={entry?.source} errors={result.errors} />
  }
  return <ValidChart chart={result.chart} warnings={result.warnings} entry={entry} />
}

function seriesOf(chart: ChartSpec): StyleInput[] | null {
  if (chart.type === 'radar') return chart.data.series
  if (SERIES_TYPES.includes(chart.type)) return (chart.data as { series: StyleInput[] }).series
  return null
}

function ValidChart({ chart, warnings, entry }: { chart: ChartSpec; warnings: string[]; entry?: ChartIndexEntry }) {
  const { peers } = useSiteData()
  const narrow = useMediaQuery('(max-width: 640px)')
  // Phones under 360px wide (320px screens) give long axis titles less room.
  const small = useMediaQuery('(max-width: 359px)')
  const titleId = useId()
  const figRef = useRef<HTMLElement>(null)
  const location = useLocation()
  const isMock = chart.mock === true || entry?.mock === true

  const seriesList = useMemo(() => seriesOf(chart), [chart])
  // The chart's own words: countries they name start selected in the switcher.
  const ownWords = [chart.title, chart.subtitle ?? '', chart.takeaway].join(' ')
  const { selection, skip } = usePeerSelection(seriesList, chart.peer_switcher === true, peers, ownWords)
  const isVisible = selection?.isVisible
  const dynamic = selection?.dynamic

  const frameKeys = useMemo(
    () => (chart.type === 'heatmap' && chart.year_slider === true && chart.data.frames ? sortedFrameKeys(chart) : []),
    [chart],
  )
  // The slider opens on the year the takeaway describes (else the main matrix, else the last year).
  const start = useMemo(
    () => (chart.type === 'heatmap' && frameKeys.length ? startFrame(chart, frameKeys) : { index: 0, fromTakeaway: false }),
    [chart, frameKeys],
  )
  const [frameIdx, setFrameIdx] = useState(start.index)
  const frameKey = frameKeys.length ? frameKeys[Math.min(frameIdx, frameKeys.length - 1)] : null

  // Styles are worked out over every series (drawn or not), so a line keeps
  // its color and style while the switcher adds or removes other countries.
  const styled = useMemo(() => {
    if (!seriesList) return undefined
    const visible = seriesList.map((s) => !isVisible || isVisible(s))
    const marks = chart.type === 'bar' || chart.type === 'stacked_bar' ? 'bar' : 'line'
    const styles = assignStyles(seriesList, peers, { visible, dynamic, marks })
    return seriesList.map((_, index) => index).filter((i) => visible[i]).map((index) => ({ index, style: styles[index] }))
  }, [seriesList, isVisible, dynamic, peers, chart.type])

  const figure = useMemo(
    () => (chart.type === 'table' ? null : buildFigure(chart, { narrow, small: narrow && small, series: styled, frameKey })),
    [chart, narrow, small, styled, frameKey],
  )

  const [plotState, setPlotState] = useState<PlotState>('loading')
  const state = chart.type === 'table' ? 'ready' : plotState

  const colorOf = useCallback(
    (key: string) => {
      if (!styled || !seriesList) return undefined
      return styled.find((s) => seriesKey(seriesList[s.index]) === key)?.style.color
    },
    [styled, seriesList],
  )

  useEffect(() => {
    if (warnings.length) console.warn(`Chart ${chart.id}: ${warnings.join(' | ')}`)
  }, [warnings, chart.id])

  // For chart authors: a file asked for the switcher but the chart draws better without one.
  useEffect(() => {
    if (skip) console.info(`Chart ${chart.id}: peer_switcher is true but no country picker is shown, because ${skip}.`)
  }, [skip, chart.id])

  useEffect(() => {
    if (styled?.some((s) => s.style.overflow)) {
      console.warn(`Chart ${chart.id}: more than 8 colored series. Extra series are gray. Use fewer series or split the chart.`)
    }
  }, [styled, chart.id])

  // A link to #chart-<id> scrolls here, again once the chart is drawn, since
  // charts above it may change height while they load.
  useEffect(() => {
    if (location.hash === `#chart-${chart.id}`) figRef.current?.scrollIntoView({ block: 'start' })
  }, [location.hash, chart.id, state])

  const pending = useMemo(() => pendingNotes(chart.pending_clearance), [chart.pending_clearance])
  // The footnote's first sentence shows on the card, the whole note in the fold.
  const note = useMemo(() => splitNoteLead(chart.note), [chart.note])
  const sourceCount = chart.sources.length
  // Only the question numbers of the page ("2.7") are shown, in order.
  // Checklist ids such as G2 or X2 are internal (Gate 2, D11).
  const questions = useMemo(
    () =>
      chart.rubric_rows
        .filter((r) => /^\d+\.\d+$/.test(r))
        .sort((a, b) => {
          const [a1, a2] = a.split('.').map(Number)
          const [b1, b2] = b.split('.').map(Number)
          return a1 - b1 || a2 - b2
        }),
    [chart.rubric_rows],
  )

  return (
    <figure
      ref={figRef}
      className={`chart chart-type-${chart.type}${isMock ? ' is-mock' : ''}`}
      id={`chart-${chart.id}`}
      data-state={state}
      aria-labelledby={titleId}
    >
      {isMock && (
        <p className="mock-badge">
          <span className="mock-badge-icon" aria-hidden="true">
            !
          </span>
          <strong>MOCK CHART.</strong> Invented numbers for testing the website. Not real data.
        </p>
      )}
      <header className="chart-head">
        {questions.length > 0 && (
          <p className="chart-questions">
            Answers {questions.length > 1 ? 'questions' : 'question'} {listValues(questions)}
          </p>
        )}
        <h3 className="chart-title" id={titleId}>
          {chart.title}
        </h3>
        {chart.subtitle && <p className="chart-subtitle">{chart.subtitle}</p>}
      </header>

      {selection && (
        // Folded on every screen: a page such as /macro has a dozen comparison
        // charts, and open pickers would push each plot down by about 300px.
        // The summary line still names the countries shown and offers the change.
        <PeerSwitcher selection={selection} focusName={focusName(peers)} colorOf={colorOf} defaultOpen={false} />
      )}
      {frameKeys.length > 1 && (
        <YearSlider years={frameKeys} index={frameIdx} onChange={setFrameIdx} anchor={start.fromTakeaway ? start.index : null} />
      )}

      {chart.type === 'table' ? (
        <DataTable
          columns={chart.data.columns}
          rows={chart.data.rows}
          caption={`${chart.title}. Values in ${chart.units}.`}
          linkChartRefs
          fit="card"
        />
      ) : (
        figure && (
          <>
            {figure.htmlLegend.length > 0 && <ChartLegend items={figure.htmlLegend} />}
            <PlotlyFigure
              data={figure.data}
              layout={figure.layout}
              config={figure.config}
              height={figure.height}
              ariaLabel={figure.ariaLabel}
              onState={setPlotState}
            />
            {(figure.prelimNote || figure.zeroNote || figure.eventKey.length > 0) && (
              <ChartKey prelimNote={figure.prelimNote} zeroNote={figure.zeroNote} events={figure.eventKey} />
            )}
          </>
        )
      )}

      <p className="chart-takeaway">
        <span className="chart-label">Takeaway.</span> <PendingText text={chart.takeaway} />
      </p>
      {chart.rank && <RankLine rank={chart.rank} region={regionName(peers)} />}

      <div className="chart-foot">
        {pending.length > 0 && (
          // Never folded (DECISIONS.md G1.6, G1.8, G1.9): the reader sees it on every card that has one.
          <p className="chart-pending">
            <span className="pending-badge">Pending clearance</span>
            <span className="sr-only">:</span> {pending.join(' ')}
          </p>
        )}
        {/* Her rule is footnotes on the figure: the first sentence is never folded (G3.15). */}
        <p className="chart-note chart-note-lead">
          <span className="chart-label">Note:</span> <ChartRefText text={note.lead} />
        </p>
        <p className="chart-brief">
          <span className="chart-units">
            <span className="chart-label">Units:</span> {withStop(chart.units)}
          </span>{' '}
          {sourceCount > 0 && (
            <span className="chart-source-short">
              <span className="chart-label">{sourceCount > 1 ? 'Sources:' : 'Source:'}</span>{' '}
              <a href={chart.sources[0].url} target="_blank" rel="noopener noreferrer">
                {chart.sources[0].name}
              </a>
              {sourceCount > 1 ? ` and ${sourceCount - 1} more.` : '.'}
            </span>
          )}
        </p>
        <details className="chart-more">
          <summary>
            <span className="chart-more-label">{foldLabel(sourceCount, !!figure, !!note.rest)}</span>
          </summary>
          <div className="chart-more-body">
            {note.rest && (
              <p className="chart-note chart-note-full">
                <span className="chart-label">Full note:</span> <ChartRefText text={chart.note} />
              </p>
            )}
            <div className="chart-sources">
              <p className="chart-sources-head">
                <span className="chart-label">{sourceCount > 1 ? 'Sources:' : 'Source:'}</span>
              </p>
              <ul className="chart-source-list">
                {chart.sources.map((s, i) => (
                  <li key={i} className="chart-source">
                    <a href={s.url} target="_blank" rel="noopener noreferrer">
                      {s.name}
                    </a>
                    , retrieved {formatDate(s.retrieved)}.
                  </li>
                ))}
              </ul>
            </div>
            {figure && (
              <TableView
                chartId={chart.id}
                columns={figure.table.columns}
                rows={figure.table.rows}
                caption={figure.table.caption}
                extra={figure.eventsTable}
              />
            )}
            <p className="chart-meta">
              Chart file <code>{entry?.source ?? `charts/${chart.id}.json`}</code>, made by <ScriptRef path={chart.script} />.
            </p>
          </div>
        </details>
      </div>
    </figure>
  )
}

/** "percent of GDP" becomes "percent of GDP." so the units and the source read as two sentences on one line. */
function withStop(text: string): string {
  const t = text.trim()
  return /[.!?]$/.test(t) ? t : `${t}.`
}

/**
 * The label of the one toggle under a card: "Full note, all 3 sources and the
 * numbers". A note that is one sentence already shows in full on the card, so
 * its label starts with the sources ("All 3 sources and the numbers").
 */
function foldLabel(sources: number, numbers: boolean, moreNote: boolean): string {
  const parts = [sources > 1 ? `all ${sources} sources` : 'source details']
  if (moreNote) parts.unshift('Full note')
  if (numbers) parts.push('the numbers')
  const text = parts.length === 1 ? parts[0] : `${parts.slice(0, -1).join(', ')} and ${parts[parts.length - 1]}`
  return text.charAt(0).toUpperCase() + text.slice(1)
}

/**
 * The key under a chart: what the lighter preliminary marks mean, which parts
 * of a stacked bar are 0 (they have no height), and the numbered events with
 * their dates.
 */
function ChartKey({
  prelimNote,
  zeroNote,
  events,
}: {
  prelimNote: string | null
  zeroNote: string | null
  events: EventKeyItem[]
}) {
  return (
    <div className="chart-key">
      {prelimNote && <p className="chart-key-prelim">{prelimNote}</p>}
      {zeroNote && <p className="chart-key-zero">{zeroNote}</p>}
      {events.length > 0 && (
        <>
          <p className="chart-key-title">Events marked on the chart</p>
          <ol className="chart-events">
            {events.map((e) => (
              <li key={e.n} className={e.optional ? 'is-optional' : undefined}>
                <span className="event-badge">{e.n}</span>
                <span>
                  {e.label}
                  {e.date && <span className="event-date"> ({e.date})</span>}
                </span>
              </li>
            ))}
          </ol>
        </>
      )}
    </div>
  )
}

function RankLine({ rank, region }: { rank: Rank; region: string }) {
  const words = rankWords(rank, region)
  if (!words) return null
  return (
    <p className="chart-rank">
      <span className="chart-label">{words.label}</span> {words.places}
      {words.regionalOnly && ` ${NO_WORLD_RANK}`}
    </p>
  )
}

function ScriptRef({ path }: { path: string }) {
  const repo = (import.meta.env.VITE_REPO_URL ?? '').replace(/\/+$/, '')
  if (!repo) return <code>{path}</code>
  return (
    <a href={`${repo}/blob/main/${path}`} target="_blank" rel="noopener noreferrer">
      <code>{path}</code>
    </a>
  )
}
