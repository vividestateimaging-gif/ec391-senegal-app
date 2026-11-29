// Plain words for "pending_clearance" in chart files. The file lists
// DECISIONS.md ids (for example ["G1.8"]). Readers never see an id (Gate 2,
// decision D11): each known id has its own sentence and any other id gets a
// general one. The sentences follow DECISIONS.md G1.6, G1.8 and G1.9.

const PLAIN: Record<string, string> = {
  'G1.6':
    "Which poverty line this page leads with is waiting for our professor's guidance, so we show both lines, each in its own chart.",
  'G1.8':
    "Distances are great-circle distances between capitals from World Bank coordinates. That is our fallback while the CEPII gravity dataset waits for our professor's approval.",
  'G1.9':
    "Some dates and legal facts here come from official texts (ECOWAS, the African Union and AfCFTA Secretariat, the US Trade Representative and the Federal Register, and Senegal's official journal) that are waiting for our professor's approval. Each one is marked (pending clearance).",
}

const GENERAL = "Part of this chart rests on a source that is waiting for our professor's approval."

/** One sentence per pending source, in plain words, with no internal ids. */
export function pendingNotes(ids: unknown): string[] {
  if (!Array.isArray(ids)) return []
  const out: string[] = []
  for (const id of ids) {
    if (typeof id !== 'string' || !id.trim()) continue
    const text = PLAIN[id.trim().toUpperCase()] ?? GENERAL
    if (!out.includes(text)) out.push(text)
  }
  return out
}

/*
  The page banner (components/PendingBanner.tsx) names what waits on a page
  in a few words per id, in the order below. Same rules: no ids, no numbers.
*/
const TOPIC: Record<string, string> = {
  'G1.6': 'which poverty line to lead with',
  'G1.8': 'the distance data in the gravity model',
  'G1.9': 'dates and legal facts from official texts',
}
const GENERAL_TOPIC = 'a source behind part of a chart'
const TOPIC_ORDER = ['G1.9', 'G1.8', 'G1.6']

/** The banner's topics for a set of pending ids: known ids first, in a fixed order, then one general topic for any other id. */
export function pendingTopics(ids: Iterable<string>): string[] {
  const known = new Set<string>()
  let other = false
  for (const raw of ids) {
    const id = raw.trim().toUpperCase()
    if (!id) continue
    if (TOPIC[id]) known.add(id)
    else other = true
  }
  const out = TOPIC_ORDER.filter((id) => known.has(id)).map((id) => TOPIC[id])
  if (other) out.push(GENERAL_TOPIC)
  return out
}

/** The exact words the page text uses to mark a fact that waits for approval. */
export const PENDING_PHRASE = '(pending clearance)'

export type PendingPart = string | { mark: true }

/** Splits text at each "(pending clearance)" (exactly these words), so they can show as a badge. */
export function splitPendingMarks(text: string): PendingPart[] {
  const parts: PendingPart[] = []
  let last = 0
  let at = text.indexOf(PENDING_PHRASE)
  while (at >= 0) {
    if (at > last) parts.push(text.slice(last, at))
    parts.push({ mark: true })
    last = at + PENDING_PHRASE.length
    at = text.indexOf(PENDING_PHRASE, last)
  }
  if (last < text.length) parts.push(text.slice(last))
  return parts.length ? parts : [text]
}
