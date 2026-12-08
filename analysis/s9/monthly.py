"""Month-by-month ramp-up from ANSD's monthly foreign trade bulletins: s9-monthly-ramp (values, billion FCFA) and
s9-monthly-tonnes (crude and LNG exports and crude imports, thousand tonnes). Writes analysis/s9/facts/monthly.json.
Run: .venv/bin/python analysis/s9/monthly.py
"""
from __future__ import annotations

import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/monthly.py"
FIRST_YEAR = 2023
LARGE_SHARE = 10.0   # a "large" crude month is the first in which crude is at least this % of the month's exports


def pivots() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    a = c.ansd()
    a = a[a["year"] >= FIRST_YEAR]
    val = a[a["measure"] == "value"].pivot(index="period", columns="series", values="value_std").sort_index()
    wt = a[a["measure"] == "net_weight"].pivot(index="period", columns="series", values="value_std").sort_index()
    return val, wt, a


def ysum(s: pd.Series, year: int, months: int | None = None) -> float:
    d = s[[p.startswith(f"{year}-") for p in s.index]]
    if months is not None:
        d = d[[int(p.split("-")[1]) <= months for p in d.index]]
    return float(d.sum())


def main() -> None:
    val, wt, a = pivots()
    periods = list(val.index)
    crude_v, lng_v, oth_v = val["exports_crude_oil"], val["exports_lng"], val["exports_other_petroleum_products"]
    tot_v, hs27_v = val["exports_total"], val["exports_hs27_mineral_fuels"]
    crude_t, lng_t, imp_crude_t = wt["exports_crude_oil"], wt["exports_lng"], wt["imports_crude_oil"]

    def ser(s: pd.Series) -> list:
        return [None if pd.isna(s.get(p)) else float(s.get(p)) for p in periods]

    fo, fg = c.first_oil(), c.first_gas()
    fo_month, fg_month = fo["date_or_period"][:7], fg["date_or_period"][:7]
    lng_first = next(p for p in periods if not pd.isna(lng_v.get(p)) and lng_v.get(p) > 0)
    # BCEAO's March 2026 monetary policy report (paragraph 112, PDF page 44) also records the start of LNG shipments from
    # Senegal in 2025. The quote is read from the timeline clean file, where timeline_facts.py has checked it against the
    # saved report, and its year must be the year ANSD's LNG line first turns positive, or the build stops.
    lng_bceao_quote = c.timeline_field("lng_shipments_2025_bceao", "quote")
    if c.timeline_field("lng_shipments_2025_bceao", "date") != lng_first[:4]:
        raise ValueError("BCEAO's LNG shipment year differs from the year of ANSD's first LNG month")
    crude_share = (crude_v / tot_v * 100)
    first_large = next(p for p in periods if not pd.isna(crude_share.get(p)) and crude_share.get(p) >= LARGE_SHARE)
    first_crude_period = crude_v.dropna().index.min()

    def months_between(p0: str, p1: str) -> list[str]:
        return [p for p in periods if p0 <= p <= p1]

    pre_2023 = months_between(first_crude_period, "2023-12")
    pre_2024 = months_between("2024-01", "2024-05")
    f = c.fmt
    facts = {
        "periods": [periods[0], periods[-1]],
        "first_oil": {"date": fo["date_or_period"], "quote": fo["quote"], "month": fo_month},
        "first_gas": {"date": fg["date_or_period"], "quote": fg["quote"], "month": fg_month},
        "lng_first_month": lng_first,
        "lng_first_value_bn": float(lng_v[lng_first]), "lng_first_kt": float(lng_t[lng_first]) / 1e3,
        "crude_first_printed_month": first_crude_period,
        "crude_missing_months": [p for p in periods if p < first_crude_period],
        "crude_pre_first_oil_bn": {"2023_from_first_print": float(crude_v[pre_2023].sum()), "2024_jan_may": float(crude_v[pre_2024].sum())},
        "crude_2024_jun_jul_aug_bn": [float(crude_v["2024-06"]), float(crude_v["2024-07"]), float(crude_v["2024-08"])],
        "crude_2024_jun_kt": float(crude_t["2024-06"]) / 1e3,
        "first_large_crude_month": first_large,
        "first_large_crude_bn": float(crude_v[first_large]), "first_large_crude_kt": float(crude_t[first_large]) / 1e3,
        "first_large_crude_share_pct": float(crude_share[first_large]),
        "large_share_rule_pct": LARGE_SHARE,
        "jul_2024_other_products_bn": float(oth_v["2024-07"]), "jul_2024_other_products_kt": float(wt["exports_other_petroleum_products"]["2024-07"]) / 1e3,
        "unit_value_fcfa_per_kg": {
            "other_products_2024_06": float(oth_v["2024-06"] * 1e9 / (wt["exports_other_petroleum_products"]["2024-06"] * 1e3)),
            "other_products_2024_07": float(oth_v["2024-07"] * 1e9 / (wt["exports_other_petroleum_products"]["2024-07"] * 1e3)),
            "other_products_2024_08": float(oth_v["2024-08"] * 1e9 / (wt["exports_other_petroleum_products"]["2024-08"] * 1e3)),
            "crude_first_large": float(crude_v[first_large] * 1e9 / (crude_t[first_large] * 1e3)),
        },
    }
    years = {}
    for y in (2023, 2024, 2025, 2026):
        months = 9 if y == 2026 else None
        cv, ct_ = ysum(crude_v.dropna(), y, months), ysum(crude_t.dropna(), y, months)
        lv, lt = ysum(lng_v.dropna(), y, months), ysum(lng_t.dropna(), y, months)
        tv, hv, ov = ysum(tot_v, y, months), ysum(hs27_v, y, months), ysum(oth_v, y, months)
        years[y] = {"months": months or 12, "crude_bn": cv, "crude_mt": ct_ / 1e6, "lng_bn": lv, "lng_kt": lt / 1e3,
                    "other_products_bn": ov, "exports_bn": tv, "hs27_bn": hv,
                    "hs27_pct": hv / tv * 100, "crude_lng_pct": (cv + lv) / tv * 100,
                    "crude_unit_fcfa_per_kg": (cv * 1e9 / (ct_ * 1e3)) if ct_ else None,
                    "imports_crude_mt": ysum(imp_crude_t, y, months) / 1e6}
    facts["years"] = years
    facts["jan_sep"] = {
        2025: {"crude_bn": ysum(crude_v, 2025, 9), "crude_mt": ysum(crude_t, 2025, 9) / 1e6, "lng_bn": ysum(lng_v, 2025, 9),
               "exports_bn": ysum(tot_v, 2025, 9)},
        2026: {"crude_bn": ysum(crude_v, 2026, 9), "crude_mt": ysum(crude_t, 2026, 9) / 1e6, "lng_bn": ysum(lng_v, 2026, 9),
               "exports_bn": ysum(tot_v, 2026, 9)},
    }
    j25, j26 = facts["jan_sep"][2025], facts["jan_sep"][2026]
    facts["jan_sep_change_pct"] = {"crude_bn": (j26["crude_bn"] / j25["crude_bn"] - 1) * 100,
                                   "crude_mt": (j26["crude_mt"] / j25["crude_mt"] - 1) * 100,
                                   "crude_unit_value": ((j26["crude_bn"] / j26["crude_mt"]) / (j25["crude_bn"] / j25["crude_mt"]) - 1) * 100}
    c25 = crude_v[[p.startswith("2025-") for p in crude_v.index]]
    facts["crude_2025_month_min_max_bn"] = [float(c25.min()), float(c25.max())]
    facts["crude_2025_month_min_max_period"] = [str(c25.idxmin()), str(c25.idxmax())]
    vn = a[(a["version_note"].notna()) & (a["version_note"] != "") & (a["series"] == "exports_total") & (a["measure"] == "value")]
    facts["two_version_months_exports_value"] = sorted(set(vn["period"]))
    # Which posting the charts use for those months (Gate 2 settled it: the most recent posting). The clean file keeps the
    # most recently posted value as the main value and says so in its version note, so the month is read, never typed.
    if not all("main value = most recently posted" in str(v) for v in vn["version_note"]):
        raise ValueError("ANSD two-version months: the version note no longer says the main value is the most recent posting")
    facts["two_version_main_posted_month"] = {str(p): str(m) for p, m in zip(vn["period"], vn["posted_month"])}
    two_version_posted = sorted(set(facts["two_version_main_posted_month"].values()))
    if len(two_version_posted) != 1:
        raise ValueError(f"ANSD two-version months come from more than one posting: {two_version_posted}")

    # ---- chart 1: values -------------------------------------------------------------------------------------------
    events = [
        {"id": "first_oil", "x": fo_month, "date": fo["date_or_period"], "label": "Sangomar first oil",
         "description": f"BCEAO dates Sangomar's first oil to {c.date_label(fo['date_or_period'])} (quote: '{fo['quote']}').",
         "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 and Box 3 p.8"]},
        {"id": "first_gas", "x": fg_month, "date": fg["date_or_period"], "label": "GTA first well opened",
         "description": f"BCEAO dates the opening of the first GTA well to {c.date_label(fg['date_or_period'])}.",
         "priority": "core", "sources": ["BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 p.8"]},
        {"id": "first_lng", "x": lng_first, "date": lng_first, "label": "First LNG export recorded by ANSD",
         "description": f"ANSD's bulletins first print an LNG export line with a positive value in {c.month_label(lng_first)} "
                        f"({f(facts['lng_first_value_bn'])} billion FCFA, {f(facts['lng_first_kt'], 0)} thousand tonnes). No approved source gives the cargo date. "
                        f"BCEAO's March 2026 monetary policy report also records the start of LNG shipments from Senegal in {lng_first[:4]} "
                        f"(paragraph 112, PDF page 44 of the saved report: '{lng_bceao_quote}').",
         "priority": "core", "sources": ["ANSD, BMSCE monthly bulletins", "BCEAO, Rapport sur la politique monetaire dans l'UMOA, March 2026, paragraph 112"]},
    ]
    y25 = years[2025]
    note = (f"Monthly exports of crude oil, liquefied natural gas and other petroleum products from ANSD's monthly foreign trade "
            f"bulletins (BMSCE), {c.month_label(periods[0])} to {c.month_label(periods[-1])}, in billion CFA francs, FOB, most "
            f"recently posted value for each month. Crude is not printed as a separate line before {c.month_label(first_crude_period)}, "
            f"so those months are blank. ANSD prints small crude values before first oil ({f(facts['crude_pre_first_oil_bn']['2023_from_first_print'])} "
            f"billion over {c.short_month(first_crude_period)} to Dec 2023 and {f(facts['crude_pre_first_oil_bn']['2024_jan_may'])} billion over "
            f"Jan to May 2024) that it does not explain. BCEAO dates first oil to {c.date_label(fo['date_or_period'])}, yet crude exports stayed "
            f"small in June, July and August 2024 ({c.names_list([f(v) for v in facts['crude_2024_jun_jul_aug_bn']])} billion). The first month "
            f"in which crude passed {f(LARGE_SHARE, 0)}% of exports was {c.month_label(first_large)} ({f(facts['first_large_crude_bn'])} billion, "
            f"{f(facts['first_large_crude_kt'], 0)} thousand tonnes), consistent with a ramp-up and the first cargoes. The July 2024 spike is other "
            f"petroleum products ({f(facts['jul_2024_other_products_bn'])} billion), not crude: its unit value, {f(facts['unit_value_fcfa_per_kg']['other_products_2024_07'], 0)} "
            f"FCFA per kg, matches refined products in June and August ({f(facts['unit_value_fcfa_per_kg']['other_products_2024_06'], 0)} and "
            f"{f(facts['unit_value_fcfa_per_kg']['other_products_2024_08'], 0)}), not crude in {c.short_month(first_large)} "
            f"({f(facts['unit_value_fcfa_per_kg']['crude_first_large'], 0)}). LNG has its own line from January 2025 and is first positive in "
            f"{c.month_label(lng_first)}. Before May 2025 the other products line includes nothing for LNG. Total exports for "
            f"{c.names_list([c.month_label(p) for p in facts['two_version_months_exports_value']])} exist in two posted versions. The chart uses "
            f"the one ANSD posted in {c.month_label(two_version_posted[0])}, the most recent, and the oil lines agree in both. "
            f"ANSD gives tonnes, not barrels. Values are in CFA francs and are not mixed with the US dollar charts.")
    take = (f"Crude exports were near zero until {c.month_label(first_large)}, three months after BCEAO's first-oil date, then became "
            f"lumpy cargo-sized months of {f(facts['crude_2025_month_min_max_bn'][0], 0)} to {f(facts['crude_2025_month_min_max_bn'][1], 0)} billion FCFA in 2025. "
            f"Crude and LNG together were {f(y25['crude_lng_pct'])}% of 2025 exports, and {f(years[2026]['crude_lng_pct'])}% in January to September 2026.")
    c.write_chart({
        "id": "s9-monthly-ramp",
        "title": f"The ramp-up month by month: Senegal's oil and gas exports, {c.short_month(periods[0])} to {c.short_month(periods[-1])} (ANSD)",
        "subtitle": "Crude oil, LNG and other petroleum products, billion CFA francs, FOB",
        "type": "stacked_bar",
        "x_label": "Month",
        "y_label": "Exports, billion CFA francs",
        "units": "billion CFA francs",
        "events": events,
        "data": {"series": [
            {"name": "Crude oil", "iso3": c.FOCUS, "x": periods, "y": ser(crude_v)},
            {"name": "Liquefied natural gas", "iso3": c.FOCUS, "x": periods, "y": ser(lng_v)},
            {"name": "Other petroleum products", "iso3": c.FOCUS, "x": periods, "y": ser(oth_v)},
        ]},
        "sources": [c.src_ansd(), c.src_ansd_latest(),
                    c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"].isin(["oil_first_oil_sangomar", "gas_gta_first_well"])],
                                    "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (first oil and first GTA well dates)"),
                    c.source("data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf",
                             "BCEAO, Rapport sur la politique monetaire dans l'UMOA, March 2026, paragraph 112 (PDF page 44): "
                             "the start of LNG shipments from Senegal in 2025, quote checked by script against the saved file")],
        "note": note,
        "takeaway": take,
        "rubric_rows": ["9.1", "9.2"],
        "script": SCRIPT,
    })

    # ---- chart 2: tonnes --------------------------------------------------------------------------------------------
    def kt(s: pd.Series) -> list:
        return [None if pd.isna(s.get(p)) else float(s.get(p)) / 1e3 for p in periods]

    ch = facts["jan_sep_change_pct"]
    wb = None
    try:
        tl = c.load("s9_case_timeline.csv")
        wb = tl[tl["event_id"] == "wb_capacity_2026"].iloc[0].to_dict()
    except (FileNotFoundError, IndexError):
        pass
    wb_txt = (f"The World Bank's April 2026 outlook says hydrocarbon production is '{wb['quote'].split(', ', 1)[1] if wb else 'already at capacity'}'. " if wb else "")
    note_t = (f"Monthly net weight in thousand tonnes from ANSD's BMSCE bulletins: crude oil exports, LNG exports and crude oil imports "
              f"for the Dakar refinery. Crude exports in 2025 totalled {f(y25['crude_mt'], 2)} million tonnes "
              f"({f(y25['crude_bn'], 0)} billion FCFA). January to September 2026 shipped {f(j26['crude_mt'], 2)} million tonnes against "
              f"{f(j25['crude_mt'], 2)} million in January to September 2025 ({c.signed(ch['crude_mt'])}%), and the value rose "
              f"{c.signed(ch['crude_bn'])}% because the average value per kg also rose {c.signed(ch['crude_unit_value'])}%. {wb_txt}"
              f"Tonnes in 2026 are still running above 2025, so the plateau is not yet visible in shipments, though cargo timing moves monthly tonnes a lot. "
              f"Senegal kept importing crude for its refinery: {f(years[2023]['imports_crude_mt'], 2)}, {f(years[2024]['imports_crude_mt'], 2)} and "
              f"{f(years[2025]['imports_crude_mt'], 2)} million tonnes in 2023, 2024 and 2025. ANSD gives no barrels, and no approved source in the project "
              f"gives a barrels-per-tonne factor, so BCEAO's barrel figures are not converted here.")
    take_t = (f"Senegal shipped {f(y25['crude_mt'], 1)} million tonnes of crude in 2025, its first full year, and "
              f"{f(j26['crude_mt'], 1)} million in the first nine months of 2026, {f(ch['crude_mt'], 0)}% more than in the same months of 2025. "
              f"The refinery still imported about {f(years[2025]['imports_crude_mt'], 1)} million tonnes of crude in 2025.")
    c.write_chart({
        "id": "s9-monthly-tonnes",
        "title": f"Volumes, not just values: crude and LNG exports and crude imports by month, {c.short_month(periods[0])} to {c.short_month(periods[-1])} (ANSD)",
        "subtitle": "Thousand tonnes, net weight",
        "type": "line",
        "x_label": "Month",
        "y_label": "Thousand tonnes",
        "units": "thousand tonnes",
        "events": events,
        "data": {"series": [
            {"name": "Crude oil exports", "iso3": c.FOCUS, "x": periods, "y": kt(crude_t)},
            {"name": "LNG exports", "iso3": c.FOCUS, "x": periods, "y": kt(lng_t)},
            {"name": "Crude oil imports (refinery)", "iso3": c.FOCUS, "x": periods, "y": kt(imp_crude_t), "dash": "dot"},
        ]},
        "sources": [c.src_ansd(), c.src_ansd_latest()] + ([c.src_mpo_senegal()] if wb else []),
        "note": note_t,
        "takeaway": take_t,
        "rubric_rows": ["9.2", "X2"],
        "script": SCRIPT,
    })
    c.write_facts("monthly", facts)
    print("s9-monthly-ramp, s9-monthly-tonnes written")


if __name__ == "__main__":
    main()
