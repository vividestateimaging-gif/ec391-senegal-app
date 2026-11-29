// Page text and chart notes cite charts by id, for example "(s9-debt)". Ids
// of charts that exist in the site become links to the chart, on the same
// page or on the page that shows it. The text itself is never changed: the
// id stays the visible text (the pages say "the chart id in parentheses links
// to the figure"), styled as a quiet reference, with the chart's title in the
// tooltip. The link components are in components/ChartRef.tsx.

import { useMemo } from 'react'
import { pageForSection } from './pages'
import type { SiteIndex } from './types'
import { useSiteData } from './useSiteData'

const ID = '(?:s[1-9]|gravity|home)-[a-z0-9]+(?:-[a-z0-9]+)*'
/** A chart id not glued to a longer word, path or file name on either side. */
const REF = new RegExp(`(^|[^A-Za-z0-9_/.-])(${ID})(?![A-Za-z0-9_-])`, 'g')

export type RefPart = { text: string } | { id: string; href: string }

/** "/case-study#chart-s9-debt" for a chart in the site index, or null. */
export function chartHref(id: string, index: SiteIndex | null): string | null {
  const entry = index?.charts.find((c) => c.id === id)
  if (!entry) return null
  const page = pageForSection(entry.section)
  return page ? `${page.path}#chart-${id}` : null
}

/** Every chart id a text cites, in order (whether or not the chart exists). */
export function citedChartIds(text: string): string[] {
  return [...text.matchAll(REF)].map((m) => m[2])
}

/** Splits text into plain pieces and links for the chart ids that resolve. */
export function splitChartRefs(text: string, resolve: (id: string) => string | null): RefPart[] {
  const parts: RefPart[] = []
  let last = 0
  for (const m of text.matchAll(REF)) {
    const href = resolve(m[2])
    if (!href) continue
    const start = (m.index ?? 0) + m[1].length
    if (start > last) parts.push({ text: text.slice(last, start) })
    parts.push({ id: m[2], href })
    last = start + m[2].length
  }
  if (last < text.length) parts.push({ text: text.slice(last) })
  return parts
}

/** Resolver for the current site index: every chart id mapped once to its link. */
export function useChartHref(): (id: string) => string | null {
  const { index } = useSiteData()
  return useMemo(() => {
    const links = new Map<string, string>()
    for (const c of index?.charts ?? []) {
      const href = chartHref(c.id, index)
      if (href) links.set(c.id, href)
    }
    return (id: string) => links.get(id) ?? null
  }, [index])
}

/** Chart titles by id, for the tooltip of a chart id link. */
export function useChartTitle(): (id: string) => string | null {
  const { index } = useSiteData()
  return useMemo(() => {
    const titles = new Map<string, string>()
    for (const c of index?.charts ?? []) if (c.title) titles.set(c.id, c.title)
    return (id: string) => titles.get(id) ?? null
  }, [index])
}

/** The tooltip of a chart id link: "Go to the chart: <title>". */
export function chartRefTooltip(title: string | null, samePage: boolean): string {
  const lead = samePage ? 'Go to the chart' : 'Go to the chart on its page'
  return title ? `${lead}: ${title}` : lead
}

/* ---------- Markdown (remark) plugin ---------- */

interface MdNode {
  type: string
  value?: string
  url?: string
  children?: MdNode[]
  data?: Record<string, unknown>
}

const SKIP = new Set(['link', 'linkReference', 'heading', 'inlineCode', 'code', 'definition'])

/**
 * remark plugin: chart ids in text become links (not inside links, headings
 * or code). `titleOf` and `pathname` give each link its tooltip.
 */
export function remarkChartRefs(
  resolve: (id: string) => string | null,
  titleOf: (id: string) => string | null = () => null,
  pathname = '',
) {
  return function chartRefsPlugin() {
    return (tree: MdNode) => {
      const walk = (node: MdNode) => {
        if (!node.children || SKIP.has(node.type)) return
        const out: MdNode[] = []
        for (const child of node.children) {
          if (child.type === 'text' && typeof child.value === 'string') {
            for (const p of splitChartRefs(child.value, resolve)) {
              if ('id' in p) {
                const samePage = !!pathname && p.href.startsWith(`${pathname}#`)
                out.push({
                  type: 'link',
                  url: p.href,
                  children: [{ type: 'text', value: p.id }],
                  data: { hProperties: { className: ['chart-ref'], title: chartRefTooltip(titleOf(p.id), samePage) } },
                })
              } else {
                out.push({ type: 'text', value: p.text })
              }
            }
          } else {
            walk(child)
            out.push(child)
          }
        }
        node.children = out
      }
      walk(tree)
    }
  }
}
