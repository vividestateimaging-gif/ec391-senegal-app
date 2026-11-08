# Run notes: Wave 1 in the cloud session (Nov 7 2026)

Wave 1 runs in a Claude cloud session instead of Claude Code on Cayden's Mac, because the data sites are reachable from here. Results are copied to Cayden's project folder afterward.

## Environment facts every agent needs
- **Repo root:** `/mnt/user-data/outputs/ec391-senegal-app`. Work only inside it (plus scratch in `/home/claude/scratch/<your task id>/`).
- **No git here.** Don't run git.
- **Python 3** with pandas, statsmodels, pyarrow, openpyxl, requests installed. Use `pip install --break-system-packages <pkg>` if you need more. Node and npm are available.
- **Machine:** 2 CPUs, 7 GB RAM, ~30 GB free disk. Stream big files. Never load all of BACI into memory at once.
- **Network:** most data sites work (World Bank API, CEPII, worldmrio.com). If a site is refused, say so in your report and move on. Don't try workarounds.
- **No API keys in this run.** UN Comtrade and WTO keys exist but are not available here. Use keyless routes (bulk files, public endpoints, downloadable tables). List anything that truly needs a key in your report.
- **Never sign in, register, enter credentials or accept terms anywhere.** If a download needs that, stop and report the exact link.
- Shell calls time out at 10 minutes. Split long jobs into steps.

## Shared-file rules (10 agents run at once)
- **Manifest:** do NOT edit `data/MANIFEST.csv`. Write your own `data/manifest/<task id>.csv` with the same header (`file,source,url,retrieved,rows,notes`). The merge step combines them.
- **AI-CHECKS:** do NOT edit `AI-CHECKS.md`. Write candidate entries to `reviews/ai-checks/<task id>.md` using the template in `AI-CHECKS.md`. Cayden reviews them before they go in.
- **Reports:** write your final report to `reviews/wave1/<task id>.md` and also return it as your final message.
- Raw downloads go in `data/raw/<source>/` (big bulk files stay out of git, see `.gitignore`). Clean files go in `data/clean/` with your task prefix where it helps avoid clashes.
- Write site text without em dashes or semicolons.

## Countries
- Focus SEN. Default peers CIV, GHA, MLI. Full peer set and blocs in `config/peers.json`. Regional aggregate SSF (World Bank Sub-Saharan Africa).
- Global ranks need all countries, so pull indicators for all economies (not aggregates) where cheap.
