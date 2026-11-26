"""Build data/clean/hs_names.csv: HS 2002 codes with their official names (fix F-20261126-4).

This is a clean step, not an analysis step: it reads two raw files that are already in data/MANIFEST.csv
and writes one tidy lookup. It lives in analysis/s3/ because the fix task that added it may edit only this
folder, data/clean/ and the manifest. analysis/s3/run_all.py does not call it: the analysis scripts read
only data/clean/.

Inputs (both approved sources, manifest rows for T1.2):
  data/raw/comtrade/T1.2_comtrade_reference_H2.json   UN Comtrade HS 2002 classification reference: chapter,
                                                       heading and subheading names. The heading names are the
                                                       official HS 2002 texts. Subheading texts are indented
                                                       fragments ("- Other", "-- Durum wheat").
  data/raw/baci/product_codes_HS02_V202601.csv         CEPII BACI's HS 2002 six-digit code list, whose
                                                       descriptions are self-contained ("Cereals: durum wheat").

Output columns:
  code            2, 4 or 6 digits (HS 2002)
  level           2 (chapter), 4 (heading) or 6 (subheading)
  parent          the chapter of a heading, the heading of a subheading, "" for a chapter
  name            the UN Comtrade text without its "code - " prefix, the "- " / "-- " indent marks and the
                  trailing period; "" for the few BACI six-digit codes that UN Comtrade does not list (BACI
                  merges some subheadings, for example 271000)
  name_raw        the UN Comtrade text exactly as published
  name_cepii_baci the CEPII BACI description (six-digit codes only), "" otherwise
  in_comtrade_h2  1 if the code is in the UN Comtrade list
  in_baci_hs02    1 if the code is in the BACI list

Run: .venv/bin/python analysis/s3/build_hs_names.py
Deterministic: rows sorted by code, so the file is byte-identical across runs.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
H2_PATH = ROOT / "data" / "raw" / "comtrade" / "T1.2_comtrade_reference_H2.json"
BACI_CODES_PATH = ROOT / "data" / "raw" / "baci" / "product_codes_HS02_V202601.csv"
OUT_PATH = ROOT / "data" / "clean" / "hs_names.csv"

PREFIX = re.compile(r"^\s*(\d{2}|\d{4}|\d{6})\s*-\s*")  # "2710 - " at the start of every text
INDENT = re.compile(r"^(?:-\s*)+")  # "- " or "-- " marks on subheading texts


def clean_name(text: str) -> str:
    t = PREFIX.sub("", text.strip())
    t = INDENT.sub("", t).strip()
    t = re.sub(r"\s+", " ", t)
    return t.rstrip(".").strip()


def main() -> pathlib.Path:
    with open(H2_PATH, encoding="utf-8") as fh:
        ref = json.load(fh)["results"]
    rows = []
    for r in ref:
        code = str(r["id"])
        if not code.isdigit() or len(code) not in (2, 4, 6):
            continue  # "TOTAL"
        parent = str(r.get("parent", ""))
        rows.append({"code": code, "level": len(code), "parent": "" if parent in ("#", "TOTAL") else parent,
                     "name": clean_name(r["text"]), "name_raw": r["text"], "in_comtrade_h2": 1})
    h2 = pd.DataFrame(rows)
    assert h2["code"].is_unique, "duplicate codes in the UN Comtrade list"

    baci = pd.read_csv(BACI_CODES_PATH, dtype=str)
    baci = baci.rename(columns={"code": "code", "description": "name_cepii_baci"})
    baci["code"] = baci["code"].str.zfill(6)
    baci["in_baci_hs02"] = 1
    assert baci["code"].is_unique, "duplicate codes in the BACI list"

    out = h2.merge(baci, on="code", how="outer")
    out["level"] = out["level"].fillna(6).astype(int)
    out["parent"] = out["parent"].fillna("")
    only_baci = out["in_comtrade_h2"].isna()
    out.loc[only_baci, "parent"] = out.loc[only_baci, "code"].str[:4]
    for col in ("name", "name_raw", "name_cepii_baci"):
        out[col] = out[col].fillna("")
    out["in_comtrade_h2"] = out["in_comtrade_h2"].fillna(0).astype(int)
    out["in_baci_hs02"] = out["in_baci_hs02"].fillna(0).astype(int)
    out = out[["code", "level", "parent", "name", "name_raw", "name_cepii_baci", "in_comtrade_h2", "in_baci_hs02"]]
    out = out.sort_values("code").reset_index(drop=True)

    # every heading that a BACI six-digit code rolls up to must have an official name
    headings = set(out.loc[out["level"] == 4, "code"])
    baci_parents = set(out.loc[out["in_baci_hs02"] == 1, "code"].str[:4])
    missing = sorted(baci_parents - headings)
    assert not missing, f"BACI six-digit codes whose heading is not in the UN Comtrade list: {missing}"
    assert (out.loc[out["level"] == 4, "name"] != "").all(), "a heading without a name"

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT_PATH, index=False, lineterminator="\n")
    sha = hashlib.sha256(OUT_PATH.read_bytes()).hexdigest()
    counts = out["level"].value_counts().to_dict()
    print(f"wrote {OUT_PATH.relative_to(ROOT)}: {len(out)} rows "
          f"({counts.get(2, 0)} chapters, {counts.get(4, 0)} headings, {counts.get(6, 0)} subheadings), "
          f"{int(only_baci.sum())} six-digit codes only in BACI, "
          f"{int((out['in_baci_hs02'] == 0).sum() - (out['level'] != 6).sum())} six-digit codes only in UN Comtrade")
    print("sha256", sha)
    return OUT_PATH


if __name__ == "__main__":
    main()
