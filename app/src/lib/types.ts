// Types for the chart files described in charts/SCHEMA.md and for the
// site index written by scripts/prepare-data.mjs.

export const CHART_TYPES = [
  'line',
  'bar',
  'stacked_bar',
  'scatter',
  'heatmap',
  'radar',
  'table',
  'treemap',
] as const
export type ChartType = (typeof CHART_TYPES)[number]

export const SECTIONS = ['1', '2', '3', '4', '5', '6', '7', '9', 'gravity', 'home'] as const
export type SectionId = (typeof SECTIONS)[number]

/** Types that do not need x_label and y_label (same rule as validate_charts.py). */
export const AXES_NOT_NEEDED: readonly ChartType[] = ['table', 'radar', 'treemap']

export const SERIES_TYPES: readonly ChartType[] = ['line', 'bar', 'stacked_bar', 'scatter']

export type Num = number | null
export type Cell = string | number | null

export interface Source {
  name: string
  url: string
  retrieved: string
}

/**
 * A rank. "global" is null (with global_n 0) when only a regional rank exists,
 * for example s9-rer-under-peg, where the IMF series covers Africa only.
 */
export interface Rank {
  global?: number | null
  global_n?: number | null
  regional?: number | null
  regional_n?: number | null
  year?: number | string
  index?: string
}

/** Line styles a series may ask for with "dash" (Plotly names). */
export const DASHES = ['solid', 'dot', 'dash', 'dashdot', 'longdash', 'longdashdot'] as const
export type Dash = (typeof DASHES)[number]

export interface XYSeries {
  name: string
  iso3?: string
  x: (string | number | null)[]
  y: Num[]
  size?: Num[]
  label?: (string | null)[]
  /**
   * Optional line style ("dot", "dash", ...). In bar and stacked_bar charts a
   * series with a dash is drawn as a line over the bars (s9-inflation-gap).
   */
  dash?: string
  /** Older spelling of "dash" in some files: "dashed", "dotted" or "solid" (s3-fuel-export-share). */
  style?: string
  /** Optional: the series is an outlook or forecast (s9 World Bank lines). Drawn dotted. */
  forecast?: boolean
  /**
   * Optional: the series continues an earlier series with the same iso3 and
   * holds preliminary values (s6 "Senegal, 2025 preliminary"). It keeps that
   * series' color.
   */
  preliminary?: boolean
  /** Optional Plotly-style mode: "lines", "markers" or "lines+markers" (gravity charts). */
  mode?: string
}

/**
 * A dated event marked on a chart (s1-income-timeline, s9 charts). With a
 * numeric "y" it is drawn as a numbered marker on the line, without one as a
 * dotted vertical line.
 */
export interface ChartEvent {
  id?: string
  x: string | number
  date?: string
  label: string
  description?: string
  /** "core" or "optional". Optional events are drawn smaller. */
  priority?: string
  y?: number | null
  /** Order of events that share a year (0 first). */
  same_year_index?: number
  phase?: string
  sources?: string[]
}

/** A labeled guide line, e.g. {"axis": "y", "value": 1151, "label": "1960 level"}. */
export interface ReferenceLine {
  axis: 'x' | 'y'
  value: number | string
  label?: string
}

export interface SeriesData {
  series: XYSeries[]
}

export interface HeatmapData {
  x: (string | number)[]
  y: (string | number)[]
  z: Num[][]
  frames?: Record<string, Num[][]>
  /** Optional app extension: center a diverging color scale on this value (e.g. 1 for RCA). */
  zmid?: number
  /**
   * Optional, with a capped color scale: where the color stops. z and frames
   * then hold the capped values, for color only.
   */
  z_cap?: number
  /** Optional: the true value of every cell of z, printed in the cell, the tooltip and the table. */
  text?: Num[][]
  /** Optional: the true values of every frame, same keys as frames. */
  text_frames?: Record<string, Num[][]>
}

export interface RadarSeries {
  name: string
  iso3?: string
  values: Num[]
}

export interface RadarData {
  axes: string[]
  series: RadarSeries[]
}

export interface TableData {
  columns: string[]
  rows: Cell[][]
}

export interface TreemapData {
  labels: string[]
  parents: string[]
  values: number[]
}

interface ChartBase {
  id: string
  section: SectionId
  title: string
  subtitle?: string
  units: string
  sources: Source[]
  note: string
  takeaway: string
  rubric_rows: string[]
  script: string
  x_label?: string
  y_label?: string
  peer_switcher?: boolean
  year_slider?: boolean
  rank?: Rank
  /** Set to true only in test files under app/mock and app/tests. */
  mock?: boolean
  /** Optional "log" axes (gravity charts). */
  x_scale?: string
  y_scale?: string
  /** Optional dated events (see ChartEvent). */
  events?: ChartEvent[]
  /**
   * Optional x values whose points are preliminary, estimates or forecasts.
   * They are drawn lighter (G1.4). When the chart has series with
   * "forecast": true, the marks apply to those series only, otherwise to every
   * series.
   */
  preliminary_x?: (string | number)[]
  /** Optional labeled guide lines. */
  reference_lines?: ReferenceLine[]
}

export type SeriesChart = ChartBase & { type: 'line' | 'bar' | 'stacked_bar' | 'scatter'; data: SeriesData }
export type HeatmapChart = ChartBase & { type: 'heatmap'; data: HeatmapData }
export type RadarChart = ChartBase & { type: 'radar'; data: RadarData }
export type TableChart = ChartBase & { type: 'table'; data: TableData }
export type TreemapChart = ChartBase & { type: 'treemap'; data: TreemapData }

export type ChartSpec = SeriesChart | HeatmapChart | RadarChart | TableChart | TreemapChart

/** One row of public/data/index.json "charts". */
export interface ChartIndexEntry {
  id: string
  /** Path under public/data, e.g. "charts/s3-openness.json". */
  file: string
  /** Where the file came from in the repo, e.g. "charts/s3-openness.json" or "app/mock/mock-line.json". */
  source: string
  section: string | null
  title: string | null
  type: string | null
  peer_switcher: boolean
  year_slider: boolean
  /** The chart's rubric_rows, for "Answers by question" and "Questions on this page". */
  rubric_rows: string[]
  /** The chart's rank, or null. */
  rank: Rank | null
  mock: boolean
  fixture: boolean
}

export interface SiteIndex {
  generated: string
  mode: 'production' | 'mock'
  charts: ChartIndexEntry[]
  /** Page text files available in public/data/content, without ".md" (e.g. "home", "s3"). */
  content: string[]
  /** Config files available in public/data/config, without ".json" (e.g. "peers", "class_links"). */
  config: string[]
  /**
   * Web addresses of the official texts outside the approved list that real
   * charts cite (sources marked "outside_approved_list", DECISIONS.md R3),
   * sorted. The Methods data dictionary marks their publishers.
   */
  official_texts: string[]
  /** Paths under public/data for the Markdown and CSV documents, or null when missing. */
  docs: {
    prompts: string | null
    other_tools: string | null
    ai_checks: string | null
    manifest: string | null
  }
}
