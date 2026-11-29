// Where am I on a long page? On a section page the left navigation lists the
// page's parts under the page's own link (desktop) and a slim bar under the
// header names the part on screen and opens the list (phones). The part on
// screen is found with an IntersectionObserver on the part headings, not a
// scroll handler. The reading progress line under the header is pure CSS
// (styles.css, "Reading progress"). Site text rule: plain English, no em
// dashes, no semicolons.

import { useEffect, useRef, useState } from 'react'
import { usePageOutline } from '../lib/pageOutline'
import { ANSWERS_PATH, answersGroupId, SECTION_PAGES, type PageBlock } from '../lib/pages'
import type { PageHeading } from '../lib/pageText'

const NO_BLOCKS: PageBlock[] = []

/**
 * The groups of "Answers by question": one per section page, named "Section 3
 * questions" so they never read like the page links under them.
 */
const ANSWER_GROUPS: PageHeading[] = SECTION_PAGES.map((p) => ({ id: answersGroupId(p), text: `${p.kicker} questions` }))

/**
 * The parts of the page at this address: a section page's "On this page"
 * list, or the section groups of "Answers by question". Empty on other pages.
 */
export function useSectionLinks(pathname: string): PageHeading[] {
  const page = SECTION_PAGES.find((p) => p.path === pathname)
  const outline = usePageOutline(page ? page.blocks : NO_BLOCKS)
  if (pathname === ANSWERS_PATH) return ANSWER_GROUPS
  return page && outline.toc.length >= 2 ? outline.toc : []
}

/** Share of the viewport height, from the top, where a heading counts as reached. */
const READING_LINE = 0.28

/**
 * The id of the part on screen: the last heading above the reading line, or
 * null above the first one. Near the end of the page (the footer in view) the
 * line moves down, so a short last part still lights up.
 */
export function useActiveSection(ids: string[]): string | null {
  const [active, setActive] = useState<string | null>(null)
  const key = ids.join('|')
  useEffect(() => {
    const list = key ? key.split('|') : []
    if (!list.length) {
      setActive(null)
      return
    }
    let headings: HTMLElement[] = []
    let footerSeen = false
    let tries = 0
    let timer = 0
    let io: IntersectionObserver | null = null
    let footerIo: IntersectionObserver | null = null
    const compute = () => {
      const line = window.innerHeight * (footerSeen ? 0.85 : READING_LINE)
      let current: string | null = null
      for (const el of headings) if (el.isConnected && el.getBoundingClientRect().top <= line) current = el.id
      setActive(current)
    }
    const start = () => {
      headings = list.map((id) => document.getElementById(id)).filter((el): el is HTMLElement => !!el)
      // The page text loads after the first paint: wait for its headings (up to 15 seconds).
      if (headings.length < list.length && tries++ < 60) {
        timer = window.setTimeout(start, 250)
        return
      }
      if (typeof IntersectionObserver !== 'function') return
      // The observed region runs from far above the page down to the reading
      // line, so "inside" means "above the line". A jump (a link to a part, a
      // reload halfway down) moves headings across the line in one step, and
      // that still changes their state and calls back. A region only around
      // the line would miss headings that jump straight over it.
      io = new IntersectionObserver(compute, {
        rootMargin: `100000px 0px -${Math.round((1 - READING_LINE) * 100)}% 0px`,
      })
      headings.forEach((el) => io?.observe(el))
      const footer = document.querySelector('.site-footer')
      if (footer) {
        footerIo = new IntersectionObserver((entries) => {
          footerSeen = entries.some((e) => e.isIntersecting)
          compute()
        })
        footerIo.observe(footer)
      }
      compute()
    }
    start()
    return () => {
      window.clearTimeout(timer)
      io?.disconnect()
      footerIo?.disconnect()
    }
  }, [key])
  return key ? active : null
}

/** Desktop: the page's parts under its link in the left navigation, the part on screen marked. */
export function NavSections({ items, active }: { items: PageHeading[]; active: string | null }) {
  return (
    <ol className="nav-sections" aria-label="On this page">
      {items.map((s) => (
        <li key={s.id}>
          <a
            href={`#${s.id}`}
            className={s.id === active ? 'is-current' : undefined}
            aria-current={s.id === active ? 'location' : undefined}
          >
            {s.text}
          </a>
        </li>
      ))}
    </ol>
  )
}

/**
 * Phones: a slim bar under the header that names the part on screen and opens
 * the list of parts. It closes after a choice, with Escape, with a tap
 * outside it, and on any other page.
 */
export function SectionBar({
  items,
  active,
  open,
  onOpenChange,
}: {
  items: PageHeading[]
  active: string | null
  open: boolean
  onOpenChange: (open: boolean) => void
}) {
  const ref = useRef<HTMLDivElement>(null)
  const current = items.find((s) => s.id === active)

  useEffect(() => {
    if (!open) return
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onOpenChange(false)
    }
    const onDown = (e: PointerEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) onOpenChange(false)
    }
    window.addEventListener('keydown', onKey)
    window.addEventListener('pointerdown', onDown)
    return () => {
      window.removeEventListener('keydown', onKey)
      window.removeEventListener('pointerdown', onDown)
    }
  }, [open, onOpenChange])

  return (
    <div className="section-bar" ref={ref}>
      <button
        type="button"
        className="section-bar-toggle"
        aria-expanded={open}
        aria-controls="section-bar-list"
        onClick={() => onOpenChange(!open)}
      >
        <span className="section-bar-label">On this page</span>
        <span className="section-bar-current">{current ? current.text : `${items.length} parts`}</span>
        <span className={`section-bar-caret${open ? ' is-open' : ''}`} aria-hidden="true" />
      </button>
      <ol id="section-bar-list" className="section-bar-list" hidden={!open}>
        {items.map((s) => (
          <li key={s.id}>
            <a
              href={`#${s.id}`}
              className={s.id === active ? 'is-current' : undefined}
              aria-current={s.id === active ? 'location' : undefined}
              onClick={() => onOpenChange(false)}
            >
              {s.text}
            </a>
          </li>
        ))}
      </ol>
    </div>
  )
}
