// One short banner at the top of a page that has facts or charts waiting for
// our professor's approval (DECISIONS.md G1.6, G1.8 and G1.9). It names what
// waits, in plain words built from the pending ids of the charts on the page
// and of the charts cited next to a "(pending clearance)" mark in its text.
// Every mark and every card line stays where it is. Site text rule: plain
// English, no ids, no numbers, no em dashes, no semicolons.

import { useMemo } from 'react'
import { Link } from 'react-router'
import { chartsFor } from '../lib/data'
import { pendingTopics } from '../lib/pending'
import { METHODS_PATH, type PageBlock } from '../lib/pages'
import type { PageOutline } from '../lib/pageOutline'
import { useSiteData } from '../lib/useSiteData'

function joinList(items: string[]): string {
  if (items.length <= 1) return items.join('')
  return `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}`
}

/** The pending ids of a page: its charts, the charts placed in its text, and the charts cited beside a mark. */
export function usePagePending(blocks: PageBlock[], outline: PageOutline): string[] {
  const { index } = useSiteData()
  return useMemo(() => {
    if (!index) return []
    const ids = new Set<string>()
    for (const c of chartsFor(index, blocks.flatMap((b) => b.sections))) ids.add(c.id)
    for (const id of [...outline.placed, ...outline.marked]) ids.add(id)
    const codes = new Set<string>()
    for (const c of index.charts) if (ids.has(c.id)) c.pending.forEach((p) => codes.add(p))
    return [...codes]
  }, [index, blocks, outline.placed, outline.marked])
}

export function PendingBanner({ ids }: { ids: string[] }) {
  const topics = pendingTopics(ids)
  if (!topics.length) return null
  return (
    <aside className="pending-banner" aria-label="Pending clearance">
      <p>
        <span className="pending-badge">Pending clearance</span> Some items on this page wait for our
        professor&apos;s approval: {joinList(topics)}. Each one is marked where it appears, and the{' '}
        <Link to={`${METHODS_PATH}#pending`}>Methods page</Link> explains them.
      </p>
    </aside>
  )
}
