"""Oil arrival in the annual trade data: s9-export-mix (BACI 2019-2024 plus Senegal's own 2025 report) and
s9-oil-destinations (BACI 2024 crude by destination, with fish destinations as the gravity contrast).
Writes analysis/s9/facts/oil_arrival.json.
Run: .venv/bin/python analysis/s9/oil_arrival.py
"""
from __future__ import annotations

import re
import sys
import pathlib

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/oil_arrival.py"

# BCEAO's sentence on 2024 crude destinations names the buyers in French. Mapped to ISO3 so the display names come from the
# same list as the BACI bars (common.names()). The order is the order BCEAO lists them, checked below.
BCEAO_FR = {"Chine": "CHN", "Italie": "ITA", "Pays-Bas": "NLD", "Espagne": "ESP"}
SHARE_IN_QUOTE = re.compile(r"(Chine|Italie|Pays-Bas|Espagne)\D*?(\d{1,2},\d)%")


def bceao_volume_shares() -> tuple[list[tuple[str, float]], str]:
    """BCEAO's 2024 crude export shares by volume, in BCEAO's order, parsed from the quote that timeline_facts.py checked
    against the saved report (event crude_2024_volume_shares, printed p.13). Nothing is typed here: the quote gives the
    figures, they must fall in descending order, and China's must equal T1.5's row crude_exports_2024_china_share
    (fix round 2, claims-report caveat 5)."""
    q = c.timeline_field("crude_2024_volume_shares", "quote")
    found = SHARE_IN_QUOTE.findall(q)
    if [n for n, _ in found] != list(BCEAO_FR):
        raise ValueError(f"the BCEAO quote names {found}, expected {list(BCEAO_FR)} in that order")
    shares = [(BCEAO_FR[n], float(v.replace(",", "."))) for n, v in found]
    if any(a[1] < b[1] for a, b in zip(shares, shares[1:])):
        raise ValueError(f"BCEAO's volume shares are not in descending order: {shares}")
    china = float(c.case_fact("crude_exports_2024_china_share")["value"])
    if shares[0][1] != china:
        raise ValueError(f"China's volume share differs between the quote ({shares[0][1]}) and policy_case_facts.csv ({china})")
    return shares, q
BACI_YEARS = list(range(2019, 2025))
CT_YEAR = 2025
G_CRUDE, G_GAS, G_REF, G_OTHF, G_FISH, G_GOLD, G_REST = (
    "Crude oil (HS 2709)", "Petroleum gas (HS 2711)", "Refined petroleum products (HS 2710)",
    "Other fuels (rest of HS 27)", "Fish (HS 03)", "Gold and precious metals (HS 71)", "Everything else")
ORDER = [G_CRUDE, G_GAS, G_REF, G_OTHF, G_FISH, G_GOLD, G_REST]


def group_of(hs2: str, hs4: str) -> str:
    if hs4 == "2709":
        return G_CRUDE
    if hs4 == "2710":
        return G_REF
    if hs4 == "2711":
        return G_GAS
    if hs2 == "27":
        return G_OTHF
    if hs2 == "03":
        return G_FISH
    if hs2 == "71":
        return G_GOLD
    return G_REST


def baci_exports() -> pd.DataFrame:
    d = pd.read_parquet(c.CLEAN / "trade_sen_hs6.parquet",
                        columns=["year", "flow", "partner_iso3", "partner_name", "hs2", "hs4", "hs6", "value_kusd"])
    d = d[(d["flow"] == "export") & (d["year"] >= BACI_YEARS[0])].copy()
    d["group"] = [group_of(a, b) for a, b in zip(d["hs2"], d["hs4"])]
    return d


def baci_mix(d: pd.DataFrame) -> pd.DataFrame:
    """Billion US dollars by year x group."""
    g = d.groupby(["year", "group"])["value_kusd"].sum().unstack("group").reindex(columns=ORDER).fillna(0.0)
    return g / 1e6


def comtrade_rows() -> pd.DataFrame:
    ct = c.load("trade_sen_comtrade_preview.csv", dtype={"cmd_code": str})
    ct = ct[(ct["flow"] == "export") & (ct["partner"] == "World")]
    return ct


