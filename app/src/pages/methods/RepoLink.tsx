// A link to a file or folder in the project repository with plain words as its
// text, such as "data manifest" or "chart validator". The address still points
// at the file, so a reader can open it, but the Methods page never shows a file
// path in its prose (plain words everywhere, Cayden's decision 10 of Dec 1).

import type { ReactNode } from 'react'
import { repoFile, repoFolder } from '../repo'

/** Give `file` for a file or `folder` for a folder, and the plain words to show as children. */
export function RepoLink({ file, folder, children }: { file?: string; folder?: string; children: ReactNode }) {
  const href = file ? repoFile(file) : repoFolder(folder ?? '')
  return (
    <a href={href} target="_blank" rel="noopener noreferrer">
      {children}
    </a>
  )
}
