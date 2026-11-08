// Reads config/class_links.json (written by task T1.9) for the "From class" boxes.
// The expected shape is a list of objects with section, concept, lecture_date,
// reading, one_line and source_file. The parser also accepts {"links": [...]}
// or an object keyed by section, and skips entries it cannot use.

import { isObj } from './validate'

export interface ClassLink {
  section: string
  concept: string
  lectureDate: string | null
  reading: string | null
  oneLine: string
}

const text = (v: unknown): string | null => (typeof v === 'string' && v.trim() ? v.trim() : null)

/** "3", 3, "s3", "Section 3" become "3". "Case study" becomes "9". "gravity" and "home" stay. */
export function normalizeSection(v: unknown): string | null {
  if (typeof v === 'number' && Number.isInteger(v)) return String(v)
  if (typeof v !== 'string') return null
  const s = v.trim().toLowerCase()
  const m = /^(?:s|section)?\s*(\d)$/.exec(s)
  if (m) return m[1]
  if (s.startsWith('gravity')) return 'gravity'
  if (s.replace(/[\s_-]/g, '') === 'casestudy') return '9'
  if (s === 'home') return 'home'
  return s || null
}

function toLink(v: unknown, sectionHint?: string): ClassLink | null {
  if (!isObj(v)) return null
  const section = normalizeSection(v.section ?? sectionHint)
  const concept = text(v.concept) ?? text(v.title) ?? text(v.topic)
  const oneLine = text(v.one_line) ?? text(v.summary) ?? text(v.how_it_applies) ?? ''
  if (!section || !concept) return null
  return {
    section,
    concept,
    lectureDate: text(v.lecture_date) ?? text(v.date),
    reading: text(v.reading),
    oneLine,
  }
}

export function parseClassLinks(raw: unknown): ClassLink[] | null {
  if (raw === null || raw === undefined) return null
  let list: ClassLink[] = []
  if (Array.isArray(raw)) {
    list = raw.map((v) => toLink(v)).filter((v): v is ClassLink => v !== null)
  } else if (isObj(raw)) {
    const inner = raw.links ?? raw.entries ?? raw.class_links
    if (Array.isArray(inner)) {
      list = inner.map((v) => toLink(v)).filter((v): v is ClassLink => v !== null)
    } else {
      for (const [section, entries] of Object.entries(raw)) {
        if (section.startsWith('_')) continue
        const arr = Array.isArray(entries) ? entries : [entries]
        for (const e of arr) {
          const link = toLink(e, section)
          if (link) list.push(link)
        }
      }
    }
  }
  return list
}