def comtrade_mix(ct: pd.DataFrame, year: int) -> dict:
    d = ct[ct["year"] == year].set_index("cmd_code")["value_usd"]
    total = float(d["TOTAL"])
    crude, ref, gas = float(d["2709"]), float(d["2710"]), float(d["2711"])
    out = {G_CRUDE: crude, G_REF: ref, G_GAS: gas}
    if "27" in d.index:
        out[G_OTHF] = float(d["27"]) - crude - ref - gas
        out[G_FISH] = float(d["03"])
        out[G_GOLD] = float(d["71"])
        out[G_REST] = total - float(d["27"]) - float(d["03"]) - float(d["71"])
    out["total"] = total
    return {k: v / 1e9 for k, v in out.items()}


def main() -> None:
    d = baci_exports()
    mix = baci_mix(d)
    totals = mix.sum(axis=1)
    ct = comtrade_rows()
    ct25 = comtrade_mix(ct, CT_YEAR)
    ct24 = comtrade_mix(ct, 2024)
    ct23 = comtrade_mix(ct, 2023)

    x = [str(y) for y in BACI_YEARS] + [f"{CT_YEAR} (Senegal's report)"]
    series = []
    for g in ORDER:
        ys = [float(mix.loc[y, g]) for y in BACI_YEARS] + [float(ct25[g])]
        series.append({"name": g, "iso3": c.FOCUS, "x": x, "y": ys})

    def share(num: float, den: float) -> float:
        return num / den * 100

    baci_shares = {}
    for y in BACI_YEARS:
        t = float(totals[y])
        baci_shares[y] = {"total_bn": t,
                          "crude_pct": share(float(mix.loc[y, G_CRUDE]), t),
                          "crude_gas_pct": share(float(mix.loc[y, G_CRUDE] + mix.loc[y, G_GAS]), t),
                          "fuel_pct": share(float(mix.loc[y, [G_CRUDE, G_GAS, G_REF, G_OTHF]].sum()), t),
                          "fish_pct": share(float(mix.loc[y, G_FISH]), t),
                          "gold_pct": share(float(mix.loc[y, G_GOLD]), t),
                          "nonoil_bn": t - float(mix.loc[y, [G_CRUDE, G_GAS, G_REF]].sum()),
                          "fish_bn": float(mix.loc[y, G_FISH]), "gold_bn": float(mix.loc[y, G_GOLD]),
                          "crude_bn": float(mix.loc[y, G_CRUDE]), "refined_bn": float(mix.loc[y, G_REF])}
    ct_shares = {}
    for y, m in ((2023, ct23), (2024, ct24), (CT_YEAR, ct25)):
        t = m["total"]
        ct_shares[y] = {"total_bn": t, "crude_bn": m[G_CRUDE], "gas_bn": m[G_GAS], "refined_bn": m[G_REF],
                        "crude_pct": share(m[G_CRUDE], t),
                        "crude_gas_pct": share(m[G_CRUDE] + m[G_GAS], t),
                        "fuel3_pct": share(m[G_CRUDE] + m[G_GAS] + m[G_REF], t),
                        "nonoil_bn": t - m[G_CRUDE] - m[G_GAS] - m[G_REF]}
        if G_FISH in m:
            ct_shares[y].update({"fish_bn": m[G_FISH], "gold_bn": m[G_GOLD], "fish_pct": share(m[G_FISH], t),
                                 "gold_pct": share(m[G_GOLD], t), "fuel_pct": share(m[G_CRUDE] + m[G_GAS] + m[G_REF] + m[G_OTHF], t)})

    # HS 2711 before LNG: its largest 6-digit line in BACI, named from BACI's own product list (raw file in the manifest)
    g27 = d[d["hs4"] == "2711"].assign(hs6=lambda x: x["hs6"].astype(str).str.zfill(6))
    by6 = g27.groupby(["year", "hs6"])["value_kusd"].sum().unstack("hs6").fillna(0.0)
    gas6 = str(by6.sum().idxmax())
    assert gas6 not in ("271111", "271121"), "the HS 2711 line is natural gas, rewrite the gas sentence in the note"
    pc = pd.read_csv(c.ROOT / "data" / "raw" / "baci" / "product_codes_HS02_V202601.csv", dtype=str, keep_default_na=False)
    gas6_info = {"code": gas6, "description": str(pc.set_index("code").loc[gas6, "description"]),
                 "min_share_pct": float((by6[gas6] / by6.sum(axis=1) * 100).min()),
                 "years": [int(by6.index.min()), int(by6.index.max())]}

    f = c.fmt
    pre, oil, full = c.PRE_OIL_YEAR, c.OIL_YEAR, CT_YEAR
    note = (f"Stacked bars are Senegal's goods exports by product group in billion current US dollars. {BACI_YEARS[0]} to "
            f"{BACI_YEARS[-1]} come from CEPII BACI (HS 2002, partner-reconciled, FOB). The {full} bar is Senegal's own "
            f"customs report to UN Comtrade (HS 2022, FOB, keyless public preview), which BACI will only reconcile in 2027, "
            f"so it is labeled as Senegal's own report. The two sources differ for the same year: for {oil}, BACI gives total "
            f"exports of {f(baci_shares[oil]['total_bn'], 2)} billion and crude of {f(baci_shares[oil]['crude_bn'], 2)} billion, "
            f"while Senegal's report gives {f(ct_shares[oil]['total_bn'], 2)} and {f(ct_shares[oil]['crude_bn'], 2)} billion "
            f"(chart s3-structure-2025-comtrade compares them chapter by chapter). Crude oil and gas in the takeaway means HS 2709 "
            f"plus HS 2711. Crude alone was {f(baci_shares[oil]['crude_pct'])}% of exports in {oil} on BACI and "
            f"{f(ct_shares[full]['crude_pct'])}% in {full} on Senegal's report, the shares in s3-fuel-export-share. From "
            f"{gas6_info['years'][0]} to {gas6_info['years'][1]} the HS 2711 line is not natural gas: HS {gas6} ('{gas6_info['description']}' "
            f"in BACI's product list) was at least {f(gas6_info['min_share_pct'])}% of it every year. Gold and precious metals is all of HS chapter 71. "
            f"Fish is HS chapter 03 only. Refined petroleum products come from the Dakar refinery, which still imports crude "
            f"(see s9-monthly-tonnes). Non-oil exports in the takeaway are total "
            f"exports minus HS 2709, 2710 and 2711 on Senegal's own report.")
    takeaway = (f"Crude oil and gas were {f(baci_shares[pre]['crude_gas_pct'])}% of Senegal's exports in {pre} and "
                f"{f(baci_shares[oil]['crude_gas_pct'])}% in {oil} on BACI, and {f(ct_shares[full]['crude_gas_pct'])}% in "
                f"{full} on Senegal's own report, when total exports reached {f(ct_shares[full]['total_bn'], 1)} billion US dollars. "
                f"Non-oil exports, meaning total exports minus HS 2709, 2710 and 2711, did not shrink: on Senegal's report they were "
                f"{f(ct_shares[pre]['nonoil_bn'], 1)} billion in {pre}, {f(ct_shares[oil]['nonoil_bn'], 1)} billion in {oil} and "
                f"{f(ct_shares[full]['nonoil_bn'], 1)} billion in {full}.")
    c.write_chart({
        "id": "s9-export-mix",
        "title": f"Oil arrives in the export mix: Senegal's goods exports by product, {BACI_YEARS[0]}-{CT_YEAR}",
        "subtitle": f"BACI to {BACI_YEARS[-1]}, Senegal's own Comtrade report for {CT_YEAR}, billion current US dollars",
        "type": "stacked_bar",
        "x_label": "Year (2025 = Senegal's own report, not yet in BACI)",
        "y_label": "Goods exports, billion current US dollars",
        "units": "billion current US dollars",
        "data": {"series": series},
        "sources": [c.src_baci(), c.src_comtrade(CT_YEAR, "exports by HS chapter"), c.src_comtrade_fuels(CT_YEAR),
                    c.src_comtrade(2024, "exports by HS chapter, used for the overlap note"), c.src_comtrade_fuels(2024)],
        "note": note,
        "takeaway": takeaway,
        "rubric_rows": ["9.1", "9.2"],
        "script": SCRIPT,
    })

    # ---- destinations: crude 2024 (BACI) and fish 2024 (BACI) ---------------------------------------------------
    fu = c.load("trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    cr = fu[(fu["source"].str.startswith("CEPII")) & (fu["year"] == c.OIL_YEAR) & (fu["hs_code"] == "2709")
            & (fu["partner"] != "World")].copy()
    cr["iso3"] = cr["partner"].str.split(" ").str[0]
    cr["m_usd"] = cr["value_usd"] / 1e6
    crude_total = cr["m_usd"].sum()
    cr = cr.sort_values("m_usd", ascending=False)
    cr["share"] = cr["m_usd"] / crude_total * 100
    big = cr[cr["share"] >= 0.5]
    rest = cr[cr["share"] < 0.5]
    names = c.names()
    x_cr = [names.get(i, i) for i in big["iso3"]] + (["All others"] if len(rest) else [])
    y_cr = [float(v) for v in big["m_usd"]] + ([float(rest["m_usd"].sum())] if len(rest) else [])

    reg = c.regions().set_index("iso3")["region_code"].to_dict()
    europe = cr[cr["iso3"].map(reg) == "ECS"]
    crude_shares = {"china_pct": float(cr.loc[cr["iso3"] == "CHN", "share"].sum()),
                    "europe_pct": float(europe["share"].sum()),
                    "usa_pct": float(cr.loc[cr["iso3"] == "USA", "share"].sum()),
                    "ssa_pct": float(cr.loc[cr["iso3"].map(reg) == "SSF", "share"].sum()),
                    "total_m_usd": float(crude_total), "n_partners": int(len(cr)),
                    "europe_partners": [str(i) for i in europe["iso3"]]}

    fish = d[(d["year"] == c.OIL_YEAR) & (d["hs2"] == "03")].groupby("partner_iso3")["value_kusd"].sum() / 1e3
    fish = fish.sort_values(ascending=False)
    fish_total = float(fish.sum())
    fish_share = fish / fish_total * 100
    fish_top = [(str(i), float(v), float(fish_share[i])) for i, v in fish.head(6).items()]
    fish_ssa_pct = float(fish_share[[i for i in fish.index if reg.get(i) == "SSF"]].sum())
    fish_eu_pct = float(fish_share[[i for i in fish.index if reg.get(i) == "ECS"]].sum())
    x_fi = [names.get(i, i) for i, _, _ in fish_top] + ["All others"]
    y_fi = [v for _, v, _ in fish_top] + [fish_total - sum(v for _, v, _ in fish_top)]

    # BCEAO counts volume, BACI counts value, and their orders differ (BCEAO puts Italy second). The note and takeaway keep
    # the two apart and give BCEAO's full order, with the second buyer by volume looked up in BACI by value.
    vol, vol_quote = bceao_volume_shares()
    vol_named = [(names.get(i, i), s) for i, s in vol]
    second_iso = vol[1][0]
    if second_iso not in set(cr["iso3"]):
        raise ValueError(f"{second_iso} is second by volume in BCEAO's report but not a BACI crude partner, rewrite the note")
    second_value_pct = float(cr.loc[cr["iso3"] == second_iso, "share"].sum())
    top3 = [(names.get(i, i), s) for i, s in zip(cr["iso3"].head(3), cr["share"].head(3))]
    note_d = (f"Both panels are CEPII BACI {c.OIL_YEAR} exports from Senegal in million current US dollars, FOB, partner-reconciled. "
              f"Crude oil is HS 2709, fish is HS chapter 03. Partners below 0.5% of crude are grouped in All others. "
              f"BACI's crude total for {c.OIL_YEAR} is {f(crude_total, 0)} million US dollars across {crude_shares['n_partners']} partners. "
              f"By value, {f(crude_shares['china_pct'])}% went to China, {f(crude_shares['europe_pct'])}% to Europe "
              f"({c.names_list([names.get(i, i) for i in crude_shares['europe_partners'][:6]])}) and {f(crude_shares['usa_pct'])}% to the United States. "
              f"BCEAO's balance of payments report counts volume, not value, and gives a different order for {c.OIL_YEAR} crude: "
              f"{c.names_list([f'{n} {f(s)}%' for n, s in vol_named])} (quote: '{vol_quote}'). {names.get(second_iso, second_iso)}, "
              f"second by volume in BCEAO's report, is {f(second_value_pct)}% of crude by value in BACI, so the two sources do not agree "
              f"on the partner detail and both are shown. Fish went mostly to Sub-Saharan Africa ({f(fish_ssa_pct)}% of {f(fish_total, 0)} million) "
              f"and Europe ({f(fish_eu_pct)}%). No partner detail exists yet for 2025 crude in the approved files (the keyless "
              f"Comtrade preview gives totals only, and BACI 2025 arrives in 2027).")
    # Kept under 600 characters (Gate 3, G3.18) with every share intact.
    take_d = (f"Senegal's first crude went far: {f(crude_shares['china_pct'])}% to China, {f(crude_shares['europe_pct'])}% to Europe and "
              f"{f(crude_shares['ssa_pct'])}% to Sub-Saharan Africa in {c.OIL_YEAR}, by value on BACI. Next after China on BACI were "
              f"{c.names_list([f'{n} ({f(s)}%)' for n, s in top3[1:]])}. By volume, BCEAO's order is "
              f"{c.names_list([f'{n} {f(s)}%' for n, s in vol_named])}. Fish, the largest non-oil export, splits between Europe "
              f"({f(fish_eu_pct)}%) and Sub-Saharan Africa ({f(fish_ssa_pct)}%), and its largest buyer is next door, "
              f"{names.get(fish_top[0][0], fish_top[0][0])} ({f(fish_top[0][2])}%). A homogeneous good shipped by tanker goes where the "
              f"price is, so distance matters less for crude than on our gravity page.")
    c.write_chart({
        "id": "s9-oil-destinations",
        "title": f"Where the first crude went, {c.OIL_YEAR}: crude oil and fish exports by destination (BACI)",
        "subtitle": "Million current US dollars, Senegal as exporter. Crude goes to Asia and Europe, fish splits between Europe and the neighbours",
        "type": "bar",
        "x_label": "Destination",
        "y_label": "Exports, million current US dollars",
        "units": "million current US dollars",
        "data": {"series": [
            {"name": f"Crude oil (HS 2709), {c.OIL_YEAR}", "iso3": c.FOCUS, "x": x_cr, "y": y_cr},
            {"name": f"Fish (HS 03), {c.OIL_YEAR}", "iso3": c.FOCUS, "x": x_fi, "y": y_fi},
        ]},
        "sources": [c.src_baci(), c.src_regions(),
                    c.source("data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf",
                             "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (crude export shares by volume, "
                             "printed p.13, PDF page 30, quote checked by script against the saved file)")],
        "note": note_d,
        "takeaway": take_d,
        "rubric_rows": ["9.1", "9.2"],
        "script": SCRIPT,
    })

    c.write_facts("oil_arrival", {
        "baci_years": BACI_YEARS, "ct_year": CT_YEAR, "baci": baci_shares, "comtrade": ct_shares, "gas_hs6": gas6_info,
        "crude_dest": {"top": [(str(i), float(v), float(s)) for i, v, s in zip(cr["iso3"], cr["m_usd"], cr["share"])][:8],
                       **crude_shares, "china_volume_pct_bceao": float(vol[0][1]),
                       "bceao_volume_shares": [(str(i), float(s)) for i, s in vol],
                       "second_by_volume": {"iso3": second_iso, "volume_pct_bceao": float(vol[1][1]), "value_pct_baci": second_value_pct}},
        "fish_dest": {"top": fish_top, "ssa_pct": fish_ssa_pct, "europe_pct": fish_eu_pct, "total_m_usd": fish_total},
    })
    print("s9-export-mix, s9-oil-destinations written")


if __name__ == "__main__":
    main()
