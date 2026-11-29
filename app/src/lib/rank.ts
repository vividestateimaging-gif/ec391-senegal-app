// The words of a chart's rank line, shared by the chart card, "Answers by
// question" and the "On this page" list, so a rank reads the same everywhere:
// "Rank in 2024 on Trade openness: 107th of 172 worldwide and 18th of 42 in
// Sub-Saharan Africa." Ranks assume 1 is best (charts/SCHEMA.md).

import { ordinal } from './format'
import type { Rank } from './types'

export interface RankWords {
  /** "Rank in 2024 on Trade openness:" */
  label: string
  /** "107th of 172 worldwide and 18th of 42 in Sub-Saharan Africa." */
  places: string
  /** True when only a regional rank exists. */
  regionalOnly: boolean
  /** "Rank in 2024:" (no index name), for short lists. */
  shortLabel: string
}

export function rankWords(rank: Rank, region: string): RankWords | null {
  const parts: string[] = []
  if (typeof rank.global === 'number') {
    parts.push(`${ordinal(rank.global)}${rank.global_n ? ` of ${rank.global_n}` : ''} worldwide`)
  }
  if (typeof rank.regional === 'number') {
    parts.push(`${ordinal(rank.regional)}${rank.regional_n ? ` of ${rank.regional_n}` : ''} in ${region}`)
  }
  if (!parts.length) return null
  // "in 2025", but "for 2005-2025" when the rank covers a period.
  const year = rank.year ? `${/[-\s]/.test(String(rank.year)) ? ' for' : ' in'} ${rank.year}` : ''
  return {
    label: `Rank${year}${rank.index ? ` on ${rank.index}` : ''}:`,
    places: `${parts.join(' and ')}.`,
    regionalOnly: typeof rank.global !== 'number',
    shortLabel: `Rank${year}:`,
  }
}

/** The sentence a card adds when there is no worldwide rank. */
export const NO_WORLD_RANK = 'No worldwide rank is available for this measure.'
