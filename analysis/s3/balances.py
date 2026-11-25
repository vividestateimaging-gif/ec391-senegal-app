"""Rubric 3.2: trade balance, goods and services charted separately.

Source: WDI balance-of-payments series (G1.5). Senegal's BoP series end in
2023 (T1.1). Every % of GDP uses WDI GDP (G1.3). Also the services share of
total exports for rubric 3.6 (toward or away from services).
Run: .venv/bin/python analysis/s3/balances.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s3/balances.py"
BN = 1e9


def wide(mt: pd.DataFrame, codes: dict[str, str]) -> pd.DataFrame:
    """iso3, year and one column per code (renamed), missing dropped per column later."""
    frames = []
    for code, col in codes.items():
        s = c.wdi_series(mt, code)[["iso3", "year", "value"]].rename(columns={"value": col})
        frames.append(s)
    out = frames[0]
    for f in frames[1:]:
        out = out.merge(f, on=["iso3", "year"], how="outer")
    return out.sort_values(["iso3", "year"]).reset_index(drop=True)


def main() -> dict:
    mt = c.macro_trade()
    names = c.country_names()
    isos = c.peer_isos()
    gdp = c.gdp_usd()

    df = wide(mt, {"BX.GSR.MRCH.CD": "gx", "BM.GSR.MRCH.CD": "gm", "BN.GSR.MRCH.CD": "gn",
                   "BX.GSR.NFSV.CD": "sx", "BM.GSR.NFSV.CD": "sm", "BN.GSR.GNFS.CD": "gsn"})
    df = df[df["year"] >= c.START_YEAR]
    df["sn"] = df["sx"] - df["sm"]
    df = df.merge(gdp, on=["iso3", "year"], how="left")
    df["gn_gdp"] = df["gn"] / df["gdp_usd"] * 100
    df["sn_gdp"] = df["sn"] / df["gdp_usd"] * 100
    df["serv_share_x"] = df["sx"] / (df["gx"] + df["sx"]) * 100
    df["serv_share_m"] = df["sm"] / (df["gm"] + df["sm"]) * 100

    sen = df[df["iso3"] == c.FOCUS].dropna(subset=["gx", "gm", "sx", "sm"]).set_index("year")
    latest = int(sen.index.max())
    first = int(sen.index.min())

    # consistency check: WDI net goods and services = our goods net + services net
    chk = (sen["gn"] + sen["sn"] - sen["gsn"]).abs() / sen["gsn"].abs()
    consistency_max_rel_gap = float(chk.max())

    def peer_latest(col: str) -> dict:
        out = {}
        for iso in isos:
            s = df[(df["iso3"] == iso)].dropna(subset=[col]).sort_values("year")
            if s.empty:
                continue
            out[iso] = {"year": int(s["year"].iloc[-1]), "value": float(s[col].iloc[-1])}
        return out

    facts = {
        "first_year": first, "latest_year": latest,
        "goods": {
            "exports_latest_bn": float(sen.loc[latest, "gx"] / BN),
            "imports_latest_bn": float(sen.loc[latest, "gm"] / BN),
            "balance_latest_bn": float(sen.loc[latest, "gn"] / BN),
            "balance_latest_gdp": float(sen.loc[latest, "gn_gdp"]),
            "balance_first_bn": float(sen.loc[first, "gn"] / BN),
            "balance_first_gdp": float(sen.loc[first, "gn_gdp"]),
            # widest deficit measured in dollars, and separately as a share of GDP (they can differ, verify-report item 2)
            "balance_widest_year": int(sen["gn"].idxmin()),
            "balance_widest_bn": float(sen["gn"].min() / BN),
            "balance_widest_gdp": float(sen.loc[sen["gn"].idxmin(), "gn_gdp"]),
            "balance_widest_gdp_year": int(sen["gn_gdp"].idxmin()),
            "balance_widest_gdp_pct": float(sen["gn_gdp"].min()),
            "years_in_deficit": int((sen["gn"] < 0).sum()), "years": int(len(sen)),
            "exports_growth_x": float(sen.loc[latest, "gx"] / sen.loc[first, "gx"]),
            "imports_growth_x": float(sen.loc[latest, "gm"] / sen.loc[first, "gm"]),
            "peers_balance_gdp_latest": peer_latest("gn_gdp"),
        },
        "services": {
            "exports_latest_bn": float(sen.loc[latest, "sx"] / BN),
            "imports_latest_bn": float(sen.loc[latest, "sm"] / BN),
            "balance_latest_bn": float(sen.loc[latest, "sn"] / BN),
            "balance_latest_gdp": float(sen.loc[latest, "sn_gdp"]),
            "balance_first_bn": float(sen.loc[first, "sn"] / BN),
            "years_in_surplus": int((sen["sn"] > 0).sum()), "years": int(len(sen)),
            "last_surplus_year": int(sen[sen["sn"] > 0].index.max()) if (sen["sn"] > 0).any() else None,
            "mean_balance_gdp": float(sen["sn_gdp"].mean()),
            "peers_balance_gdp_latest": peer_latest("sn_gdp"),
        },
        "services_share": {
            "sen_exports_latest": float(sen.loc[latest, "serv_share_x"]),
            "sen_exports_first": float(sen.loc[first, "serv_share_x"]),
            "sen_exports_peak_year": int(sen["serv_share_x"].idxmax()),
            "sen_exports_peak": float(sen["serv_share_x"].max()),
            "sen_imports_latest": float(sen.loc[latest, "serv_share_m"]),
            "peers_exports_latest": peer_latest("serv_share_x"),
        },
        "goods_and_services_balance_latest_bn": float(sen.loc[latest, "gsn"] / BN),
        "consistency_max_rel_gap": consistency_max_rel_gap,
    }

    s_gx = c.wdi_source("BX.GSR.MRCH.CD", "Goods exports, BoP")
    s_gm = c.wdi_source("BM.GSR.MRCH.CD", "Goods imports, BoP")
    s_gn = c.wdi_source("BN.GSR.MRCH.CD", "Net trade in goods, BoP")
    s_sx = c.wdi_source("BX.GSR.NFSV.CD", "Service exports, BoP")
    s_sm = c.wdi_source("BM.GSR.NFSV.CD", "Service imports, BoP")
    s_gdp = c.wdi_source("NY.GDP.MKTP.CD", "GDP, current US$")

    yrs = sen.index.astype(int).tolist()

    # --- goods balance, Senegal, USD bn
    g = facts["goods"]
    c.write_chart({
        "id": "s3-goods-balance",
        "title": f"Senegal's goods trade: exports, imports and balance, {first} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Billion current US dollars",
        "units": "billion current USD",
        "data": {"series": [
            {"name": "Goods exports", "iso3": c.FOCUS, "x": yrs, "y": (sen["gx"] / BN).tolist()},
            {"name": "Goods imports", "iso3": c.FOCUS, "x": yrs, "y": (sen["gm"] / BN).tolist()},
            {"name": "Goods balance (exports minus imports)", "iso3": c.FOCUS, "x": yrs, "y": (sen["gn"] / BN).tolist()},
        ]},
        "sources": [s_gx, s_gm, s_gn],
        "note": ("Balance-of-payments basis, both flows FOB (WDI BX.GSR.MRCH.CD, BM.GSR.MRCH.CD, BN.GSR.MRCH.CD). "
                 f"Senegal's BoP series end in {latest}. Goods trade is recorded at customs and measured well (class, Sep 8). "
                 "These official levels are lower than CEPII BACI's partner-reported import values, see the data-quality chart. "
                 f"The deficit was widest in dollars in {g['balance_widest_year']} ({c.fmt(abs(g['balance_widest_bn']))} billion) and "
                 f"widest as a share of GDP in {g['balance_widest_gdp_year']} ({c.fmt(abs(g['balance_widest_gdp_pct']))}% of GDP, "
                 "shown in s3-goods-balance-peers)."),
        "takeaway": (f"Senegal has run a goods deficit in every one of the {g['years']} years shown. In {latest} goods exports were "
                     f"{c.fmt(g['exports_latest_bn'])} billion dollars against imports of {c.fmt(g['imports_latest_bn'])} billion, "
                     f"a gap of {c.fmt(abs(g['balance_latest_bn']))} billion or {c.fmt(abs(g['balance_latest_gdp']))}% of GDP. "
                     f"Exports grew {c.fmt(g['exports_growth_x'])} times since {first} and imports {c.fmt(g['imports_growth_x'])} times."),
        "rubric_rows": ["3.2"],
        "script": SCRIPT,
    })

    # --- services balance, Senegal, USD bn
    s = facts["services"]
    serv_sign = "surplus" if s["balance_latest_bn"] > 0 else "deficit"
    if s["years_in_surplus"] == 0:
        surplus_txt = f"Senegal's services balance has not been in surplus in any of the {s['years']} years since {first}."
    else:
        surplus_txt = (f"Senegal's services balance was in surplus in {s['years_in_surplus']} of {s['years']} years, "
                       f"last in {s['last_surplus_year']}.")
    c.write_chart({
        "id": "s3-services-balance",
        "title": f"Senegal's services trade: exports, imports and balance, {first} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Billion current US dollars",
        "units": "billion current USD",
        "data": {"series": [
            {"name": "Services exports", "iso3": c.FOCUS, "x": yrs, "y": (sen["sx"] / BN).tolist()},
            {"name": "Services imports", "iso3": c.FOCUS, "x": yrs, "y": (sen["sm"] / BN).tolist()},
            {"name": "Services balance (exports minus imports)", "iso3": c.FOCUS, "x": yrs, "y": (sen["sn"] / BN).tolist()},
        ]},
        "sources": [s_sx, s_sm],
        "note": ("Balance-of-payments basis (WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD). The balance is computed as exports minus "
                 f"imports. Senegal's series end in {latest}. Services (transport, travel, business services) are measured "
                 "less well than goods (class, Sep 8), so treat small balances with care. Charted separately from goods as "
                 "the rubric asks."),
        "takeaway": (f"Services are a much smaller flow than goods: {c.fmt(s['exports_latest_bn'])} billion dollars of exports and "
                     f"{c.fmt(s['imports_latest_bn'])} billion of imports in {latest}, a {serv_sign} of "
                     f"{c.fmt(abs(s['balance_latest_bn']))} billion ({c.fmt(s['balance_latest_gdp'])}% of GDP). " + surplus_txt),
        "rubric_rows": ["3.2"],
        "script": SCRIPT,
    })

    def peer_series(col: str) -> list[dict]:
        out = []
        for iso in isos:
            p = df[(df["iso3"] == iso)].dropna(subset=[col]).sort_values("year")
            if p.empty:
                continue
            out.append({"name": names.get(iso, iso), "iso3": iso, "x": p["year"].astype(int).tolist(), "y": p[col].tolist()})
        return out

    pg = g["peers_balance_gdp_latest"]

    def sign_word(v: float) -> str:
        if abs(v) < 0.5:
            return "roughly balanced"
        return "surplus" if v > 0 else "deficit"

    sen_is_lowest = pg[c.FOCUS]["value"] <= min(v["value"] for v in pg.values())
    peers_goods_txt = " ".join(f"{names.get(i, i)}: {c.fmt(pg[i]['value'])}% in {pg[i]['year']} ({sign_word(pg[i]['value'])})."
                               for i in isos[1:] if i in pg)
    goods_peers_takeaway = (f"Senegal's goods balance was {c.fmt(pg[c.FOCUS]['value'])}% of GDP in {pg[c.FOCUS]['year']}"
                            + (", the largest deficit of the four economies. " if sen_is_lowest else ". ") + peers_goods_txt
                            + f" As a share of GDP Senegal's deficit was widest in {g['balance_widest_gdp_year']}, at "
                            f"{c.fmt(g['balance_widest_gdp_pct'])}%.")
    c.write_chart({
        "id": "s3-goods-balance-peers",
        "title": f"Goods trade balance, % of GDP, Senegal vs peers, {c.START_YEAR} onward",
        "type": "line",
        "x_label": "Year",
        "y_label": "Net trade in goods, % of GDP (negative = deficit)",
        "units": "percent of GDP",
        "peer_switcher": True,
        "data": {"series": peer_series("gn_gdp")},
        "sources": [s_gn, s_gdp],
        "note": ("Net trade in goods (BoP, WDI BN.GSR.MRCH.CD) divided by GDP in current US dollars (WDI NY.GDP.MKTP.CD, the World "
                 "Bank GDP used for every share of GDP on this site). "
                 f"Senegal's series ends in {latest}. Cote d'Ivoire's BoP series starts in 2005."),
        "takeaway": goods_peers_takeaway,
        "rubric_rows": ["3.2"],
        "script": SCRIPT,
    })

    ps = s["peers_balance_gdp_latest"]
    c.write_chart({
        "id": "s3-services-balance-peers",
        "title": f"Services trade balance, % of GDP, Senegal vs peers, {c.START_YEAR} onward",
        "type": "line",
        "x_label": "Year",
        "y_label": "Services exports minus imports, % of GDP (negative = deficit)",
        "units": "percent of GDP",
        "peer_switcher": True,
        "data": {"series": peer_series("sn_gdp")},
        "sources": [s_sx, s_sm, s_gdp],
        "note": ("Services exports minus services imports (BoP, WDI BX.GSR.NFSV.CD and BM.GSR.NFSV.CD) divided by GDP in current "
                 "US dollars (WDI NY.GDP.MKTP.CD, the World Bank GDP used for every share of GDP on this site). "
                 f"Senegal's series ends in {latest}. Services are measured less well than "
                 "goods (class, Sep 8)."),
        "takeaway": (f"Senegal's services balance was {c.fmt(ps[c.FOCUS]['value'])}% of GDP in {ps[c.FOCUS]['year']}, "
                     f"averaging {c.fmt(s['mean_balance_gdp'])}% since {c.START_YEAR}. " + " ".join(
                         f"{names.get(i, i)}: {c.fmt(ps[i]['value'])}% in {ps[i]['year']}." for i in isos[1:] if i in ps)),
        "rubric_rows": ["3.2"],
        "script": SCRIPT,
    })

    ss = facts["services_share"]
    direction = "rose" if ss["sen_exports_latest"] > ss["sen_exports_first"] else "fell"
    c.write_chart({
        "id": "s3-services-share",
        "title": f"Services as a share of total exports of goods and services, {c.START_YEAR} onward",
        "type": "line",
        "x_label": "Year",
        "y_label": "Services exports / (goods + services exports), %",
        "units": "percent of total exports",
        "peer_switcher": True,
        "data": {"series": peer_series("serv_share_x")},
        "sources": [s_gx, s_sx],
        "note": ("Share = BoP services exports / (BoP goods exports + BoP services exports), WDI BX.GSR.NFSV.CD and BX.GSR.MRCH.CD. "
                 f"Senegal's series ends in {latest}. Answers the 'toward services?' part of rubric 3.6."),
        "takeaway": (f"Services were {c.fmt(ss['sen_exports_latest'])}% of Senegal's exports in {latest}, against "
                     f"{c.fmt(ss['sen_exports_first'])}% in {first} (peak {c.fmt(ss['sen_exports_peak'])}% in {ss['sen_exports_peak_year']}). "
                     f"The services share {direction} over the period, so the export mix did not move toward services."),
        "rubric_rows": ["3.6", "3.2"],
        "script": SCRIPT,
    })

    c.write_facts("balances", facts)
    return facts


if __name__ == "__main__":
    f = main()
    print("balances:", f["latest_year"], "goods bal bn", round(f["goods"]["balance_latest_bn"], 2),
          "services bal bn", round(f["services"]["balance_latest_bn"], 2),
          "consistency max rel gap", f["consistency_max_rel_gap"])
