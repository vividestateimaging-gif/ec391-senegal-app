// D-BUILD helper: why does the Vercel CLI say "fetch failed" when curl reaches
// the API? Calls the same API with Node's fetch (no token, so a 403 is the
// expected success) and prints the underlying cause of any failure.
// Usage: node reviews/design/scratch/D-BUILD/net_check.mjs
try {
  const res = await fetch('https://api.vercel.com/v2/user', { signal: AbortSignal.timeout(20000) })
  console.log(`Node fetch reached api.vercel.com: HTTP ${res.status}`)
} catch (e) {
  const cause = e?.cause
  console.log(`Node fetch failed: ${e?.message}`)
  console.log(`cause: ${cause?.code ?? ''} ${cause?.message ?? String(cause)}`)
  if (cause?.errors) for (const x of cause.errors) console.log(`  - ${x.code ?? ''} ${x.message ?? ''}`)
}
console.log(`node ${process.version}, NODE_EXTRA_CA_CERTS=${process.env.NODE_EXTRA_CA_CERTS ? 'set' : 'unset'}`)
// Proxy settings the Vercel CLI may honor (Node's own fetch ignores them). Only whether each is set, and the host.
for (const k of Object.keys(process.env).filter((n) => /proxy/i.test(n)).sort()) {
  let host = ''
  try {
    host = new URL(process.env[k]).host
  } catch {
    host = '(not a URL)'
  }
  console.log(`${k} is set (${host})`)
}
