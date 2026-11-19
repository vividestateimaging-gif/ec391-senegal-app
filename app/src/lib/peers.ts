// Reads config/peers.json and decides each series' color and line style, so a
// country keeps the same color on every chart and when the peer switcher
// changes. The rules, in plain words (app/README.md has the same list):
//
// 1. On a chart that compares economies (two or more iso3 codes, regional and
//    world aggregates included), the color names the economy. Senegal is blue,
//    the default peers keep fixed colors, other countries take the switcher
//    colors. Senegal's blue is never given to another country.
// 2. Aggregates (the regional aggregate, WLD, SSA, SSF and the blocs listed in
//    peers.json, such as WAEMU) are gray with a dash pattern. On such a chart,
//    series without an iso3 (medians, class benchmarks, fitted lines,
//    "not specified") are gray references too.
// 3. Several series of one economy keep its color and differ by line style.
//    Names written "Economy: variant" give the same variant the same style in
//    every economy (TiVA solid and Eora dashed for every country).
// 4. On a chart about one economy (every series has the same iso3, or none
//    has one), the series are measures or parts of a whole, so the color names
//    the measure, in the palette's checked order, starting with the economy's
//    own color. Line series named "Group: variant" or "Group (qualifier)"
//    share the group's color and differ by line style (imports in one color,
//    exports in another). The lower and upper edges of a band take the color
//    of the line before them.
// 5. A "dash" (or the older "style": "dashed") in the chart file wins. Forecast
//    and preliminary series are dotted. A series flagged "preliminary"
//    continues the earlier series with the same iso3 and keeps its color.
// 6. Two series that would still look the same (same color and line style, or
//    two bars of one color) get a darker shade of that color.

import {
  AGGREGATE_COLOR,
  AGGREGATE_DASHES,
  OVERFLOW_COLOR,
  SERIES_COLORS,
  SERIES_SYMBOLS,
  SHADE_STEPS,
  VARIANT_DASHES,
  darken,
} from './colors'
import { DASHES, type Dash } from './types'
import { isObj } from './validate'

export interface PeerCountry {
  iso3: string
  name: string
  blocs: string[]
}

export interface PeersConfig {
  focus: string
  defaultPeers: string[]
  aggregate: { code: string; name: string } | null
  /** Bloc codes from "bloc_facts" (WAEMU, ECOWAS, AES). A series with one of them as its iso3 is a group, drawn gray. */
  blocs: string[]
  countries: Record<string, PeerCountry>
}

/** Used only when config/peers.json is missing. The site is about Senegal. */
export const FALLBACK_FOCUS = 'SEN'

/** Codes always treated as aggregates (drawn gray and dashed), besides the one in peers.json. */
const KNOWN_AGGREGATES = ['WLD', 'SSF', 'SSA']

/** Short names for the switcher, so "World" is never listed as the region. */
const AGGREGATE_NAMES: Record<string, string> = { WLD: 'World', SSF: 'Sub-Saharan Africa', SSA: 'Sub-Saharan Africa' }

const SLOT_COUNT = SERIES_COLORS.length

/** Tolerant parser: accepts countries as an object keyed by ISO3 or as a list. */
export function parsePeers(raw: unknown): PeersConfig | null {
  if (!isObj(raw)) return null
  const focus = typeof raw.focus === 'string' && raw.focus ? raw.focus.toUpperCase() : FALLBACK_FOCUS
  const countries: Record<string, PeerCountry> = {}
  const add = (code: unknown, v: unknown) => {
    if (typeof code !== 'string' || !code) return
    const iso3 = code.toUpperCase()
    const o = isObj(v) ? v : {}
    countries[iso3] = {
      iso3,
      name: typeof o.name === 'string' && o.name ? o.name : iso3,
      blocs: Array.isArray(o.blocs) ? o.blocs.filter((b): b is string => typeof b === 'string') : [],
    }
  }
  if (isObj(raw.countries)) {
    for (const [code, v] of Object.entries(raw.countries)) add(code, v)
  } else if (Array.isArray(raw.countries)) {
    for (const v of raw.countries) if (isObj(v)) add(v.iso3 ?? v.code, v)
  }
  const defaultPeers = Array.isArray(raw.default_peers)
    ? raw.default_peers.filter((c): c is string => typeof c === 'string').map((c) => c.toUpperCase())
    : []
  let aggregate: PeersConfig['aggregate'] = null
  if (isObj(raw.regional_aggregate) && typeof raw.regional_aggregate.code === 'string') {
    aggregate = {
      code: raw.regional_aggregate.code.toUpperCase(),
      name: typeof raw.regional_aggregate.name === 'string' ? raw.regional_aggregate.name : raw.regional_aggregate.code,
    }
  }
  const blocs = isObj(raw.bloc_facts) ? Object.keys(raw.bloc_facts).map((b) => b.toUpperCase()) : []
  return { focus, defaultPeers, aggregate, blocs, countries }
}

