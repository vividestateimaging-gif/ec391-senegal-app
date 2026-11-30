// Checks a chart file against charts/SCHEMA.md before the app draws it.
// The build already runs scripts/validate_charts.py on charts/. This check
// repeats the same rules in the browser (plus data-shape checks the Python
// script does not do), so a bad file shows a visible error box instead of a
// broken or misleading chart.

import {
  AXES_NOT_NEEDED,
  CHART_TYPES,
  DASHES,
  SECTIONS,
  SERIES_TYPES,
  type ChartSpec,
  type ChartType,
} from './types'

export type ValidationResult =
  | { ok: true; chart: ChartSpec; warnings: string[] }
  | { ok: false; errors: string[] }

const REQUIRED = [
  'id',
  'section',
  'title',
  'type',
  'units',
  'data',
  'sources',
  'note',
  'takeaway',
  'rubric_rows',
  'script',
] as const

type Obj = Record<string, unknown>

export function isObj(v: unknown): v is Obj {
  return typeof v === 'object' && v !== null && !Array.isArray(v)
}

function isEmpty(v: unknown): boolean {
  return (
    v === undefined ||
    v === null ||
    v === '' ||
    (Array.isArray(v) && v.length === 0) ||
    (isObj(v) && Object.keys(v).length === 0)
  )
}

const isNumOrNull = (v: unknown) => v === null || (typeof v === 'number' && Number.isFinite(v))
const isText = (v: unknown) => typeof v === 'string' && v.trim() !== ''

export function isIsoDate(s: string): boolean {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s)
  if (!m) return false
  const [y, mo, d] = [Number(m[1]), Number(m[2]), Number(m[3])]
  const date = new Date(Date.UTC(y, mo - 1, d))
  return date.getUTCFullYear() === y && date.getUTCMonth() === mo - 1 && date.getUTCDate() === d
}

export function validateChart(raw: unknown, expectedId?: string): ValidationResult {
  const errors: string[] = []
  const warnings: string[] = []

  if (!isObj(raw)) return { ok: false, errors: ['The file is not a JSON object.'] }
  const c = raw

  for (const k of REQUIRED) {
    if (isEmpty(c[k])) errors.push(`missing or empty '${k}'`)
  }
  for (const k of ['id', 'title', 'units', 'note', 'takeaway', 'script', 'subtitle', 'x_label', 'y_label']) {
    if (c[k] !== undefined && c[k] !== null && typeof c[k] !== 'string') errors.push(`'${k}' must be text`)
  }
  if (expectedId && typeof c.id === 'string' && c.id !== expectedId) {
    errors.push(`id '${c.id}' does not match the file name '${expectedId}'`)
  }

  const type = c.type
  const knownType = typeof type === 'string' && (CHART_TYPES as readonly string[]).includes(type)
  if (!isEmpty(type) && !knownType) errors.push(`unknown type '${String(type)}'`)

  if (!isEmpty(c.section) && !(SECTIONS as readonly string[]).includes(String(c.section))) {
    errors.push(`unknown section '${String(c.section)}'`)
  }

  if (knownType && !AXES_NOT_NEEDED.includes(type as ChartType)) {
    for (const k of ['x_label', 'y_label']) {
      if (isEmpty(c[k])) errors.push(`missing '${k}' (axes must be labeled with units)`)
    }
  }

  if (!isEmpty(c.sources)) {
    if (!Array.isArray(c.sources)) {
      errors.push(`'sources' must be a list`)
    } else {
      c.sources.forEach((s, i) => {
        if (!isObj(s)) {
          errors.push(`sources[${i}] must be an object`)
          return
        }
        for (const k of ['name', 'url', 'retrieved']) {
          if (isEmpty(s[k])) errors.push(`sources[${i}] missing '${k}'`)
        }
        if (typeof s.url === 'string' && s.url && !/^https?:\/\//i.test(s.url)) {
          errors.push(`sources[${i}] url must start with http:// or https://`)
        }
        if (typeof s.retrieved === 'string' && s.retrieved && !isIsoDate(s.retrieved)) {
          errors.push(`sources[${i}] retrieved must be a date written YYYY-MM-DD`)
        }
      })
    }
  }

  if (!isEmpty(c.rubric_rows)) {
    if (!Array.isArray(c.rubric_rows) || !c.rubric_rows.every((r) => typeof r === 'string')) {
      errors.push(`'rubric_rows' must be a list of rubric ids such as "3.1"`)
    }
  }

  if (c.rank !== undefined && c.rank !== null) {
    if (!isObj(c.rank)) {
      errors.push(`'rank' must be an object`)
    } else {
      for (const k of ['global', 'global_n', 'regional', 'regional_n']) {
        if (c.rank[k] !== undefined && !isNumOrNull(c.rank[k])) errors.push(`rank.${k} must be a number or null`)
      }
    }
  }

  checkExtras(c, errors, warnings)

  if (knownType && isObj(c.data)) {
    checkData(type as ChartType, c.data, c, errors, warnings)
  } else if (!isEmpty(c.data) && !isObj(c.data)) {
    errors.push(`'data' must be an object`)
  }

  if (errors.length) return { ok: false, errors }
  return { ok: true, chart: c as unknown as ChartSpec, warnings }
}

