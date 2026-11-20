import { useEffect } from 'react'
import { useLocation } from 'react-router'

const READER_EVENTS = ['wheel', 'touchstart', 'pointerdown', 'keydown'] as const
const TICK_MS = 250
/** Hold the target for at least this many ticks (4 seconds)... */
const MIN_TICKS = 16
/** ...and while charts or text are still loading, up to 30 seconds. */
const MAX_TICKS = 120
/** Stop once nothing has been loading for this many ticks in a row. */
const CALM_TICKS = 4

/**
 * Section pages render their text and charts after the first paint, so the
 * browser cannot find an address like /case-study#limits on its own, and
 * charts above the target change height while they load. Once `ready`, this
 * scrolls to the #anchor as soon as it exists, and again whenever content
 * above pushes it away, until the page's charts and text have loaded (at
 * least four seconds, at most thirty). It stops as soon as the reader
 * scrolls: a wheel, touch, click or key press, or the page moving in a way
 * that only the reader can cause (a scrollbar drag). Links to #chart-<id>
 * work the same way.
 *
 * While it holds the target, the browser's own scroll anchoring is switched
 * off. Otherwise, on a long page such as /trade, the browser can lock onto an
 * element below the target while the page is still short and then follow it
 * down as the charts in between grow, which looks like the reader scrolling.
 */
export function useAnchorScroll(ready: boolean) {
  const { hash, pathname } = useLocation()
  useEffect(() => {
    if (!ready || hash.length < 2) return
    let id = hash.slice(1)
    try {
      id = decodeURIComponent(id)
    } catch {
      // keep the raw id
    }
    const root = document.documentElement
    const body = document.body
    const anchorBefore = [root.style.overflowAnchor, body.style.overflowAnchor]
    root.style.overflowAnchor = 'none'
    body.style.overflowAnchor = 'none'

    let stopped = false
    let timer = 0
    let ticks = 0
    let calm = 0
    // Where this hook last left the page and the target.
    let ourY: number | null = null
    let ourTop = 0
    const finish = () => {
      if (stopped) return
      stopped = true
      window.clearTimeout(timer)
      root.style.overflowAnchor = anchorBefore[0]
      body.style.overflowAnchor = anchorBefore[1]
      READER_EVENTS.forEach((e) => window.removeEventListener(e, finish))
    }
    READER_EVENTS.forEach((e) => window.addEventListener(e, finish, { passive: true, once: true }))

    const jump = (el: HTMLElement) => {
      el.scrollIntoView({ block: 'start' })
      ourY = window.scrollY
      ourTop = el.getBoundingClientRect().top
    }
    const busy = () => !!document.querySelector('figure.chart[data-state="loading"], .loading-text')
    const tick = () => {
      if (stopped) return
      const el = document.getElementById(id)
      if (el) {
        if (ourY === null) {
          jump(el)
        } else {
          const pageMoved = Math.abs(window.scrollY - ourY) > 2
          const targetMoved = Math.abs(el.getBoundingClientRect().top - ourTop) > 2
          // A page that got shorter pulls the scroll position up by itself.
          const clamped = pageMoved && window.scrollY < ourY && window.scrollY >= root.scrollHeight - window.innerHeight - 2
          if (pageMoved && targetMoved && !clamped) {
            finish() // the reader scrolled
            return
          }
          if (pageMoved && !targetMoved) ourY = window.scrollY // the page itself kept the target in place (a chart link)
          else if (targetMoved || clamped) jump(el) // content above changed height
        }
      }
      ticks++
      calm = busy() ? 0 : calm + 1
      if (ticks < MAX_TICKS && (ticks < MIN_TICKS || calm < CALM_TICKS)) timer = window.setTimeout(tick, TICK_MS)
      else finish()
    }
    timer = window.setTimeout(tick, 0)
    return finish
  }, [ready, hash, pathname])
}
