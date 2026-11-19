// Selection state for the peer switcher (charts with "peer_switcher": true).
//
// Options come from config/peers.json, limited to countries that exist in the
// chart's data. Senegal is always shown. The switcher is left off, with a
// console note for chart authors, when it would not help or would hide
// context the chart needs:
//   - Senegal is not on the chart,
//   - there are fewer than two countries or groups to choose from,
//   - the chart shows a fixed set that includes countries outside
//     peers.json (for example all 8 Sub-Saharan economies in a dataset, where
//     the takeaway ranks Senegal "of 8"). Every country stays on the chart.
// Default view: Senegal, the default peers, the region and world series, and
// any listed country the title, subtitle or takeaway names, so the chart shows
// what its takeaway talks about. A country keeps its color slot while others
// change. Series without an iso3 (medians, benchmarks) are always shown.

import { useCallback, useMemo, useState } from 'react'
import {
  aggregateName,
  dynamicSlotPool,
  fixedSlots,
  focusCode,
  isAggregate,
  seriesKey,
  type PeersConfig,
  type StyleInput,
} from './peers'

export type PeerGroup = 'waemu' | 'ecowas' | 'other' | 'region'

export interface PeerOption {
  key: string
  name: string
  group: PeerGroup
}

export interface PeerPlan {
  options: PeerOption[]
  /** Keys selected when the chart first draws. */
  defaults: string[]
  /** Why the chart gets no switcher (plain words, for the console), or null. */
  skip: string | null
}

export interface PeerSelection {
  focus: string
  options: PeerOption[]
  selected: ReadonlySet<string>
  dynamic: ReadonlyMap<string, number>
  /** Most extra (non-default) countries that can be shown at once. */
  extraLimit: number
  /** True when some options start hidden, so there is something to add. */
  hasExtras: boolean
  /** "Region" or "Region and world", for the group of aggregates. */
  regionLabel: string
  canAdd: (key: string) => boolean
  toggle: (key: string) => void
  reset: () => void
  focusOnly: () => void
  /** Is this series drawn right now? */
  isVisible: (s: StyleInput) => boolean
}

const looksLikeIso3 = (code: string | undefined) => !!code && /^[A-Za-z]{3}$/.test(code)

