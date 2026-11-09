"""D-ANSD: download the ANSD BMSCE monthly bulletins (Jan 2023 to Sep 2026)
plus three small companion files from the same listing page.

Usage (from the project folder):
    .venv/bin/python -I scripts/D-ANSD/download_bmsce.py data/raw/ansd scripts/D-ANSD/download_log.csv

Plain requests with default headers (no browser-like headers, no sign-in).
Files already on disk are skipped, so the script can be re-run to resume.
The URL list comes from the listing pages saved in data/raw/ansd/pages/
(https://www.ansd.sn/Indicateur/bulletin-mensuel-des-statistiques-du-commerce-exterieur, pages 1 to 4).
"""
import csv
import datetime as dt
import hashlib
import os
import sys
import time

import requests

BASE = "https://www.ansd.sn/sites/default/files/"

# month -> (path under BASE, listing page where the link sits)
BULLETINS = {
    "2023_01": ("2023-03/BMSCE%20JANVIER%202023%20BEE_1.pdf", 4),
    "2023_02": ("2023-04/BMSCE%20FEVRIER%202023%20BEE.pdf", 4),
    "2023_03": ("2023-05/BMSCE%20MARS%202023%20BEE%20VF.pdf", 4),
    "2023_04": ("2023-06/BMSCE%20AVRIL%202023%20BEE%20vf_0.pdf", 3),
    "2023_05": ("2023-07/BMSCE%20MAI%202023.pdf", 3),
    "2023_06": ("2023-08/BMSCE_06_2023.pdf", 3),
    "2023_07": ("2023-09/BMSCE_07_23_VF.pdf", 3),
    "2023_08": ("2023-10/BMSCE_08_23_VF.pdf", 3),
    "2023_09": ("2023-11/BMSCE_09_23.pdf", 3),
    "2023_10": ("2023-12/BMSCE_OCT_2023.pdf", 3),
    "2023_11": ("2024-01/BMSCE_NOV_2023.pdf", 3),
    "2023_12": ("2024-02/BMSCE_DEC_2023.pdf", 3),
    "2024_01": ("2024-03/BMSCE_JANV_2024.pdf", 3),
    "2024_02": ("2024-04/BMSCE_FEV_2024.pdf", 3),
    "2024_03": ("2024-05/BMSCE_MARS_2024%20%284%29.pdf", 3),
    "2024_04": ("2024-07/BMSCE_AVRIL_2024.pdf", 2),
    "2024_05": ("2024-07/BMSCE_MAI_2024.pdf", 3),
    "2024_06": ("2025-01/BMSCE_JUIN_2024maj.pdf", 2),
    "2024_07": ("2025-01/BMSCE_JUILLET_2024maj.pdf", 2),
    "2024_08": ("2025-01/BMSCE_AOUT_2024maj.pdf", 2),
    "2024_09": ("2025-01/BMSCE_SEPT_2024maj.pdf", 2),
    "2024_10": ("2025-01/BMSCE_OCT_2024maj.pdf", 2),
    "2024_11": ("2025-01/BMSCE_NOV_2024.pdf", 2),
    "2024_12": ("2025-01/BMSCE_DEC_2024.pdf", 2),
    "2025_01": ("2025-03/BMSCE_25_01.pdf", 2),
    "2025_02": ("2025-03/BMSCE_FEV_25.pdf", 2),
    "2025_03": ("2025-05/BMSCE_MARS_2025.pdf", 2),
    "2025_04": ("2025-06/BMSCE_25_AVRIL_BEE_DSC_DSECN.pdf", 2),
    "2025_05": ("2025-07/BMSCE_25_MAI_BEE_DSC.pdf", 2),
    "2025_06": ("2025-08/BMSCE_25_06_BEE.pdf", 2),
    "2025_07": ("2025-09/BMSCE_JUILLET_2025.pdf", 2),
    "2025_08": ("2025-10/BMSCE_AOUT_2025Correction.pdf", 1),
    "2025_09": ("2025-11/BMSCE_SEPT_2025.pdf", 1),
    "2025_10": ("2026-06/BMSCE_Oct_2025.pdf", 1),
    "2025_11": ("2026-06/BMSCE_Nov_2025.pdf", 1),
    "2025_12": ("2026-06/BMSCE_Dec_2025.pdf", 1),
    "2026_01": ("2026-06/BMSCE_JANV_2026.pdf", 1),
    "2026_02": ("2026-04/BMSCE_FEV_2026_V01.pdf", 1),
    "2026_03": ("2026-05/BMSCE_MARS_2026.pdf", 1),
    "2026_04": ("2026-06/BMSCE_AVRIL_2026.pdf", 1),
    "2026_05": ("2026-07/BMSCE_MAI_2026.pdf", 1),
    "2026_06": ("2026-08/BMSCE_JUIN_2026.pdf", 1),
    "2026_07": ("2026-09/BMSCE_JUILLET_2026.pdf", 1),
    "2026_08": ("2026-10/BMSCE_AOUT_2026.pdf", 1),
    "2026_09": ("2026-11/BMSCE_SEPT_2026.pdf", 1),
}

# companion files listed on the same page (local name -> (path, listing page))
EXTRAS = {
    "ansd_partners_imports_exports_2010-01_2026-02.xlsx": (
        "2026-04/imports_exports_janv2010-fevr2026_MAJ.xlsx", 1),
    "ansd_exports_products_value_volume_2010-01_2024-02.xlsx": (
        "2024-04/Exportations%20des%20produits%20%28valeur%20et%20volume%29%2C%20janv2010%20-%20fevr2024.xlsx", 3),
    "ansd_methodo_bmsce.docx": ("2022-12/methodo_BMSCE.docx", 4),
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(out_dir, log_path):
    os.makedirs(out_dir, exist_ok=True)
    jobs = [("bmsce_%s.pdf" % m, p, pg, m) for m, (p, pg) in BULLETINS.items()]
    jobs += [(name, p, pg, "") for name, (p, pg) in EXTRAS.items()]
    rows = []
    for name, path, page, month in jobs:
        url = BASE + path
        dest = os.path.join(out_dir, name)
        status, ctype, note = "", "", ""
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            note = "already on disk, skipped"
        else:
            try:
                r = requests.get(url, timeout=180)
                status, ctype = r.status_code, r.headers.get("Content-Type", "")
                if r.status_code == 200 and len(r.content) > 1000:
                    with open(dest, "wb") as f:
                        f.write(r.content)
                    note = "downloaded"
                else:
                    note = "not saved (status %s, %d bytes)" % (r.status_code, len(r.content))
            except requests.RequestException as e:
                note = "error: %s" % e
            time.sleep(1.5)
        size = os.path.getsize(dest) if os.path.exists(dest) else 0
        digest = sha256(dest) if size else ""
        with open(dest, "rb") if size else open(os.devnull, "rb") as f:
            magic = f.read(5)
        rows.append({
            "file": dest, "month": month, "url": url, "listing_page": page,
            "http_status": status, "content_type": ctype, "bytes": size,
            "sha256": digest, "magic": magic.decode("latin-1"),
            "retrieved": dt.date.today().isoformat(), "note": note,
        })
        print(name, status, size, note, flush=True)
    with open(log_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    bad = [r for r in rows if not r["bytes"]]
    print("done: %d files, %d missing" % (len(rows), len(bad)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