/**
 * Optional fields the app draws (events, preliminary_x, reference_lines,
 * pending_clearance, log scales). A list of the wrong type is an error, so a
 * preliminary point can never pass as final by accident. A single unusable
 * event or guide line is only a warning and is left off the chart.
 */
function checkExtras(c: Obj, errors: string[], warnings: string[]) {
  if (c.events !== undefined) {
    if (!Array.isArray(c.events)) {
      errors.push(`'events' must be a list`)
    } else {
      c.events.forEach((e, i) => {
        if (!isObj(e) || !(typeof e.x === 'number' || isText(e.x)) || !isText(e.label)) {
          warnings.push(`events[${i}] needs an x and a label, so it is not drawn`)
        } else if (e.y !== undefined && e.y !== null && !(typeof e.y === 'number' && Number.isFinite(e.y))) {
          warnings.push(`events[${i}].y must be a number, so the event is drawn as a vertical line`)
        }
      })
    }
  }
  if (c.preliminary_x !== undefined) {
    if (!Array.isArray(c.preliminary_x) || !c.preliminary_x.every((v) => typeof v === 'number' || typeof v === 'string')) {
      errors.push(`'preliminary_x' must be a list of x values, such as [2025]`)
    }
  }
  if (c.reference_lines !== undefined) {
    if (!Array.isArray(c.reference_lines)) {
      errors.push(`'reference_lines' must be a list`)
    } else {
      c.reference_lines.forEach((r, i) => {
        if (!isObj(r) || (r.axis !== 'x' && r.axis !== 'y') || !(typeof r.value === 'number' || isText(r.value))) {
          warnings.push(`reference_lines[${i}] needs an axis ("x" or "y") and a value, so it is not drawn`)
        }
      })
    }
  }
  if (c.pending_clearance !== undefined) {
    if (!Array.isArray(c.pending_clearance) || !c.pending_clearance.every((v) => typeof v === 'string')) {
      errors.push(`'pending_clearance' must be a list of decision ids, such as ["G1.8"]`)
    }
  }
  for (const k of ['x_scale', 'y_scale']) {
    if (c[k] !== undefined && c[k] !== 'log' && c[k] !== 'linear') warnings.push(`${k} '${String(c[k])}' is not "log", so the axis is linear`)
  }
}

function checkMatrix(z: unknown, nRows: number, nCols: number, label: string, errors: string[]) {
  if (!Array.isArray(z)) {
    errors.push(`${label} must be a list of rows`)
    return
  }
  if (z.length !== nRows) errors.push(`${label} has ${z.length} rows but data.y has ${nRows} labels`)
  z.forEach((row, i) => {
    if (!Array.isArray(row)) {
      errors.push(`${label}[${i}] must be a list`)
      return
    }
    if (row.length !== nCols) errors.push(`${label}[${i}] has ${row.length} values but data.x has ${nCols} labels`)
    if (!row.every(isNumOrNull)) errors.push(`${label}[${i}] must hold only numbers or null`)
  })
}

/**
 * A capped heatmap (charts/SCHEMA.md): data.z_cap is where the color stops,
 * data.text and data.text_frames hold the true values that the cells, the
 * tooltips and the table print. A text matrix of the wrong shape, or a year
 * without its text, would print wrong numbers, so those are errors. A cell
 * whose color value is not its true value capped at z_cap is a warning.
 */
