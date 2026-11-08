"""T1.5: Senegal's trade agreements from DESTA v2.3, cross-referenced with the WTO RTA database.

Inputs:
  data/raw/desta/desta_list_of_treaties_02_03.csv        (latin-1)
  data/raw/desta/desta_list_of_treaties_02_03_dyads.csv  (latin-1)
  data/raw/desta/desta_indices_version_02_03.csv
  data/raw/desta/desta_version_02_03.csv                 (content coding, used only to derive the AfCFTA depth index)
  data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx
Outputs:
  data/clean/policy_agreements.csv            one row per DESTA entry that includes Senegal
  data/clean/policy_agreements_dyads_sen.csv  Senegal-partner pairs per agreement (for gravity PTA dummies)

Depth index: DESTA's published additive index (0-7) from the indices file. AfCFTA (988) has no published value, so it is
DERIVED here with DESTA's own rule (explanatory note on DESTA indices). The rule is validated first: it must reproduce
the published depth_index for every treaty in the indices file, or the script stops.

Usage: python3 -I scripts/t15_policy/clean_agreements.py <repo_root>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pycountry

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw/desta"
OUT = ROOT / "data/clean"
RET = "2026-11-07"
DESTA_URL = "https://www.designoftradeagreements.org/downloads/"
RTA_URL = "https://rtais.wto.org/UI/ExportAllRTAList.aspx"
SEN = 686

TYPEMEMB = {1: "bilateral", 2: "plurilateral", 3: "plurilateral and third country", 4: "region-region",
            5: "accession", 6: "accession via regional agreement", 7: "withdrawal"}
MAR = {1: "partial scope agreement", 2: "free trade agreement", 3: "customs union", 4: "services agreement",
       5: "framework agreement"}
COMP = ["full_fta", "standards", "investments", "services", "procurement", "competition", "iprs"]
IPR = ["ipr_nt", "ipr_mfn", "ipr_scope_substantial_dummy", "ipr_specific_enforcement_dummy", "ipr_specific_prov"]

# DESTA number -> WTO RTA ID (matched by name and dates, checked by hand on 2026-11-07)
DESTA_TO_RTA = {"367": 36, "688": 97, "988": 1086, "980": 896, "584": 368, "585": 369, "586": 370,
                "689": 366, "690": 367}

# Current status notes, each from a downloaded official or approved source (file in data/raw/)
STATUS = {
    "367": ("in force; Burkina Faso, Mali and Niger left on 29 Jan 2025 (not yet reflected in DESTA v2.3 or the WTO RTA "
            "signatory list); Guinea is missing from DESTA's ECOWAS member lists although WTO lists it as a party",
            "ECOWAS press statement 29 Jan 2025 (data/raw/ecowas/FINAL_Press-Statement-_-ECOWAS-_-Withdrawal-BURKINA_MALI_NIGER.pdf); "
            "WTO RTA export"),
    "366": ("superseded by the 1993 Revised Treaty", "BCEAO chronology (data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf)"),
    "688": ("in force; treaty in force 1 Aug 1994, customs union in force 1 Jan 2000; 8 members incl. Guinea-Bissau since 2 May 1997",
            "BCEAO chronology; WTO RTA export (RTA 97); BCEAO UMOA page 2026-11-07"),
    "988": ("in force since 30 May 2019; Senegal signed 21 Mar 2018, ratified 12 Mar 2019, deposited 2 Apr 2019; as of Sep 2026 "
            "Senegal's tariff schedule is adopted but not yet domesticated, so it is not yet trading under AfCFTA preferences",
            "AU status list 22 May 2026; AfCFTA Secretariat tariff-offer status Jul and Sep 2026; WTO RTA export (RTA 1086)"),
    "1110": ("2023 protocols (Investment, Competition Policy, IP Rights) adopted 19 Feb 2023; AU treaty pages show no entry into "
             "force date, while DESTA records 2023", "AU treaty pages (data/raw/african_union/)"),
    "1110a": ("consolidated AfCFTA including the 2023 protocols; see 988 and 1110", "DESTA v2.3"),
    "980": ("not in force; initialled 30 Jun 2014, WTO lists it as early announcement or under negotiation",
            "WTO RTA export (RTA 896)"),
    "584": ("inactive since 1 Jan 1981", "WTO RTA export (RTA 368)"),
    "585": ("inactive since 1 Mar 1986", "WTO RTA export (RTA 369)"),
    "586": ("inactive since 1 Sep 1991", "WTO RTA export (RTA 370)"),
    "689": ("inactive since 1 Jan 1971", "WTO RTA export (RTA 366)"),
    "690": ("inactive since 1 Apr 1976", "WTO RTA export (RTA 367)"),
    "780": ("historical; CEAO succeeded UDEAO (in force Jan 1974)", "BCEAO chronology"),
}


def iso3(n):
    n = int(n)
    special = {900: "XKX", 729: "SDN", 530: "ANT", 732: "ESH"}
    if n in special:
        return special[n]
    c = pycountry.countries.get(numeric=f"{n:03d}")
    return c.alpha_3 if c else f"N{n}"


def components(df):
    f = lambda c: pd.to_numeric(df[c], errors="coerce").fillna(0)
    return pd.DataFrame({
        "full_fta": f("mar_typedepth").isin([2, 3]).astype(int),
        "standards": ((f("sps_prov") == 1) | (f("tbt_prov") == 1)).astype(int),
        "investments": ((f("inv_chapter") == 1) | (f("inv_reference_service") == 1) | (f("inv_reference_bit") == 1)).astype(int),
        "services": (f("ser_specific") == 1).astype(int),
        "procurement": (f("proc_prov") == 2).astype(int),
        "competition": (f("comp_chap") == 1).astype(int),
        "iprs": (sum((f(c) >= 1).astype(int) for c in IPR) >= 1).astype(int)}, index=df.index)


def main():
    L = pd.read_csv(RAW / "desta_list_of_treaties_02_03.csv", low_memory=False, encoding="latin-1")
    I = pd.read_csv(RAW / "desta_indices_version_02_03.csv")
    V = pd.read_csv(RAW / "desta_version_02_03.csv", low_memory=False)
    for d in (L, I, V):
        d["number"] = d["number"].astype(str)

    # 1. validate the depth rule on every published value
    m = I.merge(V, on="number", how="left", suffixes=("", "_v"))
    rep = components(m).sum(axis=1)
    share = float(np.mean(rep.values == m["depth_index"].values))
    if share < 1.0:
        raise SystemExit(f"Depth rule does not replicate DESTA ({share:.4f}); not deriving AfCFTA depth")
    print(f"depth rule replicates DESTA's published depth_index for {len(m)} of {len(m)} treaties")

    # 2. entries that include Senegal
    cc = [f"c{i}" for i in range(1, 92)]
    nums = L[cc].apply(pd.to_numeric, errors="coerce")
    has_sen = nums.eq(SEN).any(axis=1)
    S = L[has_sen].copy()
    S["members_iso3"] = nums[has_sen].apply(lambda r: ";".join(iso3(x) for x in r.dropna()), axis=1)
    S["n_members"] = nums[has_sen].notna().sum(axis=1)
    S = S.merge(I[["number"] + COMP + ["depth_index", "depth_rasch", "enforce"]], on="number", how="left")
    S = S.merge(V[["number", "mar_typedepth"]], on="number", how="left")
    S["depth_index_source"] = np.where(S["depth_index"].notna(), "DESTA v2.3 published index", "")
    # derive AfCFTA base treaty
    for num in ["988"]:
        row = V[V["number"] == num]
        if len(row):
            c = components(row).iloc[0]
            idx = S["number"] == num
            for k in COMP:
                S.loc[idx, k] = c[k]
            S.loc[idx, "depth_index"] = int(c.sum())
            S.loc[idx, "depth_index_source"] = ("DERIVED by T1.5 from DESTA v2.3 content coding with DESTA's published rule "
                                                "(rule replicates all 692 published values); not an official DESTA value")
    S.loc[S["depth_index_source"] == "", "depth_index_source"] = "not coded in DESTA indices (accession, withdrawal or uncoded entry)"

    def scope(r):
        if pd.isna(r["depth_index"]):
            return ""
        parts = ["goods"]
        if r["services"] == 1:
            parts.append("services")
        if r["investments"] == 1:
            parts.append("investment")
        return " + ".join(parts) if len(parts) > 1 else "goods only"
    S["scope"] = S.apply(scope, axis=1)
    S["agreement_type"] = S["mar_typedepth"].map(MAR)
    S["membership_type"] = S["typememb"].map(TYPEMEMB)

    # 3. WTO RTA cross-reference
    R = pd.read_excel(ROOT / "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx", sheet_name="AllRTAs")
    R = R.set_index("RTA ID")
    for col in ["wto_rta_id", "wto_type", "wto_coverage", "wto_notification", "wto_status", "wto_signature_goods",
                "wto_in_force_goods", "wto_inactive_date"]:
        S[col] = ""
    for num, rid in DESTA_TO_RTA.items():
        if rid in R.index:
            r = R.loc[rid]
            idx = S["number"] == num
            S.loc[idx, "wto_rta_id"] = str(rid)
            S.loc[idx, "wto_type"] = r["Type"] if pd.notna(r["Type"]) else ""
            S.loc[idx, "wto_coverage"] = r["Coverage"] if pd.notna(r["Coverage"]) else ""
            S.loc[idx, "wto_notification"] = r["Notification"] if pd.notna(r["Notification"]) else ""
            S.loc[idx, "wto_status"] = r["Status"]
            S.loc[idx, "wto_signature_goods"] = "" if pd.isna(r["Date of Signature (G)"]) else str(r["Date of Signature (G)"])[:10]
            S.loc[idx, "wto_in_force_goods"] = "" if pd.isna(r["Date of Entry into Force (G)"]) else str(r["Date of Entry into Force (G)"])[:10]
            S.loc[idx, "wto_inactive_date"] = "" if pd.isna(r["Inactive Date"]) else str(r["Inactive Date"])[:10]
    S["status_note"] = S["number"].map(lambda n: STATUS.get(n, ("not verified beyond DESTA", ""))[0])
    S["status_source"] = S["number"].map(lambda n: STATUS.get(n, ("", "DESTA v2.3 only"))[1])
    S["source"] = "DESTA v2.3 (Sept 2025), Dur, Baccini and Elsig (2014); WTO RTA database export"
    S["source_url"] = DESTA_URL + " ; " + RTA_URL
    S["retrieved"] = RET
    cols = ["number", "base_treaty", "name", "entry_type", "membership_type", "year", "entryforceyear", "regioncon",
            "n_members", "members_iso3", "agreement_type", "scope", "depth_index", "depth_index_source"] + COMP + \
           ["depth_rasch", "enforce", "wto_listed", "wto_name", "wto_rta_id", "wto_type", "wto_coverage", "wto_notification",
            "wto_status", "wto_signature_goods", "wto_in_force_goods", "wto_inactive_date", "status_note", "status_source",
            "source", "source_url", "retrieved"]
    S = S[cols].rename(columns={"number": "desta_number", "year": "year_signed", "entryforceyear": "year_in_force_desta",
                                "name": "agreement"})
    S["year_signed"] = S["year_signed"].astype("Int64")
    S["year_in_force_desta"] = S["year_in_force_desta"].astype("Int64")
    S.to_csv(OUT / "policy_agreements.csv", index=False)
    print("policy_agreements.csv:", len(S), "entries,", (S.entry_type == "base_treaty").sum(), "base treaties")

    # 4. Senegal dyads
    D = pd.read_csv(RAW / "desta_list_of_treaties_02_03_dyads.csv", low_memory=False, encoding="latin-1",
                    usecols=["country1", "country2", "iso1", "iso2", "number", "base_treaty", "name", "entry_type",
                             "year", "entryforceyear", "typememb"])
    D = D[(D.iso1 == SEN) | (D.iso2 == SEN)].copy()
    D["partner_iso_num"] = np.where(D.iso1 == SEN, D.iso2, D.iso1)
    D["partner_name"] = np.where(D.iso1 == SEN, D.country2, D.country1)
    D["partner_iso3"] = D["partner_iso_num"].map(iso3)
    D["note"] = ""
    D.loc[D["name"].str.contains("ECOWAS", na=False) & D["partner_iso3"].isin(["MLI", "BFA", "NER"]), "note"] = \
        "partner left ECOWAS on 29 Jan 2025 (ECOWAS press statement); DESTA v2.3 does not record this"
    D["source"] = "DESTA v2.3 dyadic list"
    D["source_url"] = DESTA_URL
    D["retrieved"] = RET
    D = D[["partner_iso3", "partner_name", "number", "base_treaty", "name", "entry_type", "year", "entryforceyear",
           "typememb", "note", "source", "source_url", "retrieved"]].rename(
        columns={"number": "desta_number", "name": "agreement", "year": "year_signed", "entryforceyear": "year_in_force_desta"})
    D["year_in_force_desta"] = D["year_in_force_desta"].astype("Int64")
    D.sort_values(["partner_iso3", "year_signed"]).to_csv(OUT / "policy_agreements_dyads_sen.csv", index=False)
    print("policy_agreements_dyads_sen.csv:", len(D), "rows,", D.partner_iso3.nunique(), "partners")
    print("ECOWAS dyads include GIN?", ((D.partner_iso3 == "GIN") & D.agreement.str.contains("ECOWAS")).any())


if __name__ == "__main__":
    main()
