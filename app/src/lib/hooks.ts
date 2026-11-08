import { useEffect, useState, type DependencyList } from 'react'

export type AsyncState<T> =
  | { status: 'loading' }
  | { status: 'ready'; value: T }
  | { status: 'error'; error: string }

/** Run an async loader and track its state. Re-runs when deps change. */
export function useAsync<T>(load: () => Promise<T>, deps: DependencyList): AsyncState<T> {
  // Each result is stored with the deps it was loaded for, so a change of deps
  // reads as "loading" right away without resetting state inside the effect.
  const key = JSON.stringify(deps)
  const [state, setState] = useState<{ key: string; value: AsyncState<T> } | null>(null)
  // The caller lists the dependencies of `load` (simple values only).
  useEffect(() => {
    let alive = true
    load().then(
      (value) => {
        if (alive) setState({ key, value: { status: 'ready', value } })
      },
      (e: unknown) => {
        if (alive) setState({ key, value: { status: 'error', error: e instanceof Error ? e.message : String(e) } })
      },
    )
    return () => {
      alive = false
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key])
  return state && state.key === key ? state.value : { status: 'loading' }
}

export function useMediaQuery(query: string): boolean {
  const get = () => typeof window !== 'undefined' && window.matchMedia(query).matches
  const [matches, setMatches] = useState(get)
  useEffect(() => {
    const mql = window.matchMedia(query)
    const onChange = () => setMatches(mql.matches)
    onChange()
    mql.addEventListener('change', onChange)
    return () => mql.removeEventListener('change', onChange)
  }, [query])
  return matches
}

export function usePageTitle(title: string) {
  useEffect(() => {
    document.title = title ? `${title} | Senegal Country App` : 'Senegal Country App'
  }, [title])
}