export function focusCode(peers: PeersConfig | null): string {
  return peers?.focus ?? FALLBACK_FOCUS
}

export function focusName(peers: PeersConfig | null): string {
  const code = focusCode(peers)
  return peers?.countries[code]?.name ?? 'Senegal'
}

export function regionName(peers: PeersConfig | null): string {
  return peers?.aggregate?.name ?? 'the region'
}

export function isAggregate(code: string | undefined, peers: PeersConfig | null): boolean {
  if (!code) return false
  const c = code.toUpperCase()
  return c === peers?.aggregate?.code || KNOWN_AGGREGATES.includes(c) || (peers?.blocs ?? []).includes(c)
}

/** The name the switcher shows for an aggregate: "Sub-Saharan Africa", "World", "WAEMU", else the series name. */
export function aggregateName(code: string, peers: PeersConfig | null, fallback: string): string {
  const c = code.toUpperCase()
  if (peers?.aggregate && c === peers.aggregate.code) return peers.aggregate.name
  return AGGREGATE_NAMES[c] ?? ((peers?.blocs ?? []).includes(c) ? c : fallback)
}

/** Color slots that belong to one country everywhere: focus first, then the default peers. */
export function fixedSlots(peers: PeersConfig | null): Map<string, number> {
  const m = new Map<string, number>()
  m.set(focusCode(peers), 0)
  ;(peers?.defaultPeers ?? []).slice(0, SLOT_COUNT - 1).forEach((c, i) => {
    if (!m.has(c)) m.set(c, i + 1)
  })
  return m
}

/** Slots the peer switcher can hand out to extra countries (after the fixed ones). */
export function dynamicSlotPool(peers: PeersConfig | null): number[] {
  const used = new Set(fixedSlots(peers).values())
  return Array.from({ length: SLOT_COUNT }, (_, i) => i).filter((i) => !used.has(i))
}

export interface SeriesStyle {
  color: string
  symbol: string
  dash: Dash
  /** Gray series: aggregates and references. */
  aggregate: boolean
  overflow: boolean
}

export interface StyleInput {
  name: string
  iso3?: string
  /** Optional line style from the chart file ("dot", "dash", ...). */
  dash?: unknown
  /** Older spelling some chart files use instead of "dash": "dashed", "dotted" or "solid". */
  style?: unknown
  /** Forecast series are dotted unless they set their own dash. */
  forecast?: unknown
  /** A preliminary series continues the earlier series with the same iso3 and keeps its color. */
  preliminary?: unknown
}

export interface StyleOptions {
  /** Which series are drawn now (peer switcher). Hidden series get a style but take no color. */
  visible?: readonly boolean[]
  /** Color slots the peer switcher handed out, by iso3. */
  dynamic?: ReadonlyMap<string, number>
  /** "bar" for bar and stacked bar charts: bars have no line style, so look-alikes differ by shade. */
  marks?: 'line' | 'bar'
}

/** Stable key for a series: its ISO3 code when present, otherwise its name. */
export function seriesKey(s: StyleInput): string {
  return s.iso3 ? s.iso3.toUpperCase() : `name:${s.name}`
}

export function asDash(v: unknown): Dash | null {
  return typeof v === 'string' && (DASHES as readonly string[]).includes(v) ? (v as Dash) : null
}

const STYLE_WORDS: Record<string, Dash> = { dashed: 'dash', dotted: 'dot', solid: 'solid', 'dash-dot': 'dashdot' }

/** The line style the chart file asks for: "dash" first, then the older "style" word. */
export function ownDash(s: { dash?: unknown; style?: unknown }): Dash | null {
  const d = asDash(s.dash)
  if (d) return d
  if (typeof s.style !== 'string') return null
  const w = s.style.trim().toLowerCase()
  return STYLE_WORDS[w] ?? asDash(w)
}

