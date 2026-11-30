// Turns a validated chart file into a Plotly figure and a matching table view.
// Chart look: thin marks, hairline grid on the value axis only, legend above
// the plot, values first in tooltips, no zoom or drag (so phones can scroll).
//
// Optional chart fields drawn here (app/README.md lists them all):
//   series[].dash          line style ("style": "dashed" also works). In bar charts a dashed
//                          series is a line over the bars.
//   series[].mode          "lines", "markers" or "lines+markers".
//   series[].forecast      outlook series, dotted.
//   series[].preliminary   continues the series with the same iso3 (same color, dotted).
//   preliminary_x          x values drawn lighter: dotted segment and open marker on lines,
//                          lighter hatched bars. With forecast series in the chart, only
//                          those series are marked (s9), otherwise every series (s6).
//   events                 numbered markers on the line (events with a y) or dotted
//                          vertical lines (events without one), with a key and a table.
//   reference_lines        labeled guide lines.
//   x_scale, y_scale       "log" axes. data.zmid puts a heatmap's neutral gray at this value.
//   String x values        "YYYY-MM" months get a date axis. Long category labels wrap.
//
// Zeros and gaps: a value of exactly 0 is data, a null is a gap. A bar of 0
// has no height, so it gets a small "0" at the axis (zeroLabels), and stacked
// bars name their zeros in the key under the chart (zeroSentence). A line keeps
// a 0 as a point at zero, and a value with a gap on each side gets a dot. A
// null still draws nothing.
//
// Phones: long category names of horizontal bars wrap onto short lines, and a
// long x-axis title breaks onto as many lines as it needs to fit beside the
// tick labels (wrapPhoneCategories, fitPhoneXTitle). Wider screens draw as before.

import {
  DIVERGING_SCALE,
  FONT_STACK,
  INK,
  SEQUENTIAL_SCALE,
  SERIES_COLORS,
  withAlpha,
} from './colors'
import { escapePlotly, formatDateText, formatNumber, isYearLike, listValues } from './format'
import { ownDash, type SeriesStyle } from './peers'
import type {
  Cell,
  ChartEvent,
  ChartSpec,
  HeatmapChart,
  Num,
  RadarChart,
  RadarSeries,
  ReferenceLine,
  SeriesChart,
  TableChart,
  TreemapChart,
  XYSeries,
} from './types'

export type PlotObj = Record<string, unknown>

export interface TableModel {
  columns: string[]
  rows: Cell[][]
  caption: string
}

export interface LegendItem {
  name: string
  color: string
  kind: 'line' | 'bar' | 'marker'
  dash: string
  symbol: string | null
}

/** One numbered event in the key under a chart. */
export interface EventKeyItem {
  n: number
  label: string
  date: string | null
  optional: boolean
}

export interface FigureModel {
  data: PlotObj[]
  layout: PlotObj
  config: PlotObj
  height: number
  table: TableModel
  /** The events marked on the chart, as a second table in the table view (or null). */
  eventsTable: TableModel | null
  ariaLabel: string
  /**
   * On phones the legend is drawn as HTML above the chart (it wraps like
   * text). On wider screens this is empty and Plotly draws the legend.
   */
  htmlLegend: LegendItem[]
  /** Numbered events, listed as a key under the chart (empty when no event is numbered). */
  eventKey: EventKeyItem[]
  /** One plain sentence that explains the lighter preliminary marks, or null. */
  prelimNote: string | null
  /** Stacked bars only: the parts that are exactly 0 (they have no height), or null. */
  zeroNote: string | null
}

export interface FigureOptions {
  narrow: boolean
  /** A phone under 360px wide (a 320px screen): long axis titles get that screen's room. */
  small?: boolean
  /** For series and radar charts: the series to draw and their styles, same order. */
  series?: { index: number; style: SeriesStyle }[]
  /** For heatmaps with a year slider: the frame to show. */
  frameKey?: string | null
}

export type PlotChart = Exclude<ChartSpec, TableChart>

const TYPE_LABEL: Record<ChartSpec['type'], string> = {
  line: 'Line chart',
  bar: 'Bar chart',
  stacked_bar: 'Stacked bar chart',
  scatter: 'Scatter chart',
  heatmap: 'Heatmap',
  radar: 'Radar chart',
  table: 'Table',
  treemap: 'Treemap',
}

/** Dark neutral for event markers and badges (not a series color). */
const EVENT_INK = '#3d3c38'
/** Guide lines (events without a y, reference lines). */
const GUIDE = '#8a8983'
/** How strong a preliminary line or bar is compared with the final one. */
const PRELIM_LINE_ALPHA = 0.55
const PRELIM_BAR_ALPHA = 0.4

export function buildFigure(chart: PlotChart, opts: FigureOptions): FigureModel {
  switch (chart.type) {
    case 'line':
    case 'bar':
    case 'stacked_bar':
      return withCommon(chart, opts, buildSeries(chart, opts))
    case 'scatter':
      return withCommon(chart, opts, buildScatter(chart, opts))
    case 'heatmap':
      return withCommon(chart, opts, buildHeatmap(chart, opts))
    case 'radar':
      return withCommon(chart, opts, buildRadar(chart, opts))
    case 'treemap':
      return withCommon(chart, opts, buildTreemap(chart, opts))
  }
}

type Part = Pick<FigureModel, 'data' | 'layout' | 'height' | 'table'> &
  Partial<Pick<FigureModel, 'eventKey' | 'eventsTable' | 'prelimNote' | 'zeroNote'>>

function legendItems(data: PlotObj[]): LegendItem[] {
  return data
    .filter((t) => t.showlegend !== false)
    .filter((t) => t.type === 'scatter' || t.type === 'bar' || t.type === 'scatterpolar')
    .map((t) => {
      const line = (t.line ?? {}) as PlotObj
      const marker = (t.marker ?? {}) as PlotObj
      const mode = String(t.mode ?? '')
      const kind: LegendItem['kind'] = t.type === 'bar' ? 'bar' : mode.includes('lines') ? 'line' : 'marker'
      const color = String(line.color ?? (typeof marker.color === 'string' ? marker.color : SERIES_COLORS[0]))
      const showSymbol = t.type === 'scatterpolar' || kind === 'marker'
      return {
        name: String(t.name ?? ''),
        color,
        kind,
        dash: String(line.dash ?? 'solid'),
        symbol: showSymbol && typeof marker.symbol === 'string' ? marker.symbol : null,
      }
    })
}

function withCommon(chart: PlotChart, opts: FigureOptions, part: Part): FigureModel {
  const items = legendItems(part.data)
  const htmlLegend = opts.narrow && items.length >= 2 ? items : []
  if (htmlLegend.length) part.layout.showlegend = false
  const config: PlotObj = {
    displaylogo: false,
    responsive: true,
    scrollZoom: false,
    doubleClick: false,
    showTips: false,
    displayModeBar: opts.narrow ? false : 'hover',
    modeBarButtons: [['toImage']],
    toImageButtonOptions: { filename: chart.id, format: 'png', scale: 2 },
  }
  return {
    data: part.data,
    layout: part.layout,
    height: part.height,
    table: part.table,
    eventsTable: part.eventsTable ?? null,
    eventKey: part.eventKey ?? [],
    prelimNote: part.prelimNote ?? null,
    zeroNote: part.zeroNote ?? null,
    config,
    htmlLegend,
    ariaLabel: `${TYPE_LABEL[chart.type]}: ${chart.title}. Takeaway: ${chart.takeaway} The data table below the chart lists every value.`,
  }
}

function baseLayout(narrow: boolean): PlotObj {
  return {
    font: { family: FONT_STACK, size: narrow ? 12 : 13, color: INK.primary },
    paper_bgcolor: INK.surface,
    plot_bgcolor: INK.surface,
    margin: { l: 8, r: 12, t: 8, b: 8, pad: 0 },
    dragmode: false,
    separators: '.,',
    hoverlabel: {
      bgcolor: '#ffffff',
      bordercolor: INK.axis,
      font: { family: FONT_STACK, size: 13, color: INK.primary },
      align: 'left',
    },
    legend: {
      orientation: 'h',
      x: 0,
      xanchor: 'left',
      y: 1.02,
      yanchor: 'bottom',
      // Size each entry to its own text so several fit on one row on phones.
      entrywidth: 0,
      entrywidthmode: 'pixels',
      itemwidth: 30,
      font: { size: 12, color: INK.secondary },
      bgcolor: 'rgba(0,0,0,0)',
      itemclick: 'toggle',
      itemdoubleclick: 'toggleothers',
    },
  }
}

const compact = new Intl.NumberFormat('en-US', { notation: 'compact', maximumFractionDigits: 1 })

/** Clean 1-2-5 ticks for a log axis, labeled 100 / 1,000 or 10K / 1M. */
function logTicks(values: unknown[]): PlotObj {
  const pos = values.filter((v): v is number => typeof v === 'number' && Number.isFinite(v) && v > 0)
  if (!pos.length) return {}
  const min = Math.min(...pos)
  const max = Math.max(...pos)
  const lo = Math.floor(Math.log10(min))
  const hi = Math.ceil(Math.log10(max))
  const decades = hi - lo
  const steps = decades <= 2 ? [1, 2, 5] : decades <= 4 ? [1, 3] : [1]
  const vals: number[] = []
  for (let e = lo; e <= hi; e++) {
    for (const m of steps) {
      const v = m * 10 ** e
      if (v >= min / 1.6 && v <= max * 1.6) vals.push(v)
    }
  }
  const label = (v: number) => (max >= 10000 && v >= 1000 ? compact.format(v) : formatNumber(v))
  return { tickmode: 'array', tickvals: vals, ticktext: vals.map(label) }
}

