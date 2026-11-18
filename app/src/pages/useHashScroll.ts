import { useEffect } from 'react'
import { useLocation } from 'react-router'

/**
 * Scrolls to the element named in the address (#id) once `ready` is true.
 * Pages whose text loads after the first render need this, because the
 * browser looks for the anchor before the element exists. A folded entry
 * (for example /prompt-log#prompt-12) is unfolded too.
 */
export function useHashScroll(ready: boolean) {
  const { hash } = useLocation()
  useEffect(() => {
    if (!ready || hash.length < 2) return
    let id = hash.slice(1)
    try {
      id = decodeURIComponent(id)
    } catch {
      // keep the raw id
    }
    const el = document.getElementById(id)
    if (!el) return
    if (el instanceof HTMLDetailsElement) el.open = true
    el.scrollIntoView({ block: 'start' })
  }, [ready, hash])
}
