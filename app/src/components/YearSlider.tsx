// Year slider for heatmaps with "year_slider": true and data.frames. It sits
// between the chart title and the plot, so it never covers the axis labels,
// the takeaway or the notes. The chart opens on the year its takeaway
// describes (lib/figure.ts startFrame). When the reader moves to another
// year, a line says which year the takeaway describes, with a button back.

import { useEffect, useId, useState, type Dispatch, type SetStateAction } from 'react'

interface Props {
  years: string[]
  index: number
  onChange: Dispatch<SetStateAction<number>>
  /** Index of the year the takeaway describes, or null when the takeaway names none. */
  anchor?: number | null
}

export function YearSlider({ years, index, onChange, anchor = null }: Props) {
  const id = useId()
  const [playing, setPlaying] = useState(false)
  const last = years.length - 1
  // Playing stops by itself at the last year.
  const active = playing && index < last

  useEffect(() => {
    if (!active) return
    const t = window.setInterval(() => onChange((i) => Math.min(i + 1, last)), 1100)
    return () => window.clearInterval(t)
  }, [active, last, onChange])

  const play = () => {
    if (active) {
      setPlaying(false)
      return
    }
    if (index >= last) onChange(0)
    setPlaying(true)
  }

  const ticks = years.length <= 12 ? years : [years[0], years[last]]
  const back = anchor !== null && anchor >= 0 && anchor <= last && index !== anchor && !active ? anchor : null

  return (
    <div className="year-slider">
      <div className="year-slider-row">
        <button type="button" className="btn btn-quiet year-play" onClick={play} aria-pressed={active}>
          {active ? 'Pause' : 'Play'}
        </button>
        <label htmlFor={id} className="year-slider-label">
          Year
        </label>
        <div className="year-slider-track">
          <input
            id={id}
            type="range"
            min={0}
            max={last}
            step={1}
            value={index}
            aria-valuetext={years[index]}
            onChange={(e) => {
              setPlaying(false)
              onChange(Number(e.target.value))
            }}
          />
          <div className="year-slider-ticks" aria-hidden="true">
            {ticks.map((y) => (
              <span key={y}>{y}</span>
            ))}
          </div>
        </div>
        <output htmlFor={id} className="year-slider-value" aria-live="polite">
          {years[index]}
        </output>
      </div>
      {back !== null && (
        <p className="year-slider-anchor">
          The takeaway describes {years[back]}.{' '}
          <button type="button" className="btn btn-quiet btn-small" onClick={() => onChange(back)}>
            Show {years[back]}
          </button>
        </p>
      )}
    </div>
  )
}