/** Break a long label into short lines for Plotly (radar axis names, long category ticks). */
function wrapLabel(text: string, maxChars: number): string {
  const words = escapePlotly(text).split(/\s+/)
  const lines: string[] = []
  let line = ''
  for (const w of words) {
    if (line && (line + ' ' + w).length > maxChars) {
      lines.push(line)
      line = w
    } else {
      line = line ? `${line} ${w}` : w
    }
  }
  if (line) lines.push(line)
  return lines.join('<br>')
}

interface AxisOpts {
  narrow: boolean
  grid?: boolean
  years?: [number, number] | null
  numeric?: boolean
  category?: boolean
  reversed?: boolean
  log?: boolean
}

function axis(title: string | undefined, o: AxisOpts): PlotObj {
  const ax: PlotObj = {
    title: {
      text: escapePlotly(title ?? ''),
      font: { size: o.narrow ? 12 : 13, color: INK.secondary },
      standoff: 8,
    },
    automargin: true,
    fixedrange: true,
    showgrid: o.grid ?? false,
    gridcolor: INK.grid,
    gridwidth: 1,
    showline: true,
    linecolor: INK.axis,
    linewidth: 1,
    zeroline: o.numeric ?? false,
    zerolinecolor: '#a9a89f',
    zerolinewidth: 1,
    ticks: 'outside',
    tickcolor: INK.axis,
    ticklen: 4,
    tickfont: { size: o.narrow ? 11 : 12, color: INK.muted },
  }
  if (o.years) {
    ax.type = 'linear'
    ax.tickformat = 'd'
    ax.hoverformat = 'd'
    ax.dtick = yearStep(o.years, o.narrow)
  } else if (o.category) {
    ax.type = 'category'
  } else if (o.numeric) {
    ax.separatethousands = true
  }
  if (o.log) ax.type = 'log'
  if (o.reversed) ax.autorange = 'reversed'
  return ax
}

/**
 * A long title on the vertical axis would be cut off by the plot height
 * ("Index, 2010 = 100 (up = Senegal more expens..."), so it breaks onto two
 * lines at the space nearest its middle.
 */
function wrapAxisTitle(ax: PlotObj, max: number) {
  const title = ax.title as PlotObj | undefined
  const text = String(title?.text ?? '')
  if (!title || text.length <= max || text.includes('<br>')) return
  const mid = text.length / 2
  let best = -1
  for (let i = 0; i < text.length; i++) {
    if (text[i] === ' ' && (best < 0 || Math.abs(i - mid) < Math.abs(best - mid))) best = i
  }
  if (best > 0) title.text = `${text.slice(0, best)}<br>${text.slice(best + 1)}`
}

const yTitleMax = (narrow: boolean) => (narrow ? 30 : 42)

/* ---------- Phones: long axis titles and category names that fit ---------- */

// On a phone the plot sits right of the y-axis tick labels, and Plotly centers
// the x-axis title on the plot, not on the chart. So a title wider than the
// room that leaves ran off the right edge ("Inward FDI position, million
// current U"), and the long category names of horizontal bars ran off the left
// edge (the "35%" tariff band read "5%"). On phones, and only there, those
// names wrap onto short even lines, and the x-axis title breaks onto as many
// even lines as it needs, always in the chart's own words. The room is worked
// out for a 360px screen (320px on a narrower one) from the widest text
// measured in the built site: 12px titles take at most 5.93px per character,
// 11px tick labels at most 5.63px.

/** Plot width on a 360px and on a 320px screen (the page and the chart card take 46px). */
const PHONE_SVG_W = 314
const SMALL_PHONE_SVG_W = 274
/** Estimated width of one character: 12px titles, 11px tick labels, 11px numbers. */
const TITLE_CHAR_PX = 6.1
const TICK_CHAR_PX = 5.7
const DIGIT_PX = 6.3
/** Lines are 1.3 font sizes apart: 12px titles (rounded up), 11px tick labels. */
const TITLE_LINE_PX = 16
const TICK_LINE_PX = 14.3
/** Phones: the category names of horizontal bars wrap at this many characters (fewer under 360px). */
const PHONE_CAT_CHARS = 24
const SMALL_PHONE_CAT_CHARS = 20
/** Phones: tallest horizontal bar chart when its names take three lines or more. */
const PHONE_MAX_HEIGHT = 1400
/** The plot's right margin (baseLayout), and a little room to spare. */
const MARGIN_R = 12
const SPARE_PX = 6

/** Characters as the reader sees them: an escaped "&amp;" is one. */
const shownLength = (s: string) => s.replace(/&(?:amp|lt|gt);/g, '&').length

/** Number of lines in a Plotly label ("a<br>b" is two), 0 for none. */
const lineCount = (s: unknown) => (typeof s === 'string' && s !== '' ? s.split('<br>').length : 0)

/** Words filled in order into lines of at most `width` characters. A longer word gets a line of its own. */
function fillLines(words: string[], width: number): string[] {
  const lines: string[] = []
  let line = ''
  for (const w of words) {
    if (line && shownLength(line) + 1 + shownLength(w) > width) {
      lines.push(line)
      line = w
    } else {
      line = line ? `${line} ${w}` : w
    }
  }
  if (line) lines.push(line)
  return lines
}

/**
 * The fewest lines of at most maxChars characters, as even as possible:
 * "Inward FDI position, million current US dollars" at 27 becomes "Inward FDI
 * position," and "million current US dollars". A text that fits is kept as is.
 */
function evenLines(text: string, maxChars: number): string[] {
  const words = text.split(/\s+/).filter(Boolean)
  const fewest = fillLines(words, maxChars).length
  if (fewest <= 1) return [text]
  const total = shownLength(words.join(' '))
  // The shortest width that still needs no more lines gives the most even lines.
  const start = Math.max(...words.map(shownLength), Math.ceil((total - (fewest - 1)) / fewest))
  for (let w = start; w < maxChars; w++) {
    const lines = fillLines(words, w)
    if (lines.length <= fewest) return lines
  }
  return fillLines(words, maxChars)
}

/**
 * Phones: long category names of horizontal bars wrap onto even lines of at
 * most maxChars characters, so they no longer take most of the width.
 * Returns the most lines a name takes and the longest line, in characters.
 */
function wrapPhoneCategories(ax: PlotObj, cats: (string | number)[], maxChars: number): { lines: number; chars: number } {
  const wrapped = cats.map((c) => evenLines(escapePlotly(String(c)), maxChars))
  const lines = Math.max(1, ...wrapped.map((w) => w.length))
  const chars = Math.max(0, ...wrapped.flat().map(shownLength))
  if (lines > 1) {
    ax.tickmode = 'array'
    ax.tickvals = cats
    ax.ticktext = wrapped.map((w) => w.join('<br>'))
  }
  return { lines, chars }
}

/** About how many characters the longest number on a value axis takes ("3,000", "-0.5"). */
function numberChars(values: number[]): number {
  if (!values.length) return 4
  const lo = Math.min(...values)
  const hi = Math.max(...values)
  const big = Math.max(Math.abs(lo), Math.abs(hi))
  const digits = big >= 1 ? Math.floor(Math.log10(big)) + 1 : 1
  return digits + Math.floor((digits - 1) / 3) + (lo < 0 ? 1 : 0) + (hi - lo < 10 ? 2 : 0)
}

/** Width of a numeric y axis's tick labels: its own tick texts (log axes) or its numbers. */
function numberTickPx(ax: PlotObj, values: number[]): number {
  const texts = Array.isArray(ax.ticktext) ? ax.ticktext.map((t) => shownLength(String(t))) : []
  return DIGIT_PX * (texts.length ? Math.max(...texts) : numberChars(values))
}

/**
 * Phones: break the x-axis title onto as many even lines as it needs to fit
 * the room the plot leaves it. tickPx is the width of the y-axis tick labels,
 * which push the plot, and so the title's center, to the right. Returns the
 * number of lines added (0 when the title fits on one line as it is).
 */
function fitPhoneXTitle(layout: PlotObj, tickPx: number, small: boolean): number {
  const title = (layout.xaxis as PlotObj | undefined)?.title as PlotObj | undefined
  const text = typeof title?.text === 'string' ? title.text : ''
  if (!title || !text || text.includes('<br>')) return 0
  const yTitle = ((layout.yaxis as PlotObj | undefined)?.title as PlotObj | undefined)?.text
  // Left margin: tick labels, 4px ticks, then the y-axis title with Plotly's
  // gaps around it (measured: 31px for a one-line y title, 47px for two lines).
  const left = tickPx + 16 + TITLE_LINE_PX * Math.max(1, lineCount(yTitle))
  // A title centered on the plot fits when it is no wider than the svg less the left margin plus the right one.
  const room = (small ? SMALL_PHONE_SVG_W : PHONE_SVG_W) - left + MARGIN_R - SPARE_PX
  const lines = evenLines(text, Math.max(12, Math.floor(room / TITLE_CHAR_PX)))
  if (lines.length < 2) return 0
  title.text = lines.join('<br>')
  return lines.length - 1
}

function yearStep([min, max]: [number, number], narrow: boolean): number {
  const span = Math.max(1, max - min)
  const target = narrow ? 5 : 9
  return [1, 2, 5, 10, 20, 25, 50].find((d) => span / d <= target) ?? 50
}

