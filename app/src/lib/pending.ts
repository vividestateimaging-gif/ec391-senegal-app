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
