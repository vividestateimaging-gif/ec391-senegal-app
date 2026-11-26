// Column hints for tables in page text (content/*.md), so they read like the
// chart tables (components/DataTable.tsx) on every screen:
//   - a column with a cell longer than 60 characters gets the "wide" class,
//     a readable minimum width instead of a narrow column of single words.
//     The first column holds the row labels and wraps freely, so on a phone
//     the labels and the values next to them both fit on screen.
//   - a column whose cells are all 18 characters or shorter keeps each cell on
//     one line ("nowrap"), so "60.7 out of 100" does not break into three lines
// Header cells only get "wide": they wrap freely. The text is never changed.

interface HastNode {
  type: string
  tagName?: string
  value?: string
  properties?: Record<string, unknown>
  children?: HastNode[]
}

const WIDE = 60
const SHORT = 18

function textOf(node: HastNode): string {
  if (node.type === 'text') return node.value ?? ''
  return (node.children ?? []).map(textOf).join('')
}

function addClass(node: HastNode, name: string) {
  const props = (node.properties ??= {})
  const prev = props.className
  const list = Array.isArray(prev) ? prev.map(String) : typeof prev === 'string' ? prev.split(/\s+/) : []
  if (!list.includes(name)) props.className = [...list.filter(Boolean), name]
}

interface Row {
  head: boolean
  cells: HastNode[]
}

function markColumns(table: HastNode) {
  const rows: Row[] = []
  const collect = (node: HastNode, head: boolean) => {
    for (const child of node.children ?? []) {
      if (child.type !== 'element') continue
      if (child.tagName === 'thead') collect(child, true)
      else if (child.tagName === 'tbody' || child.tagName === 'tfoot') collect(child, false)
      else if (child.tagName === 'tr') {
        const cells = (child.children ?? []).filter((c) => c.type === 'element' && (c.tagName === 'td' || c.tagName === 'th'))
        rows.push({ head, cells })
      }
    }
  }
  collect(table, false)
  // Longest body cell of each column, in characters.
  const longest: number[] = []
  for (const row of rows) {
    if (row.head) continue
    row.cells.forEach((cell, j) => {
      longest[j] = Math.max(longest[j] ?? 0, textOf(cell).trim().length)
    })
  }
  for (const row of rows) {
    row.cells.forEach((cell, j) => {
      const n = longest[j] ?? 0
      if (n > WIDE) {
        if (j > 0) addClass(cell, 'wide')
      } else if (!row.head && n > 0 && n <= SHORT) addClass(cell, 'nowrap')
    })
  }
}

/** rehype plugin: column classes for every table in a Markdown text. */
export function rehypeTableColumns() {
  return (tree: HastNode) => {
    const walk = (node: HastNode) => {
      if (node.type === 'element' && node.tagName === 'table') markColumns(node)
      else node.children?.forEach(walk)
    }
    walk(tree)
  }
}
