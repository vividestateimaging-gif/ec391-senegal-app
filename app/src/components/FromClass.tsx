// "From class" box: the EC391 lectures and readings a section applies,
// read from config/class_links.json. If the file is missing, nothing shows
// (a gray placeholder shows in mock preview builds). The first three links
// show right away (the first one on a phone, so the first question is not
// pushed two screens down) and the rest sit behind a "Show more" toggle.

import { createElement, useId } from 'react'
import type { ClassLink } from '../lib/classLinks'
import { formatDate } from '../lib/format'
import { useMediaQuery } from '../lib/hooks'
import { useSiteData } from '../lib/useSiteData'
import { isIsoDate } from '../lib/validate'

const SHOW_FIRST = 3
const SHOW_FIRST_PHONE = 1

function Item({ link }: { link: ClassLink }) {
  const meta = [
    link.lectureDate ? `Lecture: ${isIsoDate(link.lectureDate) ? formatDate(link.lectureDate) : link.lectureDate}` : null,
    link.reading ? `Reading: ${link.reading}` : null,
  ].filter(Boolean)
  return (
    <li>
      <p className="from-class-concept">{link.concept}</p>
      {link.oneLine && <p className="from-class-line">{link.oneLine}</p>}
      {meta.length > 0 && <p className="from-class-meta">{meta.join('. ')}</p>}
    </li>
  )
}

/** `level` is the heading level of the box title: 2 in a page's first block, 3 under a block heading (gravity on page 3). */
export function FromClass({ sections, level = 2 }: { sections: string[]; level?: 2 | 3 }) {
  const { classLinks, index } = useSiteData()
  const headingId = useId()
  const phone = useMediaQuery('(max-width: 640px)')
  const entries = (classLinks ?? []).filter((l) => sections.includes(l.section))

  if (!entries.length) {
    if (index?.mode !== 'mock') return null
    return (
      <aside className="from-class is-empty" aria-labelledby={headingId}>
        <p className="from-class-title" id={headingId}>
          From class
        </p>
        <p className="from-class-line">
          No class links for this part yet. They come from <code>config/class_links.json</code>.
        </p>
      </aside>
    )
  }

  const shown = phone ? SHOW_FIRST_PHONE : SHOW_FIRST
  const first = entries.slice(0, shown)
  const more = entries.slice(shown)
  return (
    <aside className="from-class" aria-labelledby={headingId}>
      {createElement(`h${level}`, { className: 'from-class-title', id: headingId }, 'From class')}
      <ul>
        {first.map((e, i) => (
          <Item key={i} link={e} />
        ))}
      </ul>
      {more.length > 0 && (
        <details className="from-class-more">
          <summary>
            Show {more.length} more from class
          </summary>
          <ul>
            {more.map((e, i) => (
              <Item key={i} link={e} />
            ))}
          </ul>
        </details>
      )}
    </aside>
  )
}
