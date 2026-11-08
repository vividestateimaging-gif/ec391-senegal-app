# MOCK charts (testing only)

These three files exist only to test the website. **Every number in them is invented** and follows an obvious pattern (straight lines, constants, zigzags, a checkerboard). They say nothing about Senegal or any other country.

| File | Type | Tests |
|---|---|---|
| `mock-line.json` | line, section 3 | lines, end labels, a missing value, the peer switcher (11 series) |
| `mock-heatmap.json` | heatmap, section 4 | year slider with frames 2000, 2005, 2010, a color scale centered on 1 |
| `mock-radar.json` | radar, section 2 | radar chart, the rank line, the peer switcher |

How they are marked as mock: the id starts with `mock-`, `"mock": true`, the title starts with "MOCK:", the source is "MOCK SOURCE" at example.org, and the site shows a MOCK badge on each one.

Rules:

- Never copy them into `charts/`. The build stops if it finds a mock chart there, and the validator would also reject the example.org source.
- They appear only with `npm run dev:mock` and in the render test. `npm run build` (what Vercel runs) never includes them.
- To change them, edit `make_mocks.py` and run `npm run mocks` (from `app/`).