/** If every x value is a year, return the year range. */
function yearRange(values: unknown[]): [number, number] | null {
  const xs = values.filter((v) => v !== null)
  if (!xs.length || !xs.every(isYearLike)) return null
  const nums = xs.map(Number)
  return [Math.min(...nums), Math.max(...nums)]
}

const MONTH_RE = /^\d{4}-(0[1-9]|1[0-2])$/

/** If every x value is a month written "YYYY-MM", return the months in order. */
function monthList(values: unknown[]): string[] | null {
  const xs = values.filter((v) => v !== null)
  if (!xs.length || !xs.every((v) => typeof v === 'string' && MONTH_RE.test(v))) return null
  return [...new Set(xs as string[])].sort()
}

const monthIndex = (m: string) => Number(m.slice(0, 4)) * 12 + Number(m.slice(5, 7)) - 1

/** A date axis for "YYYY-MM" values: "Jan 2024" ticks and "June 2024" in tooltips. */
function monthAxis(title: string | undefined, months: string[], narrow: boolean): PlotObj {
  const ax = axis(title, { narrow })
  const n = monthIndex(months[months.length - 1]) - monthIndex(months[0]) + 1
  ax.type = 'date'
  ax.tickformat = '%b %Y'
  ax.hoverformat = '%B %Y'
  ax.tick0 = `${months[0].slice(0, 4)}-01-01`
  ax.dtick = narrow ? (n <= 18 ? 'M6' : 'M12') : n <= 18 ? 'M3' : n <= 72 ? 'M6' : 'M12'
  return ax
}

/** Long category names on a vertical axis wrap onto two or three short lines. */
function wrapCategoryTicks(ax: PlotObj, cats: (string | number)[], narrow: boolean) {
  const max = narrow ? 11 : 16
  if (!cats.some((c) => String(c).length > max)) return
  ax.tickmode = 'array'
  ax.tickvals = cats
  ax.ticktext = cats.map((c) => wrapLabel(String(c), max))
  ax.tickangle = 0
}

function finite(values: Num[]): number[] {
  return values.filter((v): v is number => typeof v === 'number' && Number.isFinite(v))
}

function lastValidIndex(ys: Num[]): number {
  for (let i = ys.length - 1; i >= 0; i--) if (typeof ys[i] === 'number') return i
  return -1
}

/** Union of x values across series, keeping first-seen order (years and months sorted). */
function unionX(series: XYSeries[]): (string | number)[] {
  const seen = new Map<string, string | number>()
  for (const s of series) for (const x of s.x) if (x !== null && !seen.has(String(x))) seen.set(String(x), x)
  const xs = [...seen.values()]
  if (xs.every(isYearLike)) xs.sort((a, b) => Number(a) - Number(b))
  else if (xs.every((x) => typeof x === 'string' && MONTH_RE.test(x))) xs.sort()
  return xs
}

/* ---------- Preliminary values (preliminary_x, series[].forecast) ---------- */

interface Prelim {
  xs: Set<string>
  /** true: only series with "forecast": true are marked (s9). false: every series (s6). */
  forecastOnly: boolean
  /** Word used in tooltips. */
  word: string
}

function prelimOf(chart: SeriesChart): Prelim | null {
  const px = chart.preliminary_x
  if (!Array.isArray(px) || px.length === 0) return null
  const forecastOnly = chart.data.series.some((s) => s.forecast === true)
  return { xs: new Set(px.map(String)), forecastOnly, word: forecastOnly ? 'estimate or forecast' : 'preliminary' }
}

/** For each point of a series: is it preliminary? */
function prelimFlags(s: XYSeries, p: Prelim | null): boolean[] {
  if (!p || (p.forecastOnly && s.forecast !== true)) return s.x.map(() => false)
  return s.x.map((x) => x !== null && p.xs.has(String(x)))
}

/** x values of the shown series that are drawn as preliminary. */
function markedX(series: XYSeries[], p: Prelim | null): (string | number)[] {
  if (!p) return []
  const out: (string | number)[] = []
  for (const s of series) {
    prelimFlags(s, p).forEach((on, i) => {
      const x = s.x[i]
      if (on && x !== null && typeof s.y[i] === 'number') out.push(x)
    })
  }
  return out
}

function prelimSentence(p: Prelim, marked: (string | number)[], bars: boolean): string | null {
  if (!marked.length) return null
  const list = listValues(marked)
  if (bars) return `Lighter, hatched bars are ${p.forecastOnly ? 'estimates or forecasts' : 'preliminary'} (${list}).`
  return p.forecastOnly
    ? `Lighter dotted lines with open markers are estimates and forecasts (${list}).`
    : `Lighter dotted lines with open markers are preliminary values (${list}).`
}

function prelimCaption(p: Prelim | null, marked: (string | number)[]): string {
  if (!p || !marked.length) return ''
  const list = listValues(marked)
  return p.forecastOnly
    ? ` In the forecast series, values for ${list} are estimates or forecasts.`
    : ` Values for ${list} are preliminary.`
}

/* ---------- Values of exactly 0 in bar charts ---------- */

/** Exactly 0 (or -0). A 0 is a value. Only null is a gap. */
const isZero = (v: Num | undefined): boolean => typeof v === 'number' && v === 0

/**
 * A bar of exactly 0 has no height, so on its own it looks like a missing
 * value (null, no bar). It gets a small "0" at the axis where the bar starts,
 * in the chart's number format and the size of the tick labels. A null still
 * draws nothing. A trace with no 0 gets nothing new, so a chart without one
 * draws exactly as before. Grouped bars only: stacked bars use zeroSentence.
 */
function zeroLabels(ys: Num[], narrow: boolean): PlotObj {
  if (!ys.some(isZero)) return {}
  return {
    text: ys.map((v) => (isZero(v) ? formatNumber(0) : '')),
    textposition: ys.map((v) => (isZero(v) ? 'outside' : 'none')),
    // Upright and full size even on a thin bar, and never cut at the plot edge.
    textangle: 0,
    constraintext: 'none',
    cliponaxis: false,
    textfont: { family: FONT_STACK, size: narrow ? 11 : 12, color: INK.secondary },
  }
}

const joinAnd = (items: string[]) =>
  items.length <= 1 ? items.join('') : `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}`

/** Runs of consecutive whole numbers, as [first, last] pairs, from a sorted list. */
function runsOf(nums: number[]): [number, number][] {
  const out: [number, number][] = []
  for (const n of nums) {
    const last = out[out.length - 1]
    if (last && n === last[1] + 1) last[1] = n
    else out.push([n, n])
  }
  return out
}

/** Run items: "2003 to 2006" for three or more in a row, else each one. */
function runItems(runs: [number, number][], name: (n: number) => string, span: (a: number, b: number) => string): string[] {
  return runs.flatMap(([a, b]) => (b - a >= 2 ? [span(a, b)] : b > a ? [name(a), name(b)] : [name(a)]))
}

/**
 * x values in a short list: "2003 to 2006, 2008 and 2011" for years,
 * "January to April 2025" for "YYYY-MM" months, else as written in the file.
 */
function xList(xs: (string | number)[]): string {
  const uniq = [...new Map(xs.map((x) => [String(x), x])).values()]
  if (uniq.every(isYearLike)) {
    const years = uniq.map(Number).sort((a, b) => a - b)
    return joinAnd(runItems(runsOf(years), String, (a, b) => `${a} to ${b}`))
  }
  if (uniq.every((x) => typeof x === 'string' && MONTH_RE.test(x))) {
    const months = uniq.map((m) => monthIndex(String(m))).sort((a, b) => a - b)
    const name = (n: number) => formatDateText(`${Math.floor(n / 12)}-${String((n % 12) + 1).padStart(2, '0')}`)
    const span = (a: number, b: number) =>
      Math.floor(a / 12) === Math.floor(b / 12) ? `${name(a).replace(/ \d{4}$/, '')} to ${name(b)}` : `${name(a)} to ${name(b)}`
    return joinAnd(runItems(runsOf(months), name, span))
  }
  return listValues(uniq)
}

/**
 * Stacked bars: a part of exactly 0 has no height either, and a "0" inside a
 * stack would cover the parts next to it. So the key under the chart names
 * the zeros: "Liquefied natural gas is 0, not missing, in January to April
 * 2025." A null part is not named (it is missing). Null when no part is 0.
 */
function zeroSentence(series: XYSeries[]): string | null {
  const zeros = series
    .map((s) => ({ name: s.name, xs: s.x.filter((x, i): x is string | number => x !== null && isZero(s.y[i])) }))
    .filter((z) => z.xs.length > 0)
  if (!zeros.length) return null
  if (zeros.length > 3) return 'Some parts of these bars are 0, not missing, so they have no height. Show the numbers as a table to see which.'
  return zeros.map((z) => `${z.name} is 0, not missing, in ${xList(z.xs)}.`).join(' ')
}

/* ---------- Table view ---------- */