function checkHeatmapText(d: Obj, nRows: number, nCols: number, errors: string[], warnings: string[]) {
  const cap = d.z_cap
  if (cap !== undefined && (typeof cap !== 'number' || !Number.isFinite(cap))) {
    errors.push(`data.z_cap must be a number`)
    return
  }
  const before = errors.length
  if (d.text !== undefined) checkMatrix(d.text, nRows, nCols, 'data.text', errors)
  if (d.text_frames !== undefined) {
    if (!isObj(d.text_frames)) {
      errors.push(`data.text_frames must be an object such as {"2013": [[...]], "2023": [[...]]}`)
    } else if (!isObj(d.frames)) {
      warnings.push(`data.text_frames is only used with data.frames`)
    } else {
      const want = Object.keys(d.frames).sort()
      const got = Object.keys(d.text_frames).sort()
      if (JSON.stringify(want) !== JSON.stringify(got)) {
        errors.push(`data.text_frames must have the same years as data.frames (${want.join(', ')}), not ${got.join(', ')}`)
      }
      for (const [k, m] of Object.entries(d.text_frames)) checkMatrix(m, nRows, nCols, `data.text_frames["${k}"]`, errors)
    }
  }
  if (errors.length > before) return
  const capped = (v: number) => (typeof cap === 'number' ? Math.min(v, cap) : v)
  const agrees = (z: unknown, text: unknown, label: string) => {
    if (!Array.isArray(z) || !Array.isArray(text)) return
    for (let i = 0; i < z.length; i++) {
      for (let j = 0; j < (z[i] as unknown[]).length; j++) {
        const zv = (z[i] as unknown[])[j]
        const tv = (text[i] as unknown[])[j]
        const same =
          (zv === null && tv === null) ||
          (typeof zv === 'number' && typeof tv === 'number' && Math.abs(zv - capped(tv)) <= 1e-6 * Math.max(1, Math.abs(zv)))
        if (!same) {
          warnings.push(`${label} row ${i + 1}, column ${j + 1}: the color value ${String(zv)} is not the printed value ${String(tv)}${typeof cap === 'number' ? ` capped at ${cap}` : ''}`)
          return
        }
      }
    }
  }
  if (d.text !== undefined) agrees(d.z, d.text, 'data.z')
  if (isObj(d.frames) && isObj(d.text_frames)) {
    for (const [k, m] of Object.entries(d.frames)) agrees(m, d.text_frames[k], `data.frames["${k}"]`)
  }
}

