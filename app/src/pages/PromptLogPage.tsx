// The Prompt Log page: prompt-log/PROMPTS.md (browsable, with a download),
// prompt-log/OTHER-TOOLS.md, AI-CHECKS.md and how we check AI output. These
// are the Markdown files submitted with the site link, shown as written.
// AI-CHECKS.md may have no entries yet, so the page says so and never makes
// one up. Site text rule: plain English, no em dashes, no semicolons.

import type { ReactNode } from 'react'
import { Link } from 'react-router'
import { PageHeader, Placeholder, PrevNext } from '../components/PageParts'
import { dataUrl, loadText } from '../lib/data'
import { formatDate } from '../lib/format'
import { useAsync, usePageTitle } from '../lib/hooks'
import { METHODS_PATH, PROMPT_LOG_PATH } from '../lib/pages'
import type { SiteIndex } from '../lib/types'
import { useSiteData } from '../lib/useSiteData'
import { PromptLogBrowser } from './promptlog/PromptLogBrowser'
import { RecordView } from './promptlog/RecordView'
import { repoFile, repoFolder } from './repo'
import { useHashScroll } from './useHashScroll'
import './docPages.css'

interface DocDef {
  id: string
  title: string
  key: keyof SiteIndex['docs']
  repoPath: string
  fileName: string
}

const PROMPTS: DocDef = {
  id: 'prompts',
  title: 'Prompt log',
  key: 'prompts',
  repoPath: 'prompt-log/PROMPTS.md',
  fileName: 'PROMPTS.md',
}
const OTHER_TOOLS: DocDef = {
  id: 'other-tools',
  title: 'Prompts in other AI tools',
  key: 'other_tools',
  repoPath: 'prompt-log/OTHER-TOOLS.md',
  fileName: 'OTHER-TOOLS.md',
}
const AI_CHECKS: DocDef = {
  id: 'ai-checks',
  title: 'AI checks',
  key: 'ai_checks',
  repoPath: 'AI-CHECKS.md',
  fileName: 'AI-CHECKS.md',
}

const ON_THIS_PAGE = [
  { id: PROMPTS.id, label: PROMPTS.title },
  { id: OTHER_TOOLS.id, label: OTHER_TOOLS.title },
  { id: AI_CHECKS.id, label: AI_CHECKS.title },
  { id: 'how-we-check', label: 'How we check AI output' },
]

/**
 * One file: its heading, where it lives, a download link, then its body.
 * `text` is undefined while loading and null when the file is missing.
 */
function DocSection({
  doc,
  path,
  text,
  built,
  children,
}: {
  doc: DocDef
  path: string | null
  text: string | null | undefined
  built: string | null
  children: (text: string) => ReactNode
}) {
  const headingId = `${doc.id}-heading`
  return (
    <section className="doc-section" id={doc.id} aria-labelledby={headingId}>
      <h2 id={headingId}>{doc.title}</h2>
      <p className="doc-source">
        From{' '}
        <a href={repoFile(doc.repoPath)} target="_blank" rel="noopener noreferrer">
          <code>{doc.repoPath}</code>
        </a>
        {path && (
          <>
            {' '}
            <a href={dataUrl(path)} download={doc.fileName}>
              Download the Markdown file
            </a>
          </>
        )}
        {built && <span className="doc-built">This copy is from the last site build, on {formatDate(built)}.</span>}
      </p>
      {text === undefined && <p className="loading-text">Loading…</p>}
      {text && children(text)}
      {text !== undefined && !text && <Placeholder>This file is not in the site yet.</Placeholder>}
    </section>
  )
}

const DOCS = [PROMPTS, OTHER_TOOLS, AI_CHECKS]

/** Loads the three files together, so the page can jump to an #anchor once all of them are in place. */
function useDocs(index: SiteIndex | null) {
  const paths = DOCS.map((d) => (index ? index.docs[d.key] : null))
  const state = useAsync(
    () => (index ? Promise.all(paths.map((p) => (p ? loadText(p).catch(() => null) : Promise.resolve(null)))) : Promise.resolve(null)),
    [index ? 'ready' : 'waiting', ...paths],
  )
  const texts: (string | null | undefined)[] =
    state.status === 'ready' && state.value ? state.value : state.status === 'error' ? DOCS.map(() => null) : DOCS.map(() => undefined)
  return { texts, ready: state.status !== 'loading' && !!index }
}

