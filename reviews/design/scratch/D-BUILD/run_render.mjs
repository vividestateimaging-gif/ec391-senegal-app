// D-BUILD helper: runs the design worktree's render test (app/scripts/test-render.mjs)
// on its own port, so it never collides with a render test that another agent
// runs in the main checkout on the default port 4179.
// Usage: node reviews/design/scratch/D-BUILD/run_render.mjs [port]
import { spawnSync } from 'node:child_process'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const REPO = path.resolve(HERE, '..', '..', '..', '..')
const APP = path.join(REPO, '.worktrees', 'design', 'app')
const port = process.argv[2] || '4391'

console.log(`[run_render] ${APP} on port ${port}`)
const r = spawnSync(process.execPath, ['scripts/test-render.mjs'], {
  cwd: APP,
  stdio: 'inherit',
  env: { ...process.env, TEST_PORT: port },
})
process.exit(r.status ?? 1)
