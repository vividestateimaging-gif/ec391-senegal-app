// Renders page text from content/*.md and the Prompt Log files.
// Raw HTML in Markdown is not rendered (react-markdown default), which keeps
// the pages safe. Headings shift down a level so each page keeps one h1.

import { useMemo, type ComponentPropsWithoutRef } from 'react'
import ReactMarkdown, { type Components, type ExtraProps } from 'react-markdown'
import { Link } from 'react-router'
import remarkGfm from 'remark-gfm'

type HeadingProps = ComponentPropsWithoutRef<'h2'> & ExtraProps
type HeadingTag = 'h2' | 'h3' | 'h4' | 'h5' | 'h6'

function makeHeading(level: number, offset: number) {
  const Tag = `h${Math.min(6, Math.max(2, level + offset))}` as HeadingTag
  return function Heading({ node, ...props }: HeadingProps) {
    void node
    return <Tag {...props} />
  }
}

interface Props {
  text: string
  /** How many levels to push headings down (1 turns "# Title" into an h2). */
  headingOffset?: number
  className?: string
}

export function Markdown({ text, headingOffset = 1, className }: Props) {
  const components = useMemo<Components>(
    () => ({
      h1: makeHeading(1, headingOffset),
      h2: makeHeading(2, headingOffset),
      h3: makeHeading(3, headingOffset),
      h4: makeHeading(4, headingOffset),
      h5: makeHeading(5, headingOffset),
      h6: makeHeading(6, headingOffset),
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
      table({ node, ...props }) {
        void node
        return (
          <div className="table-scroll" role="region" aria-label="Table" tabIndex={0}>
            <table className="data-table" {...props} />
          </div>
        )
      },
    }),
    [headingOffset],
  )
  return (
    <div className={`prose${className ? ` ${className}` : ''}`}>
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={components}>
        {text}
      </ReactMarkdown>
    </div>
  )
}