function seriesTable(chart: SeriesChart, shown: XYSeries[], extraCaption = ''): TableModel {
  const xs = unionX(shown)
  const columns = [chart.x_label ?? 'x', ...shown.map((s) => s.name)]
  const rows: Cell[][] = xs.map((x) => [
    x,
    ...shown.map((s) => {
      const i = s.x.findIndex((v) => v !== null && String(v) === String(x))
      return i >= 0 ? s.y[i] : null
    }),
  ])
  return { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.${extraCaption}` }
}

function pickSeries<T>(all: T[], opts: FigureOptions): { s: T; style: SeriesStyle }[] {
  const fallback: SeriesStyle = { color: SERIES_COLORS[0], symbol: 'circle', dash: 'solid', aggregate: false, overflow: false }
  if (!opts.series) return all.map((s) => ({ s, style: fallback }))
  return opts.series.filter((v) => all[v.index] !== undefined).map((v) => ({ s: all[v.index], style: v.style }))
}

function endLabelsFit(ends: number[], range: [number, number]): boolean {
  const span = range[1] - range[0] || 1
  const sorted = [...ends].sort((a, b) => a - b)
  for (let i = 1; i < sorted.length; i++) if ((sorted[i] - sorted[i - 1]) / span < 0.07) return false
  return true
}

function isHorizontalBar(series: XYSeries[], narrow: boolean): boolean {
  const xs = unionX(series)
  if (!xs.length || xs.some((x) => typeof x !== 'string' || isYearLike(x) || MONTH_RE.test(x))) return false
  const longest = Math.max(...xs.map((x) => String(x).length))
  return longest > 14 || (narrow && xs.length > 6)
}

/** "lines", "markers" or both, from series[].mode (default: both). */
function modeOf(s: XYSeries, fallback: { lines: boolean; markers: boolean }): { lines: boolean; markers: boolean } {
  if (typeof s.mode !== 'string' || !/^(lines|markers)(\+(lines|markers))?$/.test(s.mode)) return fallback
  return { lines: s.mode.includes('lines'), markers: s.mode.includes('markers') }
}

const openSymbol = (symbol: string) => (symbol.endsWith('-open') ? symbol : `${symbol}-open`)

/** Few observations spread over many years: survey years, index editions. */
function isSparse(s: XYSeries): boolean {
  const xs = s.x.filter((x, i) => x !== null && typeof s.y[i] === 'number')
  if (!xs.length || !xs.every(isYearLike)) return false
  const nums = xs.map(Number)
  const span = Math.max(...nums) - Math.min(...nums) + 1
  return xs.length <= 8 || xs.length < 0.6 * span
}

interface LineCtx {
  prelim: Prelim | null
  endLabels: boolean
  /** Show a marker at every point (lines drawn over bars), not only at the end. */
  everyPoint: boolean
  group: string
}

/**
 * One series drawn as a line. Preliminary points split off into a lighter
 * dotted segment (no tooltip) and open markers (with the tooltip), so a
 * point's tooltip appears once and says "preliminary".
 */
function lineTraces(s: XYSeries, style: SeriesStyle, ctx: LineCtx): PlotObj[] {
  const name = escapePlotly(s.name)
  const pre = prelimFlags(s, ctx.prelim)
  const anyPre = pre.some((p, i) => p && typeof s.y[i] === 'number')
  const last = lastValidIndex(s.y)
  const lastIsPre = last >= 0 && pre[last]
  const mode = modeOf(s, { lines: true, markers: true })
  const values = s.y.map(formatNumber)
  const endMarker = (i: number) => i === last && !lastIsPre
  // Survey years and index editions (few points over many years) get a dot
  // at every observation, so the reader sees where the data actually are.
  const dots = ctx.everyPoint || !mode.lines || isSparse(s)
  // A value with a gap (or the end of the series) on each side has no line to
  // sit on, so it gets a dot too. Without one it would look like a gap (null),
  // whatever its value, 0 included. A gap still draws nothing. Neighbors are
  // read from the full series: a point next to a preliminary one is joined to
  // it by the lighter segment below.
  const has = (i: number) => i >= 0 && i < s.y.length && typeof s.y[i] === 'number'
  const alone = (i: number) => has(i) && !has(i - 1) && !has(i + 1)
  const markerSize = dots
    ? s.y.map((_, i) => (endMarker(i) ? 9 : 6))
    : s.y.map((_, i) => (endMarker(i) ? 9 : alone(i) ? 6 : 0))
  const markerLine = dots ? 1.5 : s.y.map((_, i) => (endMarker(i) ? 2 : alone(i) ? 1.5 : 0))
  const labelHere = ctx.endLabels && !lastIsPre

  const main: PlotObj = {
    type: 'scatter',
    mode: `${mode.lines ? 'lines+markers' : 'markers'}${labelHere ? '+text' : ''}`,
    name: s.name,
    legendgroup: ctx.group,
    x: s.x,
    y: anyPre ? s.y.map((v, i) => (pre[i] ? null : v)) : s.y,
    connectgaps: false,
    line: { color: style.color, width: 2, dash: style.dash, shape: 'linear' },
    marker: {
      color: style.color,
      symbol: style.symbol,
      size: markerSize,
      line: { color: INK.surface, width: markerLine },
    },
    text: labelHere ? s.y.map((_, i) => (i === last ? name : '')) : undefined,
    textposition: 'middle right',
    textfont: { size: 12, color: INK.secondary, family: FONT_STACK },
    cliponaxis: false,
    customdata: values,
    hovertemplate: `<b>%{customdata}</b>  ${name}<extra></extra>`,
  }
  if (!anyPre || !ctx.prelim) return [main]

  // The lighter segment: each run of preliminary points plus its neighbors,
  // with a gap (null) between runs.
  const segX: (string | number | null)[] = []
  const segY: Num[] = []
  const valid = (i: number) => i >= 0 && i < s.y.length && typeof s.y[i] === 'number'
  for (let i = 0; i < s.x.length; i++) {
    if (!pre[i]) continue
    let b = i
    while (b + 1 < s.x.length && pre[b + 1]) b++
    if (segX.length) {
      segX.push(null)
      segY.push(null)
    }
    if (valid(i - 1)) {
      segX.push(s.x[i - 1])
      segY.push(s.y[i - 1])
    }
    for (let j = i; j <= b; j++) {
      segX.push(s.x[j])
      segY.push(s.y[j])
    }
    if (valid(b + 1)) {
      segX.push(s.x[b + 1])
      segY.push(s.y[b + 1])
    }
    i = b
  }
  const segment: PlotObj = {
    type: 'scatter',
    mode: 'lines',
    name: `${s.name} (${ctx.prelim.word})`,
    legendgroup: ctx.group,
    showlegend: false,
    hoverinfo: 'skip',
    x: segX,
    y: segY,
    connectgaps: false,
    line: { color: withAlpha(style.color, PRELIM_LINE_ALPHA), width: 2, dash: style.dash === 'solid' ? 'dot' : style.dash },
  }

  const idx = s.x.map((_, i) => i).filter((i) => pre[i] && typeof s.y[i] === 'number')
  const word = ctx.prelim.word
  const markers: PlotObj = {
    type: 'scatter',
    mode: `markers${ctx.endLabels && lastIsPre ? '+text' : ''}`,
    name: s.name,
    legendgroup: ctx.group,
    showlegend: false,
    x: idx.map((i) => s.x[i]),
    y: idx.map((i) => s.y[i]),
    marker: {
      color: style.color,
      symbol: openSymbol(style.symbol),
      size: idx.map((i) => (i === last ? 10 : 8)),
      line: { color: style.color, width: 2 },
    },
    text: ctx.endLabels && lastIsPre ? idx.map((i) => (i === last ? name : '')) : undefined,
    textposition: 'middle right',
    textfont: { size: 12, color: INK.secondary, family: FONT_STACK },
    cliponaxis: false,
    customdata: idx.map((i) => `${values[i]} (${word})`),
    hovertemplate: `<b>%{customdata}</b>  ${name}<extra></extra>`,
  }
  return [main, segment, markers]
}

/* ---------- Events and reference lines ---------- */

/** Where an x value sits along the axis, from 0 (left) to 1 (right), or null. */
type XFraction = (x: unknown) => number | null

function xFractionFor(allX: unknown[], months: string[] | null): XFraction {
  if (months) {
    const lo = monthIndex(months[0])
    const span = Math.max(1, monthIndex(months[months.length - 1]) - lo)
    return (x) => (typeof x === 'string' && MONTH_RE.test(x) ? (monthIndex(x) - lo) / span : null)
  }
  const nums = allX.filter((v) => v !== null).map(Number)
  if (nums.length && nums.every(Number.isFinite)) {
    const lo = Math.min(...nums)
    const span = Math.max(1e-9, Math.max(...nums) - lo)
    return (x) => (x !== null && Number.isFinite(Number(x)) ? (Number(x) - lo) / span : null)
  }
  const cats = [...new Set(allX.filter((v) => v !== null).map(String))]
  return (x) => {
    const i = cats.indexOf(String(x))
    return i < 0 ? null : cats.length > 1 ? i / (cats.length - 1) : 0.5
  }
}

function validEvents(chart: SeriesChart): ChartEvent[] {
  if (!Array.isArray(chart.events)) return []
  return chart.events.filter(
    (e): e is ChartEvent =>
      typeof e === 'object' &&
      e !== null &&
      (typeof e.x === 'number' || (typeof e.x === 'string' && e.x.trim() !== '')) &&
      typeof e.label === 'string' &&
      e.label.trim() !== '',
  )
}

interface Overlay {
  traces: PlotObj[]
  shapes: PlotObj[]
  annotations: PlotObj[]
  eventKey: EventKeyItem[]
  eventsTable: TableModel | null
  /** Top margin needed for labels above the plot area, in pixels. */
  topMargin: number
}

interface OverlayCtx {
  narrow: boolean
  height: number
  frac: XFraction
  /** Value range of the drawn data, to tell how close a point sits to the top. */
  yRange: [number, number]
}

/** Wrap a long text for a Plotly tooltip. */
function tooltipText(text: string, width = 56): string {
  return wrapLabel(text, width)
}

function overlays(chart: SeriesChart, ctx: OverlayCtx): Overlay {
  const out: Overlay = { traces: [], shapes: [], annotations: [], eventKey: [], eventsTable: null, topMargin: 0 }
  const plotW = ctx.narrow ? 290 : 680
  const plotH = Math.max(120, ctx.height - 80)

  for (const r of referenceLines(chart)) {
    const label = r.label ? escapePlotly(r.label) : ''
    if (r.axis === 'y') {
      out.shapes.push({
        type: 'line', xref: 'paper', x0: 0, x1: 1, yref: 'y', y0: r.value, y1: r.value,
        line: { color: GUIDE, width: 1, dash: 'dash' }, layer: 'below',
      })
      if (label) {
        out.annotations.push({
          xref: 'paper', x: 1, xanchor: 'right', yref: 'y', y: r.value, yanchor: 'bottom',
          text: label, showarrow: false, font: { size: 11, color: INK.secondary, family: FONT_STACK },
          bgcolor: 'rgba(255,255,255,0.75)', borderpad: 1,
        })
      }
    } else {
      out.shapes.push({
        type: 'line', xref: 'x', x0: r.value, x1: r.value, yref: 'paper', y0: 0, y1: 1,
        line: { color: GUIDE, width: 1, dash: 'dash' }, layer: 'above',
      })
      if (label) out.annotations.push(verticalLabel(r.value, label))
    }
  }

  const events = validEvents(chart)
    .map((e, i) => ({ e, i, f: ctx.frac(e.x) }))
    .sort((a, b) => (a.f ?? 2) - (b.f ?? 2) || (a.e.same_year_index ?? 0) - (b.e.same_year_index ?? 0) || a.i - b.i)
    .map((v) => ({ e: v.e, f: v.f }))
  if (!events.length) return out

  const isPoint = (e: ChartEvent) => typeof e.y === 'number' && Number.isFinite(e.y)
  const points = events.filter((v) => isPoint(v.e))
  const lines = events.filter((v) => !isPoint(v.e))
  // Lines get a direct (rotated) label unless two of them sit within 16 px,
  // or the chart also has point events. Then every event gets a number.
  const crowded = lines.some((v, k) => k > 0 && v.f !== null && lines[k - 1].f !== null && (v.f - (lines[k - 1].f as number)) * plotW < 16)
  const numberLines = crowded || points.length > 0
  let n = 0
  const numbered = new Map<ChartEvent, number>()
  for (const v of events) if (isPoint(v.e) || numberLines) numbered.set(v.e, ++n)

  // Point events: one marker trace and a number above each marker. Labels that
  // would touch share no row: each extra row sits 17 px higher, with a leader line.
  if (points.length) {
    const rowsEnd: number[] = []
    const [y0, y1] = ctx.yRange
    const ySpan = y1 - y0 || 1
    points.forEach(({ e, f }) => {
      const num = numbered.get(e) as number
      const px = (f ?? 0) * plotW
      const w = 12 + 7 * String(num).length
      let row = 0
      while (row < rowsEnd.length && rowsEnd[row] > px - w / 2 - 2) row++
      rowsEnd[row] = px + w / 2
      const lift = 18 + row * 17
      const yFrac = ((e.y as number) - y0) / ySpan
      out.topMargin = Math.max(out.topMargin, Math.ceil(lift + 12 - (1 - yFrac) * plotH))
      out.annotations.push({
        x: e.x, y: e.y, xref: 'x', yref: 'y',
        text: `<b>${num}</b>`,
        showarrow: true, arrowhead: 0, arrowwidth: 1, arrowcolor: GUIDE, ax: 0, ay: -lift, standoff: 6,
        font: { size: 11, color: INK.primary, family: FONT_STACK },
        bgcolor: 'rgba(255,255,255,0.95)', bordercolor: EVENT_INK, borderwidth: 1, borderpad: 2,
      })
    })
    const optional = (e: ChartEvent) => e.priority === 'optional'
    out.traces.push({
      type: 'scatter',
      mode: 'markers',
      name: 'Events',
      showlegend: false,
      x: points.map((v) => v.e.x),
      y: points.map((v) => v.e.y),
      marker: {
        symbol: points.map((v) => (optional(v.e) ? 'diamond-open' : 'diamond')),
        size: points.map((v) => (optional(v.e) ? 9 : 10)),
        color: EVENT_INK,
        line: { color: points.map((v) => (optional(v.e) ? EVENT_INK : INK.surface)), width: 1.5 },
      },
      customdata: points.map((v) => [
        numbered.get(v.e),
        escapePlotly(v.e.label),
        escapePlotly(formatDateText(v.e.date ?? String(v.e.x))),
        v.e.description ? tooltipText(v.e.description) : '',
      ]),
      hovertemplate: '<b>%{customdata[0]}. %{customdata[1]}</b> (%{customdata[2]})<br>%{customdata[3]}<extra></extra>',
    })
  }

  // Events without a y: a dotted vertical line, labeled directly or numbered.
  const badgeRows: number[] = []
  lines.forEach(({ e, f }) => {
    out.shapes.push({
      type: 'line', xref: 'x', x0: e.x, x1: e.x, yref: 'paper', y0: 0, y1: 1,
      line: { color: GUIDE, width: 1.25, dash: 'dot' }, layer: 'above',
    })
    const num = numbered.get(e)
    if (num === undefined) {
      out.annotations.push(verticalLabel(e.x, escapePlotly(e.label)))
      return
    }
    const px = (f ?? 0) * plotW
    let row = 0
    while (row < badgeRows.length && badgeRows[row] > px - 12) row++
    badgeRows[row] = px + 12
    out.annotations.push({
      x: e.x, xref: 'x', y: 1, yref: 'paper', yanchor: 'top', yshift: -row * 20,
      text: `<b>${num}</b>`, showarrow: false,
      font: { size: 11, color: INK.primary, family: FONT_STACK },
      bgcolor: 'rgba(255,255,255,0.95)', bordercolor: EVENT_INK, borderwidth: 1, borderpad: 2,
    })
  })

  out.eventKey = events
    .filter((v) => numbered.has(v.e))
    .map((v) => ({
      n: numbered.get(v.e) as number,
      label: v.e.label,
      date: v.e.date ? formatDateText(v.e.date) : String(v.e.x),
      optional: v.e.priority === 'optional',
    }))
  out.eventsTable = {
    columns: ['Date', 'Event', 'What happened'],
    rows: events.map((v) => [
      v.e.date ? formatDateText(v.e.date) : String(v.e.x),
      numbered.has(v.e) ? `${numbered.get(v.e)}. ${v.e.label}` : v.e.label,
      v.e.description ?? null,
    ]),
    caption: 'Events marked on the chart.',
  }
  return out
}

/** A label that runs up along a vertical guide line, just left of it. */
function verticalLabel(x: string | number, text: string): PlotObj {
  return {
    x, xref: 'x', y: 1, yref: 'paper', xanchor: 'right', yanchor: 'top', xshift: -2,
    textangle: -90, text, showarrow: false,
    font: { size: 11, color: INK.secondary, family: FONT_STACK },
    bgcolor: 'rgba(255,255,255,0.8)', borderpad: 1,
  }
}

function referenceLines(chart: SeriesChart): ReferenceLine[] {
  if (!Array.isArray(chart.reference_lines)) return []
  return chart.reference_lines.filter(
    (r): r is ReferenceLine =>
      typeof r === 'object' &&
      r !== null &&
      (r.axis === 'x' || r.axis === 'y') &&
      (typeof r.value === 'number' || (typeof r.value === 'string' && r.value.trim() !== '')),
  )
}

function applyOverlay(layout: PlotObj, data: PlotObj[], ov: Overlay) {
  if (ov.shapes.length) layout.shapes = ov.shapes
  if (ov.annotations.length) layout.annotations = ov.annotations
  data.push(...ov.traces)
  const margin = layout.margin as PlotObj
  if (ov.topMargin > Number(margin.t ?? 0)) layout.margin = { ...margin, t: ov.topMargin }
}

/** Value range used to place event labels: the drawn values plus event points and reference lines. */
function valueRange(values: number[], chart: SeriesChart): [number, number] {
  const extra = [
    ...validEvents(chart).flatMap((e) => (typeof e.y === 'number' ? [e.y] : [])),
    ...referenceLines(chart).flatMap((r) => (r.axis === 'y' && typeof r.value === 'number' ? [r.value] : [])),
  ]
  const all = [...values, ...extra]
  return all.length ? [Math.min(...all), Math.max(...all)] : [0, 1]
}

/* ---------- Line, bar and stacked bar ---------- */

function buildSeries(chart: SeriesChart, opts: FigureOptions): Part {
  const { narrow } = opts
  const picked = pickSeries(chart.data.series, opts)
  const shown = picked.map((p) => p.s)
  const layout = baseLayout(narrow)
  const allX = shown.flatMap((s) => s.x)
  const months = monthList(allX)
  const years = months ? null : yearRange(allX)
  const allY = finite(shown.flatMap((s) => s.y))
  const prelim = prelimOf(chart)
  const marked = markedX(shown, prelim)
  const isLog = chart.y_scale === 'log'
  layout.showlegend = shown.length >= 2

  // Bars always get a category axis unless x holds years or months (as before).
  // Lines get one only when some x value is text.
  const xAxis = (bars: boolean): PlotObj => {
    if (months) return monthAxis(chart.x_label, months, narrow)
    const category = !years && (bars || allX.some((x) => typeof x === 'string'))
    const ax = axis(chart.x_label, { narrow, years, category })
    if (category) wrapCategoryTicks(ax, unionX(shown), narrow)
    return ax
  }

  if (chart.type === 'line') {
    const yMin = allY.length ? Math.min(...allY) : 0
    const yMax = allY.length ? Math.max(...allY) : 1
    const ends = shown.map((s) => s.y[lastValidIndex(s.y)]).filter((v): v is number => typeof v === 'number')
    const longestName = Math.max(0, ...shown.map((s) => s.name.length))
    // Names at the line ends, unless they would collide or be cut off (long
    // names such as "Nominal effective exchange rate (IMF)" stay in the legend).
    const endLabels =
      !narrow && shown.length >= 2 && shown.length <= 6 && longestName <= 28 && endLabelsFit(ends, [yMin, yMax])

    layout.hovermode = 'x unified'
    layout.xaxis = xAxis(false)
    layout.yaxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: isLog })
    wrapAxisTitle(layout.yaxis as PlotObj, yTitleMax(narrow))
    if (isLog) Object.assign(layout.yaxis as PlotObj, logTicks(allY))
    if (endLabels) layout.margin = { l: 8, r: Math.min(210, 18 + longestName * 7), t: 8, b: 8, pad: 0 }
    // Phones: a long x-axis title takes more lines, and the chart grows by their height.
    const titleLines = narrow ? fitPhoneXTitle(layout, numberTickPx(layout.yaxis as PlotObj, allY), opts.small === true) : 0

    const data = picked.flatMap(({ s, style }, k) =>
      lineTraces(s, style, { prelim, endLabels, everyPoint: false, group: `series-${k}` }),
    )
    const height = narrow ? 330 : 400
    const ov = overlays(chart, { narrow, height, frac: xFractionFor(allX, months), yRange: valueRange(allY, chart) })
    applyOverlay(layout, data, ov)
    return {
      data,
      layout,
      height: height + titleLines * TITLE_LINE_PX,
      table: seriesTable(chart, shown, prelimCaption(prelim, marked)),
      eventKey: ov.eventKey,
      eventsTable: ov.eventsTable,
      prelimNote: prelim ? prelimSentence(prelim, marked, false) : null,
    }
  }

  // bar and stacked_bar
  const horizontal = isHorizontalBar(shown, narrow)
  const stacked = chart.type === 'stacked_bar'
  layout.barmode = stacked ? 'stack' : 'group'
  layout.bargap = 0.35
  layout.bargroupgap = 0.08
  layout.barcornerradius = 3
  layout.hovermode = horizontal ? 'y unified' : 'x unified'
  const categoryAxis = horizontal
    ? axis(chart.x_label, { narrow, years, category: !years, reversed: true })
    : xAxis(true)
  const valueAxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: isLog })
  layout.xaxis = horizontal ? valueAxis : categoryAxis
  layout.yaxis = horizontal ? categoryAxis : valueAxis
  wrapAxisTitle(layout.yaxis as PlotObj, yTitleMax(narrow))
  // Phones: long category names of horizontal bars wrap, and a long x-axis
  // title (the value axis of horizontal bars) takes more lines beside them.
  const names =
    narrow && horizontal
      ? wrapPhoneCategories(categoryAxis, unionX(shown), opts.small === true ? SMALL_PHONE_CAT_CHARS : PHONE_CAT_CHARS)
      : { lines: 1, chars: 0 }
  const titleLines = narrow
    ? fitPhoneXTitle(layout, horizontal ? TICK_CHAR_PX * names.chars : numberTickPx(valueAxis, allY), opts.small === true)
    : 0

  const word = prelim ? (prelim.forecastOnly ? 'estimate or forecast' : 'preliminary') : ''
  // A series with its own dash is a line drawn over the bars (vertical bars only).
  const asLine = (s: XYSeries) => !horizontal && !!ownDash(s) && ownDash(s) !== 'solid'
  const data: PlotObj[] = picked.flatMap(({ s, style }, k): PlotObj[] => {
    if (asLine(s)) return lineTraces(s, style, { prelim, endLabels: false, everyPoint: true, group: `series-${k}` })
    const name = escapePlotly(s.name)
    const pre = prelimFlags(s, prelim)
    const anyPre = pre.some(Boolean)
    return [
      {
        type: 'bar',
        orientation: horizontal ? 'h' : 'v',
        name: s.name,
        legendgroup: `series-${k}`,
        x: horizontal ? s.y : s.x,
        y: horizontal ? s.x : s.y,
        marker: {
          color: anyPre ? pre.map((p) => (p ? withAlpha(style.color, PRELIM_BAR_ALPHA) : style.color)) : style.color,
          line: { color: INK.surface, width: stacked ? 1.5 : 0 },
          pattern: anyPre
            ? { shape: pre.map((p) => (p ? '/' : '')), fgcolor: style.color, fillmode: 'overlay', size: 6, solidity: 0.3 }
            : undefined,
        },
        customdata: s.y.map((v, i) => `${formatNumber(v)}${pre[i] ? ` (${word})` : ''}`),
        hovertemplate: `<b>%{customdata}</b>  ${name}<extra></extra>`,
        // A "0" at the axis for bars of exactly 0 (grouped bars, only traces that have one).
        ...(stacked ? {} : zeroLabels(s.y, narrow)),
      },
    ]
  })
  const nCats = unionX(shown).length
  const nBars = picked.filter(({ s }) => !asLine(s)).length
  // Phones: a name on three lines or more needs a taller row (its lines plus a gap).
  const nameRow = names.lines > 2 ? Math.ceil(TICK_LINE_PX * (names.lines - 1) + 19) : 0
  const height = horizontal
    ? Math.min(
        nameRow ? PHONE_MAX_HEIGHT : 900,
        Math.max(narrow ? 300 : 320, nCats * Math.max(stacked ? 30 : 22 + 12 * nBars, nameRow) + 120),
      )
    : narrow
      ? 330
      : 400
  const ov = horizontal
    ? null
    : overlays(chart, { narrow, height, frac: xFractionFor(allX, months), yRange: valueRange(allY, chart) })
  if (ov) applyOverlay(layout, data, ov)
  const linesOnly = picked.filter(({ s }) => asLine(s)).map(({ s }) => s)
  const barsOnly = picked.filter(({ s }) => !asLine(s)).map(({ s }) => s)
  const notes = prelim
    ? [prelimSentence(prelim, markedX(barsOnly, prelim), true), prelimSentence(prelim, markedX(linesOnly, prelim), false)]
    : []
  return {
    data,
    layout,
    height: height + titleLines * TITLE_LINE_PX,
    table: seriesTable(chart, shown, prelimCaption(prelim, marked)),
    eventKey: ov?.eventKey ?? [],
    eventsTable: ov?.eventsTable ?? null,
    prelimNote: notes.filter(Boolean).join(' ') || null,
    zeroNote: stacked ? zeroSentence(barsOnly) : null,
  }
}

/* ---------- Scatter ---------- */

function buildScatter(chart: SeriesChart, opts: FigureOptions): Part {
  const { narrow } = opts
  const picked = pickSeries(chart.data.series, opts)
  const shown = picked.map((p) => p.s)
  const layout = baseLayout(narrow)
  layout.showlegend = shown.length >= 2
  layout.hovermode = 'closest'
  const allX = shown.flatMap((s) => s.x)
  const years = yearRange(allX)
  const xLog = chart.x_scale === 'log'
  const yLog = chart.y_scale === 'log'
  layout.xaxis = axis(chart.x_label, {
    narrow,
    grid: true,
    years,
    numeric: !years,
    category: !years && allX.some((x) => typeof x === 'string'),
    log: xLog,
  })
  layout.yaxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: yLog })
  wrapAxisTitle(layout.yaxis as PlotObj, yTitleMax(narrow))
  if (xLog) Object.assign(layout.xaxis as PlotObj, logTicks(allX))
  if (yLog) Object.assign(layout.yaxis as PlotObj, logTicks(shown.flatMap((s) => s.y)))
  // Phones: a long x-axis title takes more lines, and the chart grows by their height.
  const titleLines = narrow
    ? fitPhoneXTitle(layout, numberTickPx(layout.yaxis as PlotObj, finite(shown.flatMap((s) => s.y))), opts.small === true)
    : 0

  const allSizes = finite(shown.flatMap((s) => s.size ?? []))
  const maxSize = allSizes.length ? Math.max(...allSizes) : 0
  const maxPx = narrow ? 34 : 46
  const totalPoints = shown.reduce((n, s) => n + s.x.length, 0)
  const showLabels = totalPoints <= 15

  const data: PlotObj[] = picked.map(({ s, style }) => {
    const name = escapePlotly(s.name)
    const labels = s.label ?? s.x.map(() => null)
    const sized = Array.isArray(s.size) && maxSize > 0
    const mode = modeOf(s, { lines: false, markers: true })
    const parts = [mode.markers || !mode.lines ? 'markers' : '', mode.lines ? 'lines' : '', showLabels && s.label ? 'text' : '']
    return {
      type: 'scatter',
      mode: parts.filter(Boolean).join('+'),
      name: s.name,
      x: s.x,
      y: s.y,
      text: s.label ? labels.map((l) => escapePlotly(l ?? '')) : undefined,
      textposition: 'top center',
      textfont: { size: 11, color: INK.secondary, family: FONT_STACK },
      cliponaxis: false,
      line: mode.lines ? { color: style.color, width: 2, dash: style.dash } : undefined,
      marker: {
        color: withAlpha(style.color, 0.85),
        symbol: style.symbol,
        size: sized ? s.size!.map((v) => (typeof v === 'number' ? v : 0)) : mode.lines ? 7 : 10,
        sizemode: 'area',
        sizeref: sized ? (2 * maxSize) / (maxPx * maxPx) : undefined,
        sizemin: 5,
        line: { color: INK.surface, width: 1.5 },
      },
      customdata: s.x.map((x, i) => [
        escapePlotly(labels[i] ?? s.name),
        typeof x === 'number' && !isYearLike(x) ? formatNumber(x) : escapePlotly(String(x ?? '')),
        formatNumber(s.y[i]),
        sized ? formatNumber(s.size![i] ?? null) : '',
      ]),
      hovertemplate:
        `<b>%{customdata[0]}</b><br>${escapePlotly(chart.x_label ?? 'x')}: %{customdata[1]}` +
        `<br>${escapePlotly(chart.y_label ?? 'y')}: <b>%{customdata[2]}</b>` +
        (sized ? '<br>Bubble size: %{customdata[3]}' : '') +
        `<extra>${name}</extra>`,
    }
  })

  const columns = ['Series', 'Label', chart.x_label ?? 'x', chart.y_label ?? 'y']
  const anySize = shown.some((s) => Array.isArray(s.size))
  if (anySize) columns.push('Bubble size')
  const rows: Cell[][] = shown.flatMap((s) =>
    s.x.map((x, i) => {
      const row: Cell[] = [s.name, s.label?.[i] ?? null, x, s.y[i]]
      if (anySize) row.push(s.size?.[i] ?? null)
      return row
    }),
  )
  const height = narrow ? 360 : 440
  const ov = overlays(chart, {
    narrow,
    height,
    frac: xFractionFor(allX, null),
    yRange: valueRange(finite(shown.flatMap((s) => s.y)), chart),
  })
  applyOverlay(layout, data, ov)
  return {
    data,
    layout,
    height: height + titleLines * TITLE_LINE_PX,
    table: { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.` },
    eventKey: ov.eventKey,
    eventsTable: ov.eventsTable,
  }
}

