// Chart colors. The categorical palette and its order come from a validated
// reference palette (checked for color-vision-deficiency separation with a
// palette validator, adjacent pairs pass). The order is part of the safety
// check, so do not reorder or add colors. Three of the eight are lighter than
// 3:1 against white, which is why every chart also has a table view.
//
// Senegal's flag colors (FLAG) are used only as small accents in the page
// chrome, never to encode data.

export const SERIES_COLORS = [
  '#2a78d6', // 1 blue
  '#eb6834', // 2 orange
  '#1baf7a', // 3 aqua
  '#eda100', // 4 yellow
  '#e87ba4', // 5 magenta
  '#008300', // 6 green
  '#6250d6', // 7 violet
  '#e34948', // 8 red
] as const

/** Marker shapes paired with the color slots, a second cue besides color. */
export const SERIES_SYMBOLS = [
  'circle',
  'square',
  'diamond',
  'triangle-up',
  'triangle-down',
  'cross',
  'x',
  'star',
] as const

/** Regional and world aggregates are drawn in gray with a dash pattern. */
export const AGGREGATE_COLOR = '#6b6a65'
export const AGGREGATE_DASHES = ['dash', 'dot', 'dashdot'] as const

/**
 * Line styles for several series of one country or one measure group, in
 * order: the first is solid, the next dashed, then dotted (lib/peers.ts).
 */
export const VARIANT_DASHES = ['solid', 'dash', 'dot', 'dashdot', 'longdash', 'longdashdot'] as const

/**
 * How much black is mixed into a color when two series would otherwise look
 * the same (same color and same line style, or two bars of one color). These
 * are darker versions of the palette colors, not new colors, so the palette
 * check above still holds, and darker means more contrast on white.
 */
export const SHADE_STEPS = [0, 0.3, 0.5] as const

/** Mix a #rrggbb color with black. t = 0 keeps it, t = 1 is black. */
export function darken(hex: string, t: number): string {
  const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex)
  if (!m || t <= 0) return hex
  const ch = (v: string) =>
    Math.round(parseInt(v, 16) * (1 - Math.min(1, t)))
      .toString(16)
      .padStart(2, '0')
  return `#${ch(m[1])}${ch(m[2])}${ch(m[3])}`
}

/** Series beyond the eighth color fold into this gray (see console warning). */
export const OVERFLOW_COLOR = '#858480'

export const INK = {
  primary: '#1b1b19',
  secondary: '#4a4945',
  muted: '#5f5e59',
  grid: '#e6e5df',
  axis: '#c3c2b7',
  surface: '#ffffff',
} as const

export const FLAG = {
  green: '#00853f',
  yellow: '#fdef42',
  red: '#e31b23',
} as const

/** One-hue sequential ramp (light to dark) for magnitude heatmaps. */
export const SEQUENTIAL_SCALE: [number, string][] = [
  [0, '#cde2fb'],
  [0.17, '#9ec5f4'],
  [0.33, '#6da7ec'],
  [0.5, '#3987e5'],
  [0.67, '#256abf'],
  [0.83, '#184f95'],
  [1, '#0d366b'],
]

/** Diverging ramp: red below the midpoint, neutral gray at it, blue above it. */
export const DIVERGING_SCALE: [number, string][] = [
  [0, '#9b2c2b'],
  [0.25, '#e34948'],
  [0.5, '#f0efec'],
  [0.75, '#3987e5'],
  [1, '#104281'],
]

export const FONT_STACK =
  'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'

/** Add transparency to a #rrggbb color. */
export function withAlpha(hex: string, alpha: number): string {
  const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex)
  if (!m) return hex
  return `rgba(${parseInt(m[1], 16)}, ${parseInt(m[2], 16)}, ${parseInt(m[3], 16)}, ${alpha})`
}
