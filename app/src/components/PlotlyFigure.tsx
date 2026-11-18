// Thin wrapper around Plotly.react. Plotly is about 4.8 MB, so it loads on
// demand the first time a chart is drawn and is then reused.

import { useEffect, useRef, useState } from 'react'
import type { Config, Data, Layout } from 'plotly.js-dist-min'
import type { PlotObj } from '../lib/figure'

type PlotlyModule = typeof import('plotly.js-dist-min').default

let plotlyPromise: Promise<PlotlyModule> | null = null
let plotlyLoaded: PlotlyModule | null = null

function loadPlotly(): Promise<PlotlyModule> {
  if (!plotlyPromise) {
    plotlyPromise = import('plotly.js-dist-min').then((m) => {
      const mod = ((m as { default?: PlotlyModule }).default ?? m) as PlotlyModule
      plotlyLoaded = mod
      return mod
    })
    plotlyPromise.catch(() => {
      plotlyPromise = null
    })
  }
  return plotlyPromise
}

export type PlotState = 'loading' | 'ready' | 'error'

interface Props {
  data: PlotObj[]
  layout: PlotObj
  config: PlotObj
  height: number
  ariaLabel: string
  onState?: (s: PlotState) => void
}

export function PlotlyFigure({ data, layout, config, height, ariaLabel, onState }: Props) {
  const ref = useRef<HTMLDivElement>(null)
  const [state, setState] = useState<PlotState>('loading')

  useEffect(() => {
    let alive = true
    const el = ref.current
    if (!el) return
    loadPlotly()
      .then((Plotly) =>
        alive
          ? Plotly.react(el, data as unknown as Data[], layout as unknown as Partial<Layout>, config as unknown as Partial<Config>)
          : null,
      )
      .then(() => {
        if (alive) setState('ready')
      })
      .catch((e: unknown) => {
        console.error('Plotly could not draw the chart:', e)
        if (alive) setState('error')
      })
    return () => {
      alive = false
    }
  }, [data, layout, config])

  useEffect(() => {
    onState?.(state)
  }, [state, onState])

  // Redraw at the new width when the container changes size (sidebar, rotation).
  // Skip charts that are no longer on screen (a page being left, a closed
  // section): Plotly rejects those with "Resize must be passed a displayed
  // plot div element", which showed up as console errors on real pages.
  useEffect(() => {
    const el = ref.current
    if (!el || typeof ResizeObserver === 'undefined') return
    let frame = 0
    const ro = new ResizeObserver(() => {
      cancelAnimationFrame(frame)
      frame = requestAnimationFrame(() => {
        const shown = el.isConnected && el.getClientRects().length > 0
        if (!plotlyLoaded || !shown || !el.classList.contains('js-plotly-plot')) return
        Promise.resolve(plotlyLoaded.Plots.resize(el) as unknown).catch(() => undefined)
      })
    })
    ro.observe(el)
    return () => {
      cancelAnimationFrame(frame)
      ro.disconnect()
    }
  }, [])

  // Free Plotly's listeners when the chart leaves the page.
  useEffect(() => {
    const el = ref.current
    return () => {
      if (el && plotlyLoaded) plotlyLoaded.purge(el)
    }
  }, [])

  return (
    <div className="chart-plot-wrap" style={{ minHeight: height }}>
      <div ref={ref} className="chart-plot" style={{ height }} role="img" aria-label={ariaLabel} data-plot-state={state} />
      {state === 'loading' && <p className="chart-plot-status">Drawing the chart…</p>}
      {state === 'error' && (
        <p className="chart-plot-status chart-plot-status-error" role="alert">
          The chart could not be drawn in this browser. The data table below still lists every value.
        </p>
      )}
    </div>
  )
}