/* ---------- Heatmap, radar, treemap ---------- */

export function sortedFrameKeys(chart: HeatmapChart): string[] {
  const keys = Object.keys(chart.data.frames ?? {})
  return keys.sort((a, b) => (isYearLike(a) && isYearLike(b) ? Number(a) - Number(b) : a.localeCompare(b)))
}

/**
 * Where the year slider starts, so the chart opens on the year its takeaway
 * describes: a frame the takeaway names (the one equal to data.z when it names
 * several, else the latest it names), else the frame equal to data.z, else the
 * last frame. "fromTakeaway" is true when the takeaway chose it.
 */
export function startFrame(chart: HeatmapChart, keys: string[]): { index: number; fromTakeaway: boolean } {
  if (!keys.length) return { index: 0, fromTakeaway: false }
  const frames = chart.data.frames ?? {}
  const zText = JSON.stringify(chart.data.z)
  const zIndex = keys.findIndex((k) => JSON.stringify(frames[k]) === zText)
  const named = keys
    .map((k, i) => ({ k, i }))
    .filter(({ k }) => new RegExp(`(^|[^0-9A-Za-z])${k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^0-9A-Za-z])`).test(chart.takeaway))
  if (named.length) {
    const pick = named.find((v) => v.i === zIndex) ?? named[named.length - 1]
    return { index: pick.i, fromTakeaway: true }
  }
  return { index: zIndex >= 0 ? zIndex : keys.length - 1, fromTakeaway: false }
}

