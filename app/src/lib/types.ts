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

export interface Rank {
  global?: number
  global_n?: number
  regional?: number
  regional_n?: number
  year?: number | string
  index?: string
}

export interface XYSeries {
  name: string
  iso3?: string
  x: (string | number | null)[]
  y: Num[]
  size?: Num[]
  label?: (string | null)[]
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
  /** Paths under public/data for the Markdown and CSV documents, or null when missing. */
  docs: {
    prompts: string | null
    other_tools: string | null
    ai_checks: string | null
    manifest: string | null
  }
}
