// Renders page text from content/*.md and the Prompt Log files.
// Raw HTML in Markdown is not rendered (react-markdown default), which keeps
// the pages safe. Headings shift down a level so each page keeps one h1, and
// each heading gets an anchor id (the "On this page" list links to them).
// Chart ids cited in the text, such as "(s9-debt)", link to their chart.
// In page text a heading drops a leading checklist id ("X1 ") and a class
// citation drops its file path (lib/pageText.ts, remarkReaderText).
// Tables sit in a TableScroll box, and their columns get width hints
// (lib/tableColumns.ts), so a wide table never looks cut off.

import { useMemo, type ComponentPropsWithoutRef } from 'react'
import ReactMarkdown, { type Components, type ExtraProps } from 'react-markdown'
import { Link, useLocation } from 'react-router'
import remarkGfm from 'remark-gfm'
import { remarkChartRefs, useChartHref, useChartTitle } from '../lib/chartRefs'
import { remarkPendingMarks, remarkReaderText, slugify } from '../lib/pageText'
import { rehypeTableColumns } from '../lib/tableColumns'
import { TableScroll } from './TableScroll'

type HeadingProps = ComponentPropsWithoutRef<'h2'> & ExtraProps
type HeadingTag = 'h2' | 'h3' | 'h4' | 'h5' | 'h6'

const REHYPE = [rehypeTableColumns]

interface HastNode {
  type: string
  value?: string
  children?: HastNode[]
}

function hastText(node: HastNode | undefined): string {
  if (!node) return ''
  if (node.type === 'text') return node.value ?? ''
  return (node.children ?? []).map(hastText).join('')
}

function makeHeading(level: number, offset: number, withIds: boolean, idUpTo: number) {
  const tagLevel = Math.min(6, Math.max(2, level + offset))
  const Tag = `h${tagLevel}` as HeadingTag
  return function Heading({ node, ...props }: HeadingProps) {
    const id = withIds && tagLevel <= idUpTo ? slugify(hastText(node as HastNode).replace(/\s+/g, ' ').trim()) : undefined
    return <Tag id={id} {...props} />
  }
}

interface Props {
  text: string
  /** How many levels to push headings down (1 turns "# Title" into an h2). */
  headingOffset?: number
  className?: string
  /** Give h2 headings anchor ids and link cited chart ids (page text). */
  pageText?: boolean
  /** With pageText: the deepest heading level that gets an anchor id (2, or 3 for the home page's findings). */
  idUpTo?: number
}

export function Markdown({ text, headingOffset = 1, className, pageText = false, idUpTo = 2 }: Props) {
  const resolve = useChartHref()
  const titleOf = useChartTitle()
  const { pathname } = useLocation()
  const plugins = useMemo(
    () =>
      pageText
        ? [remarkGfm, remarkReaderText, remarkChartRefs(resolve, titleOf, pathname), remarkPendingMarks]
        : [remarkGfm],
    [pageText, resolve, titleOf, pathname],
  )
  const components = useMemo<Components>(
    () => ({
      h1: makeHeading(1, headingOffset, pageText, idUpTo),
      h2: makeHeading(2, headingOffset, pageText, idUpTo),
      h3: makeHeading(3, headingOffset, pageText, idUpTo),
      h4: makeHeading(4, headingOffset, pageText, idUpTo),
      h5: makeHeading(5, headingOffset, pageText, idUpTo),
      h6: makeHeading(6, headingOffset, pageText, idUpTo),
      a({ node, href, children, ...props }) {
        void node
        if (href && href.startsWith('/') && !href.startsWith('//')) {
          return (
            <Link to={href} {...props}>
              {children}
            </Link>
          )
        }
        const external = !!href && /^https?:/i.test(href)
        return (
          <a href={href} {...props} {...(external ? { target: '_blank', rel: 'noopener noreferrer' } : {})}>
            {children}
          </a>
        )
      },
      table({ node, className, ...props }) {
        void node
        return (
          <TableScroll label="Table">
            <table className={className ? `data-table ${className}` : 'data-table'} {...props} />
          </TableScroll>
        )
      },
    }),
    [headingOffset, pageText, idUpTo],
  )
  return (
    <div className={`prose${className ? ` ${className}` : ''}`}>
      <ReactMarkdown remarkPlugins={plugins} rehypePlugins={REHYPE} components={components}>
        {text}
      </ReactMarkdown>
    </div>
  )
}