/**
 * A diverging ramp (neutral at 0.5) with its neutral stop moved to position m
 * (0 to 1) of the color range. A side with no room left is dropped.
 */
export function centeredScale(scale: [number, string][], m: number): [number, string][] {
  if (m <= 0) return scale.filter(([p]) => p >= 0.5).map(([p, c]) => [(p - 0.5) * 2, c])
  if (m >= 1) return scale.filter(([p]) => p <= 0.5).map(([p, c]) => [p * 2, c])
  return scale.map(([p, c]) => [p <= 0.5 ? p * 2 * m : m + (p - 0.5) * 2 * (1 - m), c])
}

/**
 * The values a heatmap prints for the frame shown (or for data.z without a
 * slider): data.text_frames or data.text when the file gives them, else the
 * color values. With a capped color scale (data.z_cap, charts/SCHEMA.md) z
 * holds min(value, cap) for color only, and these are the true values the
 * cells, the tooltips and the table show (DECISIONS.md G3.15).
 */
export function printedValues(chart: HeatmapChart, frameKey: string | null): Num[][] {
  const d = chart.data
  const frame = frameKey ? d.frames?.[frameKey] : undefined
  if (!frame) return d.text ?? d.z
  const text = d.text_frames?.[frameKey as string]
  if (text) return text
  // Only data.text: it belongs to the frame equal to data.z.
  if (d.text && JSON.stringify(frame) === JSON.stringify(d.z)) return d.text
  return frame
}