/** "95% band, lower", "upper bound": one edge of a band around the line before it. */
export function isBandEdge(name: string): boolean {
  return /\b(lower|upper)\b/i.test(name) && /\b(band|bound|bounds|interval|ci|confidence)\b/i.test(name)
}

/**
 * For each series flagged "preliminary": true, the index of the earlier
 * series with the same key that it continues (or -1).
 */
function continuationOf(series: StyleInput[]): number[] {
  return series.map((s, i) => {
    if (s.preliminary !== true) return -1
    const key = seriesKey(s)
    return series.findIndex((t, j) => j !== i && t.preliminary !== true && seriesKey(t) === key)
  })
}

const econOf = (s: StyleInput): string | null => (s.iso3 && s.iso3.trim() ? s.iso3.trim().toUpperCase() : null)

/** The "variant" part of "Economy: variant", lower case, or null. */
function variantLabel(name: string): string | null {
  const k = name.indexOf(': ')
  return k > 0 ? name.slice(k + 2).trim().toLowerCase() : null
}

/** The measure a line series belongs to: "Imports" in "Imports: BACI", "Overall fiscal balance" in "Overall fiscal balance (IMF WEO)". */
function measureGroup(name: string): string {
  const colon = name.indexOf(': ')
  if (colon > 0) return name.slice(0, colon).trim().toLowerCase()
  const paren = name.indexOf(' (')
  if (paren > 0) return name.slice(0, paren).trim().toLowerCase()
  return name.trim().toLowerCase()
}

type Kind = 'country' | 'gray' | 'measure'

