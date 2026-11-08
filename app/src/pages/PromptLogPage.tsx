import { Markdown } from '../components/Markdown'
import { PageHeader, Placeholder, PrevNext } from '../components/PageParts'
import { dataUrl, loadText } from '../lib/data'
import { useAsync, usePageTitle } from '../lib/hooks'
import { PROMPT_LOG_PATH } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'
import type { SiteIndex } from '../lib/types'

interface DocDef {
  id: string
  title: string
  key: keyof SiteIndex['docs']
  repoPath: string
  fileName: string
}

const DOCS: DocDef[] = [
  { id: 'prompts', title: 'Prompt log', key: 'prompts', repoPath: 'prompt-log/PROMPTS.md', fileName: 'PROMPTS.md' },
  {
    id: 'other-tools',
    title: 'Prompts in other AI tools',
    key: 'other_tools',
    repoPath: 'prompt-log/OTHER-TOOLS.md',
    fileName: 'OTHER-TOOLS.md',
  },
  { id: 'ai-checks', title: 'AI checks', key: 'ai_checks', repoPath: 'AI-CHECKS.md', fileName: 'AI-CHECKS.md' },
]

function DocSection({ doc, path }: { doc: DocDef; path: string | null }) {
  const text = useAsync(() => (path ? loadText(path) : Promise.resolve(null)), [path])
  const headingId = `${doc.id}-heading`
  return (
    <section className="doc-section" id={doc.id} aria-labelledby={headingId}>
      <h2 id={headingId}>{doc.title}</h2>
      <p className="doc-source">
        From <code>{doc.repoPath}</code>
        {path && (
          <>
            {' '}
            <a href={dataUrl(path)} download={doc.fileName}>
              Download the Markdown file
            </a>
          </>
        )}
      </p>
      {text.status === 'loading' && <p className="loading-text">Loading…</p>}
      {text.status === 'ready' && text.value && <Markdown text={text.value} headingOffset={2} className="doc-body" />}
      {text.status !== 'loading' && !(text.status === 'ready' && text.value) && (
        <Placeholder>This file is not in the site yet.</Placeholder>
      )}
    </section>
  )
}

export function PromptLogPage() {
  usePageTitle('Prompt Log')
  const { index } = useSiteData()
  return (
    <article className="page page-docs">
      <PageHeader
        kicker="AI use"
        title="Prompt Log"
        lead="Our prompts and our critical review of AI output. These are the same Markdown files we submit with the site link."
      />
      <nav className="toc" aria-label="On this page">
        <ul>
          {DOCS.map((d) => (
            <li key={d.id}>
              <a href={`#${d.id}`}>{d.title}</a>
            </li>
          ))}
        </ul>
      </nav>
      {index && DOCS.map((d) => <DocSection key={d.id} doc={d} path={index.docs[d.key]} />)}
      <PrevNext path={PROMPT_LOG_PATH} />
    </article>
  )
}
