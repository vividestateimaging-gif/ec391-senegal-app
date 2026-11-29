// Which charts answer each numbered question, and which one leads. Used by
// "Answers by question" (pages/AnswersPage.tsx) and by the rank lines in a
// section page's "On this page" list, so both always agree. Everything comes
// from what the pages already show: the page text headings, the charts placed
// under them, and each chart file's rubric_rows, title and rank.

import { useMemo } from 'react'
import { chartsFor, loadText } from './data'
import { useAsync } from './hooks'
import { outlineOf, type OutlineSection, type PageOutline } from './pageOutline'
import { SECTION_PAGES, type PageDef } from './pages'
import type { ChartIndexEntry, SiteIndex } from './types'
import { useSiteData } from './useSiteData'

/** The charts a page draws, in page order: those placed in its text first, then the rest of its sections. */
export function pageChartOrder(index: SiteIndex, page: PageDef, outline: PageOutline): ChartIndexEntry[] {
  const byId = new Map(index.charts.map((c) => [c.id, c]))
  const seen = new Set<string>()
  const out: ChartIndexEntry[] = []
  const add = (c: ChartIndexEntry | undefined) => {
    if (c && !seen.has(c.id)) {
      seen.add(c.id)
      out.push(c)
    }
  }
  outline.placed.forEach((id) => add(byId.get(id)))
  chartsFor(index, page.blocks.flatMap((b) => b.sections)).forEach(add)
  return out
}

/** Every chart whose rubric_rows name the question: the page's own in page order, then any other in file order. */
export function chartsForQuestion(question: string, order: ChartIndexEntry[], index: SiteIndex): ChartIndexEntry[] {
  const own = order.filter((c) => c.rubric_rows.includes(question))
  const ids = new Set(own.map((c) => c.id))
  return [...own, ...index.charts.filter((c) => !ids.has(c.id) && c.rubric_rows.includes(question))]
}

/**
 * The lead chart of a question: the first chart placed under the question's
 * own heading that answers it (for 2.7 that is s2-index-ranks), else the first
 * chart that answers it in page order, else none (4.5 has no chart).
 */
export function leadChart(
  question: string,
  section: OutlineSection,
  charts: ChartIndexEntry[],
  index: SiteIndex,
): ChartIndexEntry | null {
  const byId = new Map(index.charts.map((c) => [c.id, c]))
  for (const id of section.charts) {
    const c = byId.get(id)
    if (c && c.rubric_rows.includes(question)) return c
  }
  return charts[0] ?? null
}

export interface AnswerRow {
  question: string
  /** The heading as the page shows it ("3.1 How open is Senegal?"). */
  heading: string
  /** Where it is answered ("/trade#3-1-how-open-is-senegal"). */
  href: string
  charts: ChartIndexEntry[]
  lead: ChartIndexEntry | null
}

export interface AnswerGroup {
  page: PageDef
  rows: AnswerRow[]
}

/** The question rows of one section page, in page order. */
export function answerRows(index: SiteIndex, page: PageDef, outline: PageOutline): AnswerRow[] {
  const order = pageChartOrder(index, page, outline)
  return outline.sections
    .filter((s) => s.question)
    .map((s) => {
      const question = s.question as string
      const charts = chartsForQuestion(question, order, index)
      return { question, heading: s.text, href: `${page.path}#${s.id}`, charts, lead: leadChart(question, s, charts, index) }
    })
}

/** Every section page's outline, read from its text files (cached downloads), or null while they load. */
export function useAllOutlines(): Map<string, PageOutline> | null {
  const { index } = useSiteData()
  const names = SECTION_PAGES.flatMap((p) => p.blocks.map((b) => (index?.content.includes(b.content) ? b.content : null)))
  const texts = useAsync(
    () => Promise.all(names.map((n) => (n ? loadText(`content/${n}.md`) : Promise.resolve(null)))),
    [index ? 'ready' : 'waiting', names.join('|')],
  )
  return useMemo(() => {
    if (!index || texts.status !== 'ready') return null
    const out = new Map<string, PageOutline>()
    let k = 0
    for (const p of SECTION_PAGES) {
      const own = p.blocks.map(() => texts.value[k++] ?? null)
      out.set(p.key, outlineOf(p.blocks, own))
    }
    return out
  }, [index, texts])
}
