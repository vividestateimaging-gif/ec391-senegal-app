// The project repository, linked from the Methods and Prompt Log pages.
// Defaults to the git remote "origin". Setting VITE_REPO_URL overrides it.
// The repository may be private: link to it, never call it public.

const ORIGIN = 'https://github.com/vividestateimaging-gif/ec391-senegal-app'

export const REPO_URL = (import.meta.env.VITE_REPO_URL || ORIGIN).replace(/\/+$/, '')

/** Address of a file in the repository (main branch). */
export function repoFile(path: string): string {
  return `${REPO_URL}/blob/main/${path}`
}

/** Address of a folder in the repository (main branch). */
export function repoFolder(path: string): string {
  return `${REPO_URL}/tree/main/${path}`
}

/** "https://github.com/owner/name" becomes "github.com/owner/name". */
export function shortRepo(): string {
  return REPO_URL.replace(/^https?:\/\//, '')
}