function checkData(type: ChartType, d: Obj, c: Obj, errors: string[], warnings: string[]) {
  if (SERIES_TYPES.includes(type)) {
    if (!Array.isArray(d.series) || d.series.length === 0) {
      errors.push(`data.series must be a non-empty list`)
      return
    }
    d.series.forEach((s, i) => {
      const where = `data.series[${i}]`
      if (!isObj(s)) {
        errors.push(`${where} must be an object`)
        return
      }
      if (!isText(s.name)) errors.push(`${where} needs a 'name'`)
      if (s.iso3 !== undefined && s.iso3 !== null && typeof s.iso3 !== 'string') errors.push(`${where}.iso3 must be text`)
      if (!Array.isArray(s.x) || s.x.length === 0) errors.push(`${where}.x must be a non-empty list`)
      if (!Array.isArray(s.y) || s.y.length === 0) errors.push(`${where}.y must be a non-empty list`)
      if (Array.isArray(s.x) && Array.isArray(s.y)) {
        if (s.x.length !== s.y.length) errors.push(`${where} has ${s.x.length} x values but ${s.y.length} y values`)
        if (!s.y.every(isNumOrNull)) errors.push(`${where}.y must hold only numbers or null`)
        if (!s.x.every((v) => v === null || typeof v === 'string' || typeof v === 'number')) {
          errors.push(`${where}.x must hold only numbers or text`)
        }
        if (type !== 'scatter' && s.x.some((v) => v === null)) errors.push(`${where}.x must not contain null`)
      }
      if (s.dash !== undefined && !(DASHES as readonly string[]).includes(String(s.dash))) {
        warnings.push(`${where}.dash '${String(s.dash)}' is not a known line style, so the line is solid`)
      }
      if (
        s.style !== undefined &&
        !(typeof s.style === 'string' && (/^(dashed|dotted|solid|dash-dot)$/i.test(s.style.trim()) || (DASHES as readonly string[]).includes(s.style.trim())))
      ) {
        warnings.push(`${where}.style '${String(s.style)}' is not "dashed", "dotted" or "solid", so it is ignored`)
      }
      for (const k of ['forecast', 'preliminary']) {
        if (s[k] !== undefined && typeof s[k] !== 'boolean') warnings.push(`${where}.${k} must be true or false`)
      }
      if (s.mode !== undefined && !/^(lines|markers)(\+(lines|markers))?$/.test(String(s.mode))) {
        warnings.push(`${where}.mode '${String(s.mode)}' is not lines, markers or lines+markers, so it is ignored`)
      }
      for (const k of ['size', 'label']) {
        if (s[k] === undefined) continue
        if (type !== 'scatter') {
          warnings.push(`${where}.${k} is only used by scatter charts`)
          continue
        }
        if (!Array.isArray(s[k]) || (Array.isArray(s.x) && (s[k] as unknown[]).length !== s.x.length)) {
          errors.push(`${where}.${k} must be a list as long as x`)
        }
      }
    })
    if (c.year_slider === true) warnings.push(`year_slider is only used by heatmaps with frames`)
    return
  }

  if (type === 'heatmap') {
    const okX = Array.isArray(d.x) && d.x.length > 0
    const okY = Array.isArray(d.y) && d.y.length > 0
    if (!okX) errors.push(`data.x must be a non-empty list of column labels`)
    if (!okY) errors.push(`data.y must be a non-empty list of row labels`)
    if (!okX || !okY) return
    const nCols = (d.x as unknown[]).length
    const nRows = (d.y as unknown[]).length
    checkMatrix(d.z, nRows, nCols, 'data.z', errors)
    if (d.frames !== undefined) {
      if (!isObj(d.frames) || Object.keys(d.frames).length === 0) {
        errors.push(`data.frames must be an object such as {"2013": [[...]], "2023": [[...]]}`)
      } else {
        for (const [k, m] of Object.entries(d.frames)) checkMatrix(m, nRows, nCols, `data.frames["${k}"]`, errors)
      }
    }
    if (d.zmid !== undefined && (typeof d.zmid !== 'number' || !Number.isFinite(d.zmid))) {
      errors.push(`data.zmid must be a number`)
    }
    checkHeatmapText(d, nRows, nCols, errors, warnings)
    if (c.year_slider === true && d.frames === undefined) warnings.push(`year_slider is true but data.frames is missing`)
    return
  }

  if (type === 'radar') {
    if (!Array.isArray(d.axes) || d.axes.length < 3 || !d.axes.every(isText)) {
      errors.push(`data.axes must be a list of at least 3 axis names`)
      return
    }
    const n = d.axes.length
    if (!Array.isArray(d.series) || d.series.length === 0) {
      errors.push(`data.series must be a non-empty list`)
      return
    }
    d.series.forEach((s, i) => {
      const where = `data.series[${i}]`
      if (!isObj(s)) {
        errors.push(`${where} must be an object`)
        return
      }
      if (!isText(s.name)) errors.push(`${where} needs a 'name'`)
      if (!Array.isArray(s.values) || s.values.length !== n) {
        errors.push(`${where}.values must have one value per axis (${n})`)
      } else if (!s.values.every(isNumOrNull)) {
        errors.push(`${where}.values must hold only numbers or null`)
      }
    })
    return
  }

  if (type === 'table') {
    if (!Array.isArray(d.columns) || d.columns.length === 0 || !d.columns.every((v) => typeof v === 'string')) {
      errors.push(`data.columns must be a non-empty list of column names`)
      return
    }
    const n = d.columns.length
    if (!Array.isArray(d.rows) || d.rows.length === 0) {
      errors.push(`data.rows must be a non-empty list of rows`)
      return
    }
    d.rows.forEach((r, i) => {
      if (!Array.isArray(r) || r.length !== n) {
        errors.push(`data.rows[${i}] must have ${n} cells, one per column`)
      } else if (!r.every((v) => v === null || typeof v === 'string' || (typeof v === 'number' && Number.isFinite(v)))) {
        errors.push(`data.rows[${i}] must hold only text, numbers or null`)
      }
    })
    return
  }

  if (type === 'treemap') {
    const { labels, parents, values } = d
    if (!Array.isArray(labels) || labels.length === 0 || !labels.every((v) => typeof v === 'string')) {
      errors.push(`data.labels must be a non-empty list of names`)
      return
    }
    if (!Array.isArray(parents) || parents.length !== labels.length || !parents.every((v) => typeof v === 'string')) {
      errors.push(`data.parents must be a list of names as long as data.labels ("" for the top level)`)
    }
    if (
      !Array.isArray(values) ||
      values.length !== labels.length ||
      !values.every((v) => typeof v === 'number' && Number.isFinite(v) && v >= 0)
    ) {
      errors.push(`data.values must be a list of numbers (zero or more) as long as data.labels`)
    }
    if (new Set(labels).size !== labels.length) errors.push(`data.labels must be unique`)
  }
}