function HowWeCheck() {
  return (
    <section className="doc-section" id="how-we-check" aria-labelledby="how-we-check-heading">
      <h2 id="how-we-check-heading">How we check AI output</h2>
      <div className="prose">
        <p>AI agents did most of the work on this site, so we check their output in four ways.</p>
        <ul>
          <li>
            <strong>The chart validator.</strong> The site will not build if a chart file misses its axis labels,
            units, sources with links and download dates, footnote or takeaway, or if it cites a website outside our
            approved list (
            <a href={repoFile('scripts/validate_charts.py')} target="_blank" rel="noopener noreferrer">
              <code>scripts/validate_charts.py</code>
            </a>
            ). The one exception is the official texts behind three facts in section 7, which it accepts only when the
            chart labels them as outside the approved list.
          </li>
          <li>
            <strong>Check scripts.</strong> Sections 5, 6, 7 and the case study each have a script that works out the
            headline numbers a second way, straight from the clean data, and fails if any number differs from the
            chart files (<code>check_numbers.py</code> in{' '}
            <a href={repoFolder('analysis')} target="_blank" rel="noopener noreferrer">
              <code>analysis/</code>
            </a>
            ).
          </li>
          <li>
            <strong>Independent checker agents.</strong> Before we submit, three agents that start fresh, with no
            memory of how the site was built, check it. One works out every number again from the raw files, one
            checks every written claim against approved sources, and one grades the site against the course rubric.
            Our rule is that a checker never runs on the same model as the agent whose work it checks.
          </li>
          <li>
            <strong>People.</strong> Cayden reads every section&apos;s takeaways at the review gates and integrates
            revisions, while Jae (Sections 1 to 2), Ayush (Sections 3 to 4), Xuanyi Jiang (Sections 5 to 6), and Oumou
            (Sections 7 and 9) verify their assigned sections against raw sources, calculations, charts, and citations,
            with Oumou reviewing overall rubric coverage. When an agent finds an AI mistake, it writes a candidate
            entry, and the entry goes into the AI checks once Cayden adds our own take.
          </li>
        </ul>
        <p>
          The <Link to={METHODS_PATH}>Methods</Link> page explains how every number is built from raw data.
        </p>
      </div>
    </section>
  )
}

export function PromptLogPage() {
  usePageTitle('Prompt Log')
  const { index } = useSiteData()
  const built = index?.generated ? index.generated.slice(0, 10) : null
  const { texts, ready } = useDocs(index)
  useHashScroll(ready)

  return (
    <article className="page page-docs">
      <PageHeader
        kicker="AI use"
        title="Prompt Log"
        lead="Our prompts and our critical review of AI output. These are the same Markdown files we submit with the site link."
      />
      <nav className="toc" aria-label="On this page">
        <ul>
          {ON_THIS_PAGE.map((d) => (
            <li key={d.id}>
              <a href={`#${d.id}`}>{d.label}</a>
            </li>
          ))}
        </ul>
      </nav>
      {index && (
        <>
          <DocSection doc={PROMPTS} path={index.docs.prompts} text={texts[0]} built={built}>
            {(text) => <PromptLogBrowser text={text} />}
          </DocSection>
          <DocSection doc={OTHER_TOOLS} path={index.docs.other_tools} text={texts[1]} built={null}>
            {(text) => (
              <RecordView
                text={text}
                empty={
                  <p>
                    No prompts from other AI tools are logged yet. Team members paste any prompt they used in another AI
                    tool here by hand, with the date and their name.
                  </p>
                }
              />
            )}
          </DocSection>
          <DocSection doc={AI_CHECKS} path={index.docs.ai_checks} text={texts[2]} built={null}>
            {(text) => (
              <RecordView
                text={text}
                empty={
                  <>
                    <p>
                      Each entry needs our own take on what went wrong, written by Cayden after he reviews it, so
                      entries are added only after that review. Until then, the candidate entries that our agents and
                      checkers wrote wait in the{' '}
                      <a href={repoFolder('reviews/ai-checks')} target="_blank" rel="noopener noreferrer">
                        <code>reviews/ai-checks</code>
                      </a>{' '}
                      folder of our repository.
                    </p>
                    <p>
                      <a href="#how-we-check">How we check AI output</a> explains where the candidates come from.
                    </p>
                  </>
                }
              />
            )}
          </DocSection>
        </>
      )}
      <HowWeCheck />
      <PrevNext path={PROMPT_LOG_PATH} />
    </article>
  )
}
