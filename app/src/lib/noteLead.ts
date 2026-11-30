// The first sentence of a chart note, shown on the card under the takeaway
// without a click (DECISIONS.md G3.15: her rule is footnotes on the figure).
// The whole note stays in the fold under the card. Nothing is reworded: the
// lead is the note's own text up to the end of its first sentence. A first
// sentence shorter than MIN_LEAD characters ("19 dated events.", "Index
// numbers, 2010 = 100.") takes the next sentence with it, which usually says
// how to read the chart.
//
// No imports, so scripts can load this file on its own.

/** A lead shorter than this takes the next sentence too. */
export const MIN_LEAD = 60

/**
 * Words that end with a full stop but do not end a sentence: "e.g.", "vs.",
 * "p." and "pp." (page numbers), month and title abbreviations, and single
 * capital letters ("R. C. Feenstra", "U.S.").
 */
const ABBREVIATION =
  /(?:^|[\s(["'])(?:e\.g|i\.e|vs|etc|cf|approx|al|No|Nos|p|pp|para|paras|Fig|Figs|Vol|Rev|Ch|ch|Art|art|Eq|eq|St|Mr|Mrs|Ms|Dr|Prof|Inc|Ltd|Co|Corp|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.$|(?:^|[^A-Za-z])[A-Z]\.$/

/**
 * A full stop, question mark or exclamation mark (with any closing quotes or
 * brackets) followed by a space and the start of a new sentence: a capital
 * letter, a digit, or an opening quote or bracket before one. "1.9%", "p.30",
 * "(...2011)" and file names such as "profile.py" have no space after the
 * stop, so they never end a sentence.
 */
const BOUNDARY = /[.!?…]["'”’)\]]*(?=\s+["'“‘([]?[A-Z0-9])/g

export interface NoteLead {
  /** The first sentence, as written. */
  lead: string
  /** The text after it (empty when the note is one sentence). */
  rest: string
}

/**
 * Splits a note into its first sentence (two when the first is shorter than
 * `minLead` characters) and the rest.
 */
export function splitNoteLead(note: string, minLead = MIN_LEAD): NoteLead {
  const text = note.trim()
  let sentences = 0
  BOUNDARY.lastIndex = 0
  for (let m = BOUNDARY.exec(text); m; m = BOUNDARY.exec(text)) {
    const end = m.index + m[0].length
    // The text up to the stop itself, without closing quotes or brackets.
    const upToStop = text.slice(0, m.index + 1)
    if (m[0][0] === '.' && ABBREVIATION.test(upToStop)) continue
    // A stop inside brackets that are still open is not the end of the sentence.
    if (openBrackets(text.slice(0, end)) > 0) continue
    sentences++
    // A short first sentence takes the next one with it (never more than two).
    if (sentences === 1 && end < minLead) continue
    return { lead: text.slice(0, end), rest: text.slice(end).trim() }
  }
  return { lead: text, rest: '' }
}

function openBrackets(s: string): number {
  let depth = 0
  for (const ch of s) {
    if (ch === '(' || ch === '[') depth++
    else if ((ch === ')' || ch === ']') && depth > 0) depth--
  }
  return depth
}