/** Assign a color, marker and line style to every series (see the rules at the top of this file). */
export function assignStyles(series: StyleInput[], peers: PeersConfig | null, opts: StyleOptions = {}): SeriesStyle[] {
  const n = series.length
  const dynamic = opts.dynamic ?? new Map<string, number>()
  const bars = opts.marks === 'bar'
  const continues = continuationOf(series)
  const roots = series.map((_, i) => i).filter((i) => continues[i] < 0)
  const shown = (i: number) => opts.visible?.[i] ?? true

  const economies = [...new Set(roots.map((i) => econOf(series[i])).filter((e): e is string => e !== null))]
  const comparing = economies.length >= 2
  const anyEconomy = economies.length > 0

  // 1. Groups: series in one group share a color.
  const group: string[] = new Array(n).fill('')
  const kind: Kind[] = new Array(n).fill('measure')
  const band = series.map((s) => isBandEdge(s.name))
  let lastLine = -1
  for (const i of roots) {
    const s = series[i]
    if (band[i] && lastLine >= 0) {
      group[i] = group[lastLine]
      kind[i] = kind[lastLine]
      continue
    }
    lastLine = i
    const econ = econOf(s)
    if (econ === null && anyEconomy) {
      group[i] = 'ref'
      kind[i] = 'gray'
    } else if (comparing && econ !== null) {
      group[i] = `econ:${econ}`
      kind[i] = isAggregate(econ, peers) ? 'gray' : 'country'
    } else {
      // One economy (or none): each bar series is its own measure, line series group by name.
      group[i] = bars && !ownDash(s) ? `self:${i}` : `measure:${measureGroup(s.name)}`
      kind[i] = 'measure'
    }
  }
  const groupShown = (g: string) => series.some((_, i) => shown(i) && (group[i] === g || (continues[i] >= 0 && group[continues[i]] === g)))

  // 2. Variant number of each series inside its group (0 first). Labels after
  //    "Economy: " line variants up across economies.
  const useLabels = comparing && roots.some((i) => group[i].startsWith('econ:') && variantLabel(series[i].name) !== null)
  const labels: string[] = []
  const counts = new Map<string, number>()
  const variant: number[] = new Array(n).fill(0)
  const labeled: boolean[] = new Array(n).fill(false)
  for (const i of roots) {
    if (band[i]) continue
    const count = counts.get(group[i]) ?? 0
    counts.set(group[i], count + 1)
    const label = useLabels && group[i].startsWith('econ:') ? variantLabel(series[i].name) : null
    if (label !== null) {
      if (!labels.includes(label)) labels.push(label)
      variant[i] = labels.indexOf(label)
      labeled[i] = true
    } else {
      variant[i] = count
    }
  }

  // 3. Color slots per group.
  const fixed = fixedSlots(peers)
  const focus = focusCode(peers)
  const pool = dynamicSlotPool(peers)
  const slotOf = new Map<string, number>()
  const used = new Set<number>()
  const take = (g: string, order: number[]) => {
    const slot = order.find((s) => !used.has(s))
    if (slot === undefined) return
    slotOf.set(g, slot)
    used.add(slot)
  }
  // a) Countries with a fixed or switcher slot keep it, drawn or not, so no
  //    one else takes a hidden peer's color.
  for (const i of roots) {
    if (kind[i] !== 'country' || slotOf.has(group[i])) continue
    const econ = group[i].slice('econ:'.length)
    const slot = fixed.get(econ) ?? dynamic.get(econ)
    if (slot !== undefined && !used.has(slot)) {
      slotOf.set(group[i], slot)
      used.add(slot)
    }
  }
  // b) Other drawn countries: switcher colors first, then the colors of
  //    default peers that are not on this chart. Never Senegal's blue.
  const focusSlot = fixed.get(focus) ?? 0
  const spare = [...pool, ...[...fixed.values()].filter((s) => s !== focusSlot)]
  for (const i of roots) {
    if (kind[i] !== 'country' || slotOf.has(group[i]) || !groupShown(group[i])) continue
    take(group[i], spare)
  }
  // c) Measures: palette order from the economy's own color.
  const only = economies.length === 1 ? economies[0] : null
  const start = only !== null ? (fixed.get(only) ?? 0) : 0
  const measureOrder = [start, ...Array.from({ length: SLOT_COUNT }, (_, s) => s).filter((s) => s !== start)]
  if (only !== null && only !== focus) measureOrder.push(...measureOrder.splice(measureOrder.indexOf(focusSlot), 1))
  for (const i of roots) {
    if (kind[i] !== 'measure' || slotOf.has(group[i])) continue
    take(group[i], measureOrder)
  }

  // 4. Base style and line style per series.
  const styles: SeriesStyle[] = new Array(n)
  let grayDash = 0
  for (const i of roots) {
    const s = series[i]
    const own = ownDash(s)
    const soft: Dash | null = own ?? (s.forecast === true || s.preliminary === true ? 'dot' : null)
    if (kind[i] === 'gray') {
      let dash: Dash
      if (soft) dash = soft
      else if (band[i]) dash = 'dot'
      else if (labeled[i]) dash = VARIANT_DASHES[variant[i] % VARIANT_DASHES.length]
      else dash = AGGREGATE_DASHES[grayDash++ % AGGREGATE_DASHES.length]
      styles[i] = { color: AGGREGATE_COLOR, symbol: 'circle-open', dash, aggregate: true, overflow: false }
      continue
    }
    const slot = slotOf.get(group[i])
    const dash: Dash = soft ?? (band[i] ? 'dot' : VARIANT_DASHES[variant[i] % VARIANT_DASHES.length])
    styles[i] =
      slot === undefined
        ? { color: OVERFLOW_COLOR, symbol: 'circle', dash, aggregate: false, overflow: true }
        : { color: SERIES_COLORS[slot], symbol: SERIES_SYMBOLS[slot], dash, aggregate: false, overflow: false }
  }

  // 5. Look-alikes get a darker shade: same color and line style (lines), or
  //    same color (bars). Band edges are meant to match, so they are skipped.
  //    This does not depend on what the switcher shows, so a line never
  //    changes shade when another country is added or removed.
  const taken = new Map<string, number>()
  for (const i of roots) {
    if (band[i] || styles[i].overflow) continue
    const asBar = bars && !ownDash(series[i])
    const look = asBar ? `bar|${styles[i].color}` : `line|${styles[i].color}|${styles[i].dash}`
    const k = taken.get(look) ?? 0
    taken.set(look, k + 1)
    if (k > 0) styles[i] = { ...styles[i], color: darken(styles[i].color, SHADE_STEPS[Math.min(k, SHADE_STEPS.length - 1)]) }
  }

  // 6. Continuations keep the color of the series they continue, dotted unless they set a dash.
  return series.map((s, i) => {
    if (continues[i] < 0) return styles[i]
    const base = styles[continues[i]]
    return { ...base, dash: ownDash(s) ?? 'dot', overflow: false }
  })
}
