// Year slider for heatmaps with "year_slider": true and data.frames.

import { useEffect, useId, useState, type Dispatch, type SetStateAction } from 'react'

interface Props {
  years: string[]
  index: number
  onChange: Dispatch<SetStateAction<number>>
}

export function YearSlider({ years, index, onChange }: Props) {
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
    </div>
  )
}