/** A round step (1, 2 or 5 times a power of ten) near `raw`. */
function niceStep(raw: number): number {
  if (!(raw > 0) || !Number.isFinite(raw)) return 1
  const p = 10 ** Math.floor(Math.log10(raw))
  const f = raw / p
  return (f < 1.5 ? 1 : f < 3.5 ? 2 : f < 7.5 ? 5 : 10) * p
}

/**
 * Color bar ticks for a capped scale: round numbers up to the cap, and the
 * cap itself labeled "5 or more", since every cell at or above it gets the
 * same deepest shade while the cell prints its true value. On phones the bar
 * lies flat and is only 100 to 220px wide, with its right end at the chart's
 * edge: "5 or more" ran past the edge (Plotly dropped it) or, kept inside,
 * crowded the other labels until Plotly tilted them all. So the flat bar
 * says "5+", which fits like a plain number.
 */
function capTicks(zmin: number, cap: number, flat: boolean): PlotObj {
  const step = niceStep((cap - zmin) / 5)
  const vals: number[] = []
  for (let v = Math.ceil(zmin / step - 1e-9) * step; v < cap - step / 2; v += step) vals.push(Number(v.toPrecision(12)))
  vals.push(cap)
  const top = flat ? `${formatNumber(cap)}+` : `${formatNumber(cap)} or more`
  return {
    tickmode: 'array',
    tickvals: vals,
    ticktext: vals.map((v) => (v === cap ? top : formatNumber(v))),
  }
}

