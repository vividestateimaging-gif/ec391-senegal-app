import { useEffect } from 'react'
import { useLocation } from 'react-router'

/**
 * Section pages render their text and charts after the first paint, so the
 * browser cannot find an address like /case-study#limits on its own, and
 * charts above the target change height while they load. Once `ready`, this
 * scrolls to the #anchor as soon as it exists, and again while the page
 * settles (about four seconds) if content above pushed it away. It stops as
 * soon as the reader scrolls: a wheel, touch, click or key press, or the page
 * moving in a way that only the reader can cause (a scrollbar drag). Links to
 * #chart-<id> work the same way.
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
    let stopped = false
    let timer = 0
    let tries = 0
    // Where this hook last left the page and the target.
    let ourY: number | null = null
    let ourTop = 0
    const stop = () => {
      stopped = true
    }
    const events = ['wheel', 'touchstart', 'pointerdown', 'keydown'] as const
    events.forEach((e) => window.addEventListener(e, stop, { passive: true, once: true }))

    const jump = (el: HTMLElement) => {
      el.scrollIntoView({ block: 'start' })
      ourY = window.scrollY
      ourTop = el.getBoundingClientRect().top
    }
    const tick = () => {
      if (stopped) return
      const el = document.getElementById(id)
      if (el) {
        if (ourY === null) {
          jump(el)
        } else {
          const pageMoved = Math.abs(window.scrollY - ourY) > 2
          const targetMoved = Math.abs(el.getBoundingClientRect().top - ourTop) > 2
          if (pageMoved && targetMoved) {
            stopped = true // the reader scrolled
            return
          }
          if (pageMoved) ourY = window.scrollY // the browser kept the target in place
          else if (targetMoved) jump(el) // content above changed height
        }
      }
      if (++tries < 16) timer = window.setTimeout(tick, 250)
    }
    timer = window.setTimeout(tick, 0)
    return () => {
      stopped = true
      window.clearTimeout(timer)
      events.forEach((e) => window.removeEventListener(e, stop))
    }
  }, [ready, hash, pathname])
}
