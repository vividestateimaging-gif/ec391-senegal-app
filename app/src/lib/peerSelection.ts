// Selection state for the peer switcher (charts with "peer_switcher": true).
// Options come from config/peers.json, limited to countries that exist in the
// chart's data. Senegal is always shown. Default peers and the regional
// aggregate start selected. A country keeps its color slot while others change.

import { useCallback, useMemo, useState } from 'react'
import {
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

export interface PeerSelection {
  focus: string
  options: PeerOption[]
  selected: ReadonlySet<string>
  dynamic: ReadonlyMap<string, number>
  /** Most extra (non-default) countries that can be shown at once. */
  extraLimit: number
  canAdd: (key: string) => boolean
  toggle: (key: string) => void
  reset: () => void
  focusOnly: () => void
  /** Is this series drawn right now? */
  isVisible: (s: StyleInput) => boolean
}

interface SelState {
  selected: string[]
  dynamic: Record<string, number>
}

/** Returns null when the chart has no switcher or peers.json is missing. */
export function usePeerSelection(series: StyleInput[] | null, enabled: boolean, peers: PeersConfig | null): PeerSelection | null {
  const active = enabled && peers !== null && series !== null
  const focus = focusCode(peers)

  const options = useMemo<PeerOption[]>(() => {
    if (!active || !peers || !series) return []
    const seen = new Set<string>()
    const out: PeerOption[] = []
    for (const s of series) {
      if (!s.iso3) continue
      const key = seriesKey(s)
      if (key === focus || seen.has(key)) continue
      const agg = isAggregate(s.iso3, peers)
      const country = peers.countries[key]
      if (!agg && !country) continue
      seen.add(key)
      const group: PeerGroup = agg
        ? 'region'
        : country.blocs.includes('WAEMU')
          ? 'waemu'
          : country.blocs.includes('ECOWAS')
            ? 'ecowas'
            : 'other'
      out.push({ key, name: agg ? (peers.aggregate?.name ?? s.name) : country.name, group })
    }
    return out
  }, [active, peers, series, focus])

  const defaults = useMemo(
    () => options.filter((o) => o.group === 'region' || (peers?.defaultPeers ?? []).includes(o.key)).map((o) => o.key),
    [options, peers],
  )

  const fixed = useMemo(() => fixedSlots(peers), [peers])
  const pool = useMemo(() => dynamicSlotPool(peers), [peers])
  const optionKeys = useMemo(() => new Set(options.map((o) => o.key)), [options])
  const aggregateKeys = useMemo(() => new Set(options.filter((o) => o.group === 'region').map((o) => o.key)), [options])

  const [state, setState] = useState<SelState>(() => ({ selected: defaults, dynamic: {} }))

  const selected = useMemo(() => new Set(state.selected), [state.selected])
  const dynamic = useMemo(() => new Map(Object.entries(state.dynamic)), [state.dynamic])

  const needsSlot = useCallback((key: string) => !fixed.has(key) && !aggregateKeys.has(key), [fixed, aggregateKeys])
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

  const reset = useCallback(() => setState({ selected: defaults, dynamic: {} }), [defaults])
  const focusOnly = useCallback(() => setState({ selected: [], dynamic: {} }), [])

  const isVisible = useCallback(
    (s: StyleInput) => {
      const key = seriesKey(s)
      return key === focus || !optionKeys.has(key) || selected.has(key)
    },
    [focus, optionKeys, selected],
  )

  if (!active || options.length === 0) return null
  return {
    focus,
    options,
    selected,
    dynamic,
    extraLimit: pool.length,
    canAdd,
    toggle,
    reset,
    focusOnly,
    isVisible,
  }
}