function buildHeatmap(chart: HeatmapChart, opts: FigureOptions): Part {
  const { narrow } = opts
  const d = chart.data
  const frames = d.frames ?? {}
  const shownFrame = opts.frameKey && frames[opts.frameKey] ? opts.frameKey : null
  const z = shownFrame ? frames[shownFrame] : d.z
  // What the cells, tooltips and table print: the true values when the color is capped.
  const values = printedValues(chart, shownFrame)
  // One color range for every frame, so colors mean the same thing in every year.
  const every = finite([d.z, ...Object.values(frames)].flat(2))
  let zmin = every.length ? Math.min(...every) : 0
  let zmax = every.length ? Math.max(...every) : 1
  const diverging = typeof d.zmid === 'number'
  let colorscale = diverging ? DIVERGING_SCALE : SEQUENTIAL_SCALE
  if (diverging) {
    // The neutral gray sits at zmid. The range keeps the data's own ends (and
    // zmid), so an index that cannot go below 0, such as RCA, shows no
    // negative ticks, and each side of zmid gets the full red or blue ramp.
    const mid = d.zmid as number
    zmin = Math.min(zmin, mid)
    zmax = Math.max(zmax, mid)
    if (zmax === zmin) {
      zmin = mid - 1
      zmax = mid + 1
    }
    colorscale = centeredScale(DIVERGING_SCALE, (mid - zmin) / (zmax - zmin))
  }
  const text = values.map((row) => row.map(formatNumber))
  const cells = d.x.length * d.y.length
  // With the year slider, the year shown is part of the figure itself (color
  // bar title and tooltips), so a saved image or a tooltip always says it.
  const shownYear = shownFrame
  const rawScaleTitle = shownYear ? `${chart.units}, ${shownYear}` : chart.units
  const layout = baseLayout(narrow)
  layout.hovermode = 'closest'
  layout.xaxis = { ...axis(chart.x_label, { narrow, category: true }), showline: false, ticks: '' }
  layout.yaxis = { ...axis(chart.y_label, { narrow, category: true, reversed: true }), showline: false, ticks: '' }

  // Phones: long row names ("HS 28 Inorganic chemicals (phosphoric acid)")
  // wrap onto short lines, so the cells keep room for their numbers.
  const rowNames = d.y.map(String)
  const wrapAt = 22
  let rowHeight = narrow ? 34 : 40
  let labelChars = Math.max(0, ...rowNames.map((r) => r.length))
  // Width of one character of the row names, in pixels (12px desktop, 10px phone).
  let charWidth = narrow ? 5.6 : 6.4
  if (narrow && labelChars > wrapAt) {
    const wrapped = rowNames.map((r) => wrapLabel(r, wrapAt))
    const lines = Math.max(...wrapped.map((w) => w.split('<br>').length))
    Object.assign(layout.yaxis as PlotObj, {
      tickmode: 'array',
      tickvals: rowNames,
      ticktext: wrapped,
      tickfont: { size: 10, color: INK.muted },
    })
    rowHeight = Math.max(rowHeight, 12 * lines + 8)
    labelChars = Math.max(...wrapped.flatMap((w) => w.split('<br>').map((l) => l.length)))
    charWidth = 5.0
  }
  // Numbers go in the cells in a size that fits the longest one in any year,
  // so a long value such as 0.0000345 is never cut to a different-looking
  // number at the edge. Below 8px (10px on a phone, where smaller numbers
  // cannot be read) they are left out. The colors, the tooltips and the table
  // view always have them.
  const plotWidth = (narrow ? 344 : 720) - labelChars * charWidth - 42
  const cellWidth = plotWidth / Math.max(1, d.x.length)
  // Sized by the longest number printed in any year (the true values when the color is capped).
  const printed = finite([printedValues(chart, null), ...Object.keys(frames).map((k) => printedValues(chart, k))].flat(2))
  const longest = Math.max(1, ...printed.map((v) => formatNumber(v).length))
  const cellFont = Math.min(narrow ? 10 : 12, Math.floor((cellWidth - 4) / (longest * 0.56)))
  const cellText = cells <= 150 && cellFont >= (narrow ? 10 : 8)
  // On phones the color bar lies flat above the cells, so its title wraps to their width.
  const scaleTitle = narrow ? wrapLabel(rawScaleTitle, Math.max(20, Math.floor(plotWidth / 6.2))) : escapePlotly(rawScaleTitle)

  const colorbar: PlotObj = narrow
    ? {
        orientation: 'h',
        x: 0,
        xanchor: 'left',
        y: 1.02,
        yanchor: 'bottom',
        len: 1,
        thickness: 10,
        outlinewidth: 0,
        title: { text: scaleTitle, side: 'top', font: { size: 11, color: INK.secondary } },
        tickfont: { size: 11, color: INK.muted },
      }
    : {
        thickness: 12,
        outlinewidth: 0,
        len: 1,
        title: { text: scaleTitle, side: 'right', font: { size: 12, color: INK.secondary } },
        tickfont: { size: 11, color: INK.muted },
      }
  // A capped scale that some cell reaches labels its top "5 or more" ("5+" on a phone's flat bar).
  if (typeof d.z_cap === 'number' && zmax >= d.z_cap && d.z_cap > zmin) Object.assign(colorbar, capTicks(zmin, d.z_cap, narrow))

  const data: PlotObj[] = [
    {
      type: 'heatmap',
      x: d.x.map(String),
      y: d.y.map(String),
      z,
      zmin,
      zmax,
      colorscale,
      xgap: 2,
      ygap: 2,
      hoverongaps: false,
      text,
      texttemplate: cellText ? '%{text}' : undefined,
      textfont: { size: cellFont, family: FONT_STACK },
      colorbar,
      hovertemplate:
        `${escapePlotly(chart.y_label ?? '')}: %{y}<br>${escapePlotly(chart.x_label ?? '')}: %{x}` +
        `<br><b>%{text}</b> ${escapePlotly(chart.units)}${shownYear ? ` in ${escapePlotly(shownYear)}` : ''}<extra></extra>`,
    },
  ]
  // Phones: a long x-axis title takes more lines, and the chart grows by their height.
  const titleLines = narrow ? fitPhoneXTitle(layout, labelChars * charWidth, opts.small === true) : 0
  const height =
    Math.min(narrow ? 1100 : 760, Math.max(narrow ? 300 : 320, d.y.length * rowHeight + 150)) + titleLines * TITLE_LINE_PX
  const columns = [chart.y_label ?? '', ...d.x.map(String)]
  // The table and its CSV hold the true values, never the capped color values.
  const rows: Cell[][] = d.y.map((y, i) => [String(y), ...(values[i] ?? [])])
  const when = opts.frameKey ? ` Showing ${opts.frameKey}.` : ''
  const capNote =
    // "Colours", as the chart text on the same card spells it.
    typeof d.z_cap === 'number' && zmax >= d.z_cap ? ` Colours stop at ${formatNumber(d.z_cap)}, but every number here is the true value.` : ''
  return {
    data,
    layout,
    height,
    table: { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.${when}${capNote}` },
  }
}

function buildRadar(chart: RadarChart, opts: FigureOptions): Part {
  const { narrow } = opts
  const axes = chart.data.axes
  const picked = pickSeries<RadarSeries>(chart.data.series, opts)
  const shown = picked.map((p) => p.s)
  const allVals = finite(shown.flatMap((s) => s.values))
  const layout = baseLayout(narrow)
  layout.showlegend = shown.length >= 2
  layout.hovermode = 'closest'
  layout.margin = { l: 8, r: 8, t: 8, b: 8, pad: 0 }
  // Axis names sit outside the circle, so the circle gets a smaller box than
  // the plot (room at the sides for wrapped names, room on top for the
  // legend, and room below for the bottom name). On a laptop the circle fills
  // the box's height, so the bottom name needs about 30px under the box:
  // with less, "Regulatory Quality" on the WGI radar was cut at 1280 and
  // 1440px (DECISIONS.md G3.15). On a phone the circle fills the box's width,
  // and under 360px "Effectiveness" needs a slightly narrower box.
  const theta = axes.map((a) => wrapLabel(a, narrow ? 11 : 20))
  layout.polar = {
    bgcolor: INK.surface,
    domain: narrow
      ? { x: opts.small ? [0.23, 0.77] : [0.2, 0.8], y: [0.05, 0.86] }
      : { x: [0.1, 0.9], y: [0.08, 0.89] },
    radialaxis: {
      visible: true,
      rangemode: allVals.every((v) => v >= 0) ? 'tozero' : 'normal',
      gridcolor: INK.grid,
      linecolor: INK.axis,
      showline: false,
      tickfont: { size: 10, color: INK.muted },
      // Draw the radial scale between the first two spokes, not on top of one.
      angle: 90 - 180 / axes.length,
      separatethousands: true,
    },
    angularaxis: {
      tickfont: { size: narrow ? 10 : 12, color: INK.secondary },
      gridcolor: INK.grid,
      linecolor: INK.axis,
      direction: 'clockwise',
      rotation: 90,
    },
  }
  const close = <T,>(arr: T[]) => [...arr, arr[0]]
  const data = picked.map(({ s, style }) => ({
    type: 'scatterpolar',
    mode: 'lines+markers',
    name: s.name,
    r: close(s.values),
    theta: close(theta),
    fill: 'toself',
    fillcolor: withAlpha(style.color, 0.08),
    line: { color: style.color, width: 2, dash: style.dash },
    marker: { color: style.color, symbol: style.symbol, size: 8, line: { color: INK.surface, width: 1.5 } },
    customdata: close(s.values.map(formatNumber)),
    hovertemplate: `%{theta}<br><b>%{customdata}</b> ${escapePlotly(chart.units)}<extra>${escapePlotly(s.name)}</extra>`,
  }))
  const columns = ['Dimension', ...shown.map((s) => s.name)]
  const rows: Cell[][] = axes.map((a, i) => [a, ...shown.map((s) => s.values[i] ?? null)])
  return {
    data,
    layout,
    height: narrow ? 380 : 460,
    table: { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.` },
  }
}

/** "total" when each parent's value already includes its children, else "remainder". */
function branchValues(labels: string[], parents: string[], values: number[]): 'total' | 'remainder' {
  const valueOf = new Map(labels.map((l, i) => [l, values[i]]))
  const childSum = new Map<string, number>()
  parents.forEach((p, i) => {
    if (p) childSum.set(p, (childSum.get(p) ?? 0) + values[i])
  })
  if (!childSum.size) return 'remainder'
  for (const [p, sum] of childSum) {
    const v = valueOf.get(p)
    if (v === undefined || v + 1e-9 * Math.max(1, Math.abs(sum)) < sum) return 'remainder'
  }
  return 'total'
}

function buildTreemap(chart: TreemapChart, opts: FigureOptions): Part {
  const { narrow } = opts
  const { labels, parents, values } = chart.data
  const layout = baseLayout(narrow)
  layout.margin = { l: 4, r: 4, t: 4, b: 4, pad: 0 }
  layout.treemapcolorway = [...SERIES_COLORS]
  layout.extendtreemapcolors = true
  const data: PlotObj[] = [
    {
      type: 'treemap',
      labels: labels.map(escapePlotly),
      parents: parents.map(escapePlotly),
      values,
      branchvalues: branchValues(labels, parents, values),
      customdata: values.map(formatNumber),
      texttemplate: '<b>%{label}</b><br>%{customdata}',
      textfont: { family: FONT_STACK, size: narrow ? 12 : 13 },
      hovertemplate: `<b>%{label}</b><br>%{customdata} ${escapePlotly(chart.units)}<br>%{percentRoot:.1%} of the total<extra></extra>`,
      marker: { line: { color: INK.surface, width: 2 } },
      tiling: { pad: 2 },
      pathbar: { visible: true, thickness: 22, textfont: { size: 12 } },
      root: { color: '#f4f3ef' },
    },
  ]
  const rows: Cell[][] = labels.map((l, i) => [l, parents[i] || null, values[i]])
  return {
    data,
    layout,
    height: narrow ? 380 : 460,
    table: {
      columns: ['Name', 'Part of', `Value (${chart.units})`],
      rows,
      caption: `Data behind the chart. Values in ${chart.units}.`,
    },
  }
}
