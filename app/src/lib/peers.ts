// Reads config/peers.json and decides each series' color, so a country keeps
// the same color on every chart and when the peer switcher changes.

import {
  AGGREGATE_COLOR,
  AGGREGATE_DASHES,
  OVERFLOW_COLOR,
  SERIES_COLORS,
  SERIES_SYMBOLS,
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
  countries: Record<string, PeerCountry>
}

/** Used only when config/peers.json is missing. The site is about Senegal. */
export const FALLBACK_FOCUS = 'SEN'

/** Codes always treated as aggregates (drawn gray and dashed), besides the one in peers.json. */
const KNOWN_AGGREGATES = ['WLD', 'SSF', 'SSA']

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
  return { focus, defaultPeers, aggregate, countries }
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
  return c === peers?.aggregate?.code || KNOWN_AGGREGATES.includes(c)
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
  aggregate: boolean
  overflow: boolean
}

export interface StyleInput {
  name: string
  iso3?: string
  /** Optional line style from the chart file ("dot", "dash", ...). */
  dash?: unknown
  /** Forecast series are dotted unless they set their own dash. */
  forecast?: unknown
  /** A preliminary series continues the earlier series with the same iso3 and keeps its color. */
  preliminary?: unknown
}

/** Stable key for a series: its ISO3 code when present, otherwise its name. */
export function seriesKey(s: StyleInput): string {
  return s.iso3 ? s.iso3.toUpperCase() : `name:${s.name}`
}

const looksLikeIso3 = (code: string | undefined) => !!code && /^[A-Za-z]{3}$/.test(code)

export function asDash(v: unknown): Dash | null {
  return typeof v === 'string' && (DASHES as readonly string[]).includes(v) ? (v as Dash) : null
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

/**
 * Assign a style to each series. Rules:
 * focus and default peers keep fixed colors, aggregates are gray and dashed,
 * countries picked in the switcher keep the slot they were given, other
 * countries take the switcher pool first, and non-country series (for example
 * "Exports" and "Imports") take colors in palette order. A series flagged
 * "preliminary" keeps the color of the series it continues. A "dash" in the
 * chart file wins over the default line style, and forecasts are dotted.
 */
export function assignStyles(
  series: StyleInput[],
  peers: PeersConfig | null,
  dynamic: ReadonlyMap<string, number> = new Map(),
): SeriesStyle[] {
  const base = assignBaseStyles(series, peers, dynamic)
  return series.map((s, i) => {
    const own = asDash(s.dash)
    const dash: Dash = own ?? (s.forecast === true || s.preliminary === true ? 'dot' : base[i].dash)
    return { ...base[i], dash }
  })
}

function assignBaseStyles(
  series: StyleInput[],
  peers: PeersConfig | null,
  dynamic: ReadonlyMap<string, number>,
): SeriesStyle[] {
  const fixed = fixedSlots(peers)
  const pool = dynamicSlotPool(peers)
  const slots: (number | null)[] = series.map(() => null)
  const used = new Set<number>()
  const styles: (SeriesStyle | null)[] = series.map(() => null)
  const continues = continuationOf(series)
  let aggIndex = 0

  series.forEach((s, i) => {
    if (continues[i] >= 0) return
    const key = seriesKey(s)
    if (isAggregate(s.iso3, peers)) {
      styles[i] = {
        color: AGGREGATE_COLOR,
        symbol: 'circle-open',
        dash: AGGREGATE_DASHES[aggIndex++ % AGGREGATE_DASHES.length],
        aggregate: true,
        overflow: false,
      }
      return
    }
    const slot = fixed.get(key) ?? dynamic.get(key)
    if (slot !== undefined && !used.has(slot)) {
      slots[i] = slot
      used.add(slot)
    }
  })

  const take = (order: number[]) => order.find((n) => !used.has(n))
  series.forEach((s, i) => {
    if (continues[i] >= 0 || styles[i] || slots[i] !== null) return
    const isCountry = looksLikeIso3(s.iso3)
    const order = isCountry
      ? [...pool, ...Array.from({ length: SLOT_COUNT }, (_, n) => n)]
      : Array.from({ length: SLOT_COUNT }, (_, n) => n)
    const slot = take(order)
    if (slot !== undefined) {
      slots[i] = slot
      used.add(slot)
    }
  })

  const styleAt = (i: number): SeriesStyle => {
    const existing = styles[i]
    if (existing) return existing
    const slot = slots[i]
    if (slot === null) {
      return { color: OVERFLOW_COLOR, symbol: 'circle', dash: 'solid', aggregate: false, overflow: true }
    }
    return { color: SERIES_COLORS[slot], symbol: SERIES_SYMBOLS[slot], dash: 'solid', aggregate: false, overflow: false }
  }
  return series.map((_, i) => (continues[i] >= 0 ? { ...styleAt(continues[i]), overflow: false } : styleAt(i)))
}
