// Turns a validated chart file into a Plotly figure and a matching table view.
// Chart look: thin marks, hairline grid on the value axis only, legend above
// the plot, values first in tooltips, no zoom or drag (so phones can scroll).

import {
  DIVERGING_SCALE,
  FONT_STACK,
  INK,
  SEQUENTIAL_SCALE,
  SERIES_COLORS,
  withAlpha,
} from './colors'
import { escapePlotly, formatNumber, isYearLike } from './format'
import type { SeriesStyle } from './peers'
import type {
  Cell,
  ChartSpec,
  HeatmapChart,
  Num,
  RadarChart,
  RadarSeries,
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

export interface FigureModel {
  data: PlotObj[]
  layout: PlotObj
  config: PlotObj
  height: number
  table: TableModel
  ariaLabel: string
  /**
   * On phones the legend is drawn as HTML above the chart (it wraps like
   * text). On wider screens this is empty and Plotly draws the legend.
   */
  htmlLegend: LegendItem[]
}

export interface FigureOptions {
  narrow: boolean
  /** For series and radar charts: the series to draw and their styles, same order. */
  series?: { index: number; style: SeriesStyle }[]
  /** For heatmaps with a year slider: the frame to show. */
  frameKey?: string | null
}

export type PlotChart = Exclude<ChartSpec, TableChart>

/** Optional app extension fields that charts/SCHEMA.md does not list. */
interface Extensions {
  x_scale?: unknown
  y_scale?: unknown
}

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

type Partial3 = Pick<FigureModel, 'data' | 'layout' | 'height' | 'table'>

function legendItems(data: PlotObj[]): LegendItem[] {
  return data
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

function withCommon(chart: PlotChart, opts: FigureOptions, part: Partial3): FigureModel {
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
    ...part,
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

/** Break a long label into short lines for Plotly (radar axis names). */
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

function finite(values: Num[]): number[] {
  return values.filter((v): v is number => typeof v === 'number' && Number.isFinite(v))
}

function lastValidIndex(ys: Num[]): number {
  for (let i = ys.length - 1; i >= 0; i--) if (typeof ys[i] === 'number') return i
  return -1
}

/** Union of x values across series, keeping first-seen order (years sorted). */
function unionX(series: XYSeries[]): (string | number)[] {
  const seen = new Map<string, string | number>()
  for (const s of series) for (const x of s.x) if (x !== null && !seen.has(String(x))) seen.set(String(x), x)
  const xs = [...seen.values()]
  if (xs.every(isYearLike)) xs.sort((a, b) => Number(a) - Number(b))
  return xs
}

function seriesTable(chart: SeriesChart, shown: XYSeries[]): TableModel {
  const xs = unionX(shown)
  const columns = [chart.x_label ?? 'x', ...shown.map((s) => s.name)]
  const rows: Cell[][] = xs.map((x) => [
    x,
    ...shown.map((s) => {
      const i = s.x.findIndex((v) => v !== null && String(v) === String(x))
      return i >= 0 ? s.y[i] : null
    }),
  ])
  return { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.` }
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
  if (!xs.length || xs.some((x) => typeof x !== 'string' || isYearLike(x))) return false
  const longest = Math.max(...xs.map((x) => String(x).length))
  return longest > 14 || (narrow && xs.length > 6)
}

function buildSeries(chart: SeriesChart, opts: FigureOptions): Partial3 {
  const { narrow } = opts
  const picked = pickSeries(chart.data.series, opts)
  const shown = picked.map((p) => p.s)
  const layout = baseLayout(narrow)
  const allX = shown.flatMap((s) => s.x)
  const years = yearRange(allX)
  const allY = finite(shown.flatMap((s) => s.y))
  const ext = chart as SeriesChart & Extensions
  layout.showlegend = shown.length >= 2

  if (chart.type === 'line') {
    const yMin = allY.length ? Math.min(...allY) : 0
    const yMax = allY.length ? Math.max(...allY) : 1
    const ends = shown.map((s) => s.y[lastValidIndex(s.y)]).filter((v): v is number => typeof v === 'number')
    const endLabels = !narrow && shown.length >= 2 && shown.length <= 6 && endLabelsFit(ends, [yMin, yMax])
    const longestName = Math.max(0, ...shown.map((s) => s.name.length))

    layout.hovermode = 'x unified'
    layout.xaxis = axis(chart.x_label, { narrow, years, category: !years && allX.some((x) => typeof x === 'string') })
    layout.yaxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: ext.y_scale === 'log' })
    if (ext.y_scale === 'log') Object.assign(layout.yaxis as PlotObj, logTicks(allY))
    if (endLabels) layout.margin = { l: 8, r: Math.min(170, 18 + longestName * 7.2), t: 8, b: 8, pad: 0 }

    const data = picked.map(({ s, style }) => {
      const last = lastValidIndex(s.y)
      const name = escapePlotly(s.name)
      return {
        type: 'scatter',
        mode: endLabels ? 'lines+markers+text' : 'lines+markers',
        name: s.name,
        x: s.x,
        y: s.y,
        connectgaps: false,
        line: { color: style.color, width: 2, dash: style.dash, shape: 'linear' },
        marker: {
          color: style.color,
          symbol: style.symbol,
          size: s.y.map((_, i) => (i === last ? 9 : 0)),
          line: { color: INK.surface, width: s.y.map((_, i) => (i === last ? 2 : 0)) },
        },
        text: endLabels ? s.y.map((_, i) => (i === last ? name : '')) : undefined,
        textposition: 'middle right',
        textfont: { size: 12, color: INK.secondary, family: FONT_STACK },
        cliponaxis: false,
        customdata: s.y.map(formatNumber),
        hovertemplate: `<b>%{customdata}</b>  ${name}<extra></extra>`,
      }
    })
    return { data, layout, height: narrow ? 330 : 400, table: seriesTable(chart, shown) }
  }

  // bar and stacked_bar
  const horizontal = isHorizontalBar(shown, narrow)
  const stacked = chart.type === 'stacked_bar'
  layout.barmode = stacked ? 'stack' : 'group'
  layout.bargap = 0.35
  layout.bargroupgap = 0.08
  layout.barcornerradius = 3
  layout.hovermode = horizontal ? 'y unified' : 'x unified'
  const categoryAxis = axis(chart.x_label, {
    narrow,
    years,
    category: !years,
    reversed: horizontal,
  })
  const valueAxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: ext.y_scale === 'log' })
  layout.xaxis = horizontal ? valueAxis : categoryAxis
  layout.yaxis = horizontal ? categoryAxis : valueAxis

  const data = picked.map(({ s, style }) => {
    const name = escapePlotly(s.name)
    return {
      type: 'bar',
      orientation: horizontal ? 'h' : 'v',
      name: s.name,
      x: horizontal ? s.y : s.x,
      y: horizontal ? s.x : s.y,
      marker: { color: style.color, line: { color: INK.surface, width: stacked ? 1.5 : 0 } },
      customdata: s.y.map(formatNumber),
      hovertemplate: `<b>%{customdata}</b>  ${name}<extra></extra>`,
    }
  })
  const nCats = unionX(shown).length
  const height = horizontal
    ? Math.min(900, Math.max(narrow ? 300 : 320, nCats * (stacked ? 30 : 22 + 12 * shown.length) + 120))
    : narrow
      ? 330
      : 400
  return { data, layout, height, table: seriesTable(chart, shown) }
}

function buildScatter(chart: SeriesChart, opts: FigureOptions): Partial3 {
  const { narrow } = opts
  const picked = pickSeries(chart.data.series, opts)
  const shown = picked.map((p) => p.s)
  const ext = chart as SeriesChart & Extensions
  const layout = baseLayout(narrow)
  layout.showlegend = shown.length >= 2
  layout.hovermode = 'closest'
  const allX = shown.flatMap((s) => s.x)
  const years = yearRange(allX)
  layout.xaxis = axis(chart.x_label, {
    narrow,
    grid: true,
    years,
    numeric: !years,
    category: !years && allX.some((x) => typeof x === 'string'),
    log: ext.x_scale === 'log',
  })
  layout.yaxis = axis(chart.y_label, { narrow, grid: true, numeric: true, log: ext.y_scale === 'log' })
  if (ext.x_scale === 'log') Object.assign(layout.xaxis as PlotObj, logTicks(allX))
  if (ext.y_scale === 'log') Object.assign(layout.yaxis as PlotObj, logTicks(shown.flatMap((s) => s.y)))

  const allSizes = finite(shown.flatMap((s) => s.size ?? []))
  const maxSize = allSizes.length ? Math.max(...allSizes) : 0
  const maxPx = narrow ? 34 : 46
  const totalPoints = shown.reduce((n, s) => n + s.x.length, 0)
  const showLabels = totalPoints <= 15

  const data = picked.map(({ s, style }) => {
    const name = escapePlotly(s.name)
    const labels = s.label ?? s.x.map(() => null)
    const sized = Array.isArray(s.size) && maxSize > 0
    return {
      type: 'scatter',
      mode: showLabels && s.label ? 'markers+text' : 'markers',
      name: s.name,
      x: s.x,
      y: s.y,
      text: s.label ? labels.map((l) => escapePlotly(l ?? '')) : undefined,
      textposition: 'top center',
      textfont: { size: 11, color: INK.secondary, family: FONT_STACK },
      cliponaxis: false,
      marker: {
        color: withAlpha(style.color, 0.85),
        symbol: style.symbol,
        size: sized ? s.size!.map((v) => (typeof v === 'number' ? v : 0)) : 10,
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
  return {
    data,
    layout,
    height: narrow ? 360 : 440,
    table: { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.` },
  }
}

export function sortedFrameKeys(chart: HeatmapChart): string[] {
  const keys = Object.keys(chart.data.frames ?? {})
  return keys.sort((a, b) => (isYearLike(a) && isYearLike(b) ? Number(a) - Number(b) : a.localeCompare(b)))
}

function buildHeatmap(chart: HeatmapChart, opts: FigureOptions): Partial3 {
  const { narrow } = opts
  const d = chart.data
  const frames = d.frames ?? {}
  const z = opts.frameKey && frames[opts.frameKey] ? frames[opts.frameKey] : d.z
  // One color range for every frame, so colors mean the same thing in every year.
  const every = finite([d.z, ...Object.values(frames)].flat(2))
  let zmin = every.length ? Math.min(...every) : 0
  let zmax = every.length ? Math.max(...every) : 1
  const diverging = typeof d.zmid === 'number'
  if (diverging) {
    const mid = d.zmid as number
    const dev = Math.max(Math.abs(zmax - mid), Math.abs(mid - zmin)) || 1
    zmin = mid - dev
    zmax = mid + dev
  }
  const text = z.map((row) => row.map(formatNumber))
  const cells = d.x.length * d.y.length
  const layout = baseLayout(narrow)
  layout.hovermode = 'closest'
  layout.xaxis = { ...axis(chart.x_label, { narrow, category: true }), showline: false, ticks: '' }
  layout.yaxis = { ...axis(chart.y_label, { narrow, category: true, reversed: true }), showline: false, ticks: '' }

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
        title: { text: escapePlotly(chart.units), side: 'top', font: { size: 11, color: INK.secondary } },
        tickfont: { size: 11, color: INK.muted },
      }
    : {
        thickness: 12,
        outlinewidth: 0,
        len: 1,
        title: { text: escapePlotly(chart.units), side: 'right', font: { size: 12, color: INK.secondary } },
        tickfont: { size: 11, color: INK.muted },
      }

  const data: PlotObj[] = [
    {
      type: 'heatmap',
      x: d.x.map(String),
      y: d.y.map(String),
      z,
      zmin,
      zmax,
      colorscale: diverging ? DIVERGING_SCALE : SEQUENTIAL_SCALE,
      xgap: 2,
      ygap: 2,
      hoverongaps: false,
      text,
      texttemplate: cells <= 150 ? '%{text}' : undefined,
      textfont: { size: narrow ? 10 : 12, family: FONT_STACK },
      colorbar,
      hovertemplate:
        `${escapePlotly(chart.y_label ?? '')}: %{y}<br>${escapePlotly(chart.x_label ?? '')}: %{x}` +
        `<br><b>%{text}</b> ${escapePlotly(chart.units)}<extra></extra>`,
    },
  ]
  const height = Math.min(760, Math.max(narrow ? 300 : 320, d.y.length * (narrow ? 34 : 40) + 150))
  const columns = [chart.y_label ?? '', ...d.x.map(String)]
  const rows: Cell[][] = d.y.map((y, i) => [String(y), ...(z[i] ?? [])])
  const when = opts.frameKey ? ` Showing ${opts.frameKey}.` : ''
  return { data, layout, height, table: { columns, rows, caption: `Data behind the chart. Values in ${chart.units}.${when}` } }
}

function buildRadar(chart: RadarChart, opts: FigureOptions): Partial3 {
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
  // the plot (room at the sides for wrapped names, room on top for the legend).
  const theta = axes.map((a) => wrapLabel(a, narrow ? 11 : 20))
  layout.polar = {
    bgcolor: INK.surface,
    domain: narrow ? { x: [0.2, 0.8], y: [0.05, 0.86] } : { x: [0.1, 0.9], y: [0.03, 0.89] },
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

function buildTreemap(chart: TreemapChart, opts: FigureOptions): Partial3 {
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
