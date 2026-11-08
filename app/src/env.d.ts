/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Optional. GitHub repo URL, e.g. https://github.com/<owner>/ec391-senegal-app. Adds code links. */
  readonly VITE_REPO_URL?: string
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}