/** Lower case, accents and curly quotes removed: "Côte d’Ivoire" -> "cote d'ivoire". */
export function plainText(s: string): string {
  return s
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[‘’`]/g, "'")
    .toLowerCase()
}

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')

/**
 * Countries named in a text, as whole words. Longer names are matched first and
 * blanked out, so "Guinea-Bissau" does not also count as "Guinea", and "Niger"
 * never matches inside "Nigeria".
 */
export function namedCountries(text: string, names: { key: string; name: string }[]): Set<string> {
  let t = plainText(text)
  const found = new Set<string>()
  const list = names
    .map((n) => ({ key: n.key, name: plainText(n.name).trim() }))
    .filter((n) => n.name.length >= 3)
    .sort((a, b) => b.name.length - a.name.length)
  for (const { key, name } of list) {
    const re = new RegExp(`(^|[^a-z])${escapeRe(name)}(?![a-z])`, 'g')
    if (!re.test(t)) continue
    found.add(key)
    t = t.replace(re, (m, lead: string) => lead + ' '.repeat(m.length - lead.length))
  }
  return found
}

/** Decide the switcher for one chart: its options, its default view, or why it has none. */
export function planPeers(series: StyleInput[], peers: PeersConfig, text: string): PeerPlan {
  const focus = focusCode(peers)
  const seen = new Set<string>()
  const options: PeerOption[] = []
  const outside: string[] = []
  let hasFocus = false
  for (const s of series) {
    if (!s.iso3) continue
    const key = seriesKey(s)
    if (key === focus) {
      hasFocus = true
      continue
    }
    if (seen.has(key)) continue
    seen.add(key)
    const agg = isAggregate(s.iso3, peers)
    const country = peers.countries[key]
    if (!agg && !country) {
      if (looksLikeIso3(s.iso3)) outside.push(key)
      continue
    }
    const group: PeerGroup = agg
      ? 'region'
      : country.blocs.includes('WAEMU')
        ? 'waemu'
        : country.blocs.includes('ECOWAS')
          ? 'ecowas'
          : 'other'
    options.push({ key, name: agg ? aggregateName(key, peers, s.name) : country.name, group })
  }

  let skip: string | null = null
  if (!hasFocus) skip = `no series for ${focus}, so there is no one to compare`
  else if (outside.length) {
    skip = `it shows a fixed set of economies, and ${outside.join(', ')} ${outside.length > 1 ? 'are' : 'is'} not in config/peers.json, so every economy stays on the chart`
  } else if (options.length < 2) skip = `only ${options.length} country or group to choose, which is not a choice`
  if (skip) return { options: [], defaults: [], skip }

  // Default view, plus countries the chart's own words name (within the color limit).
  const fixed = fixedSlots(peers)
  const base = options.filter((o) => o.group === 'region' || peers.defaultPeers.includes(o.key)).map((o) => o.key)
  const named = namedCountries(
    text,
    options.filter((o) => o.group !== 'region' && !base.includes(o.key)).map((o) => ({ key: o.key, name: o.name })),
  )
  const room = dynamicSlotPool(peers).length
  const extra = options.filter((o) => named.has(o.key)).map((o) => o.key)
  const defaults = [...base, ...extra.filter((k) => fixed.has(k)), ...extra.filter((k) => !fixed.has(k)).slice(0, room)]
  return { options, defaults, skip: null }
}

interface SelState {
  selected: string[]
  dynamic: Record<string, number>
}

/** Returns null when the chart has no switcher (not asked for, peers.json missing, or left off by planPeers). */
export function usePeerSelection(
  series: StyleInput[] | null,
  enabled: boolean,
  peers: PeersConfig | null,
  text: string,
): { selection: PeerSelection | null; skip: string | null } {
  const active = enabled && peers !== null && series !== null
  const focus = focusCode(peers)

  const plan = useMemo<PeerPlan>(
    () => (active && peers && series ? planPeers(series, peers, text) : { options: [], defaults: [], skip: null }),
    [active, peers, series, text],
  )
  const options = plan.options

  const fixed = useMemo(() => fixedSlots(peers), [peers])
  const pool = useMemo(() => dynamicSlotPool(peers), [peers])
  const optionKeys = useMemo(() => new Set(options.map((o) => o.key)), [options])
  const aggregateKeys = useMemo(() => new Set(options.filter((o) => o.group === 'region').map((o) => o.key)), [options])
  const needsSlot = useCallback((key: string) => !fixed.has(key) && !aggregateKeys.has(key), [fixed, aggregateKeys])

  // The first view: named countries that need a switcher color get one, in order.
  const initial = useMemo<SelState>(() => {
    const dynamic: Record<string, number> = {}
    let next = 0
    for (const key of plan.defaults) {
      if (needsSlot(key) && next < pool.length) dynamic[key] = pool[next++]
    }
    return { selected: plan.defaults, dynamic }
  }, [plan.defaults, needsSlot, pool])

  const [state, setState] = useState<SelState>(initial)

  const selected = useMemo(() => new Set(state.selected), [state.selected])
  const dynamic = useMemo(() => new Map(Object.entries(state.dynamic)), [state.dynamic])
  const freeSlots = pool.filter((n) => !Object.values(state.dynamic).includes(n)).length

  const canAdd = useCallback(
    (key: string) => selected.has(key) || !needsSlot(key) || freeSlots > 0,
    [selected, needsSlot, freeSlots],
  )

  const toggle = useCallback(
    (key: string) =>
      setState((prev) => {
        const sel = new Set(prev.selected)
        const dyn = { ...prev.dynamic }
        if (sel.has(key)) {
          sel.delete(key)
          delete dyn[key]
        } else {
          if (needsSlot(key)) {
            const used = new Set(Object.values(dyn))
            const slot = pool.find((n) => !used.has(n))
            if (slot === undefined) return prev
            dyn[key] = slot
          }
          sel.add(key)
        }
        return { selected: [...sel], dynamic: dyn }
      }),
    [needsSlot, pool],
  )

  const reset = useCallback(() => setState(initial), [initial])
  const focusOnly = useCallback(() => setState({ selected: [], dynamic: {} }), [])

  const isVisible = useCallback(
    (s: StyleInput) => {
      const key = seriesKey(s)
      return key === focus || !optionKeys.has(key) || selected.has(key)
    },
    [focus, optionKeys, selected],
  )

  if (!active || options.length === 0) return { selection: null, skip: active ? plan.skip : null }
  const defaultSet = new Set(plan.defaults)
  return {
    selection: {
      focus,
      options,
      selected,
      dynamic,
      extraLimit: pool.length,
      hasExtras: options.some((o) => !defaultSet.has(o.key)),
      regionLabel: options.some((o) => o.group === 'region' && o.key === 'WLD') ? 'Region and world' : 'Region',
      canAdd,
      toggle,
      reset,
      focusOnly,
      isVisible,
    },
    skip: null,
  }
}
