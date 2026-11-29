// D-AUDIT: checks that no audit server is still listening (lsof and ps are blocked in this session).
// Usage: node reviews/design/scratch/port_check.mjs
import net from 'node:net'

const ports = []
for (let p = 4291; p <= 4312; p++) ports.push(p)

function probe(port) {
  return new Promise((resolve) => {
    const s = net.connect({ host: '127.0.0.1', port })
    const done = (open) => { s.destroy(); resolve([port, open]) }
    s.setTimeout(800, () => done(false))
    s.once('connect', () => done(true))
    s.once('error', () => done(false))
  })
}

const results = await Promise.all(ports.map(probe))
const open = results.filter(([, o]) => o).map(([p]) => p)
console.log(open.length ? `still listening: ${open.join(', ')}` : `no server listening on ${ports[0]} to ${ports[ports.length - 1]}`)
