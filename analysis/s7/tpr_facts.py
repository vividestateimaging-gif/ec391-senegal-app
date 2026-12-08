"""Read the 2017 WTO Trade Policy Review facts that research/policy-brief.md does not carry, straight from the saved
PDFs, so no number is typed (fix of 25 Nov 2026, claim check and grade report).

  origin_2017    WAEMU origin rule as the WTO's 2017 review gives it (common WAEMU report, para 3.35): a change of
                 four-digit tariff heading or regional ("community") value added of at least N% of the ex-factory price
  origin_treaty  the rule in the annex of the treaty signed in 1994, as the WTO's factual presentation of the treaty
                 summarises it (N% value added), with its warning that the Council of Ministers may change it
  single_entry   WAEMU was still working toward a single entry point, where goods from outside move freely once the
                 duty is paid at the first point of entry (common report, para 3.24)
  origin_regime  the intra-WAEMU origin regime (dating from year N, revised in year M) keeps the MFN duty on trade
                 between members except in certain cases and for goods of WAEMU origin (common report, para 3.34)
  origin_dual    the firm and the product must both be approved, "dual approval" (common report, para 3.35)
  origin_zones   goods made with duty-free inputs (for example in free zones) get origin status only once the MFN
                 duties are paid (common report, para 3.36)
  origin_senegal Senegal applies WAEMU's rules, mostly harmonized with ECOWAS's, and at the end of year N, F Senegalese
                 firms were approved with P products (Senegal annex, para 3.15)
  origin_limits  goods from the ECOWAS area are duty-free in principle when they originate, but problems in applying
                 this "considerably limit its scope", with a pointer to the review's section on rules of origin, whose
                 heading is read and checked (common report, para 3.48)
  zone_inputs    firms approved under the 2017 special economic zone regime may import goods, raw materials and
                 equipment free of duties, for up to N years (Senegal annex, para 2.34)
  efe_reexport   the export obligation of the free export enterprise regime (Senegal annex, para 3.4)
  exemptions     tax exemptions under all incentive regimes, 2009 to 2013 (Senegal annex, para 3.44 and Table 3.3),
                 with the table's row labels, so the page can say the table has no line for the zones
  zone_counts    every number in the Senegal annex that counts firms, companies, jobs, workers or exports, and the
                 ones whose sentence names a zone regime. The page says the review gives no count of zone firms, jobs
                 or exports, so the script stops if a zone-linked number is anything but a minimum requirement.

Each fact is one regex over the text of one PDF page (pypdf, whitespace collapsed). The script stops if a pattern
matches zero or several times, so a different file cannot silently change a number. Source URL and retrieved date
come from data/MANIFEST.csv. The 2017 review is approved (WTO), and so is the WTO factual presentation.
Output: analysis/s7/facts/tpr.json
Run: .venv/bin/python -I analysis/s7/run_all.py (it runs this script after brief_facts.py)
"""
from __future__ import annotations

import re

from pypdf import PdfReader

import common as c

FILES = {
    "W2": "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
    "W3": "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
    "FP": "data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf",
}
NAMES = {"W2": "WTO Trade Policy Review WT/TPR/S/362 (2017), Annex 7: Senegal",
         "W3": "WTO Trade Policy Review WT/TPR/S/362 (2017), common report on WAEMU members",
         "FP": "WTO factual presentation of the WAEMU customs union"}
PARA = re.compile(r"(?<![\d.])(\d\.\d{1,2})\.\s+[A-Z]")

_pages: dict[str, list[str]] = {}


def pages(key: str) -> list[str]:
    if key not in _pages:
        reader = PdfReader(str(c.ROOT / FILES[key]))
        _pages[key] = [re.sub(r"\s+", " ", p.extract_text() or "") for p in reader.pages]
    return _pages[key]


def one(key: str, pattern: str) -> tuple[re.Match, int]:
    """The single match of pattern in one PDF, and its 1-based page. Stops on zero or several matches."""
    hits = [(m, i + 1) for i, t in enumerate(pages(key)) for m in re.finditer(pattern, t)]
    if len(hits) != 1:
        raise ValueError(f"{key}: pattern {pattern!r} matched {len(hits)} times, expected 1")
    return hits[0]


def para_of(key: str, page: int, pos: int) -> str:
    """Number of the numbered paragraph a match sits in (the last 'N.NN. Capital' before it on its page)."""
    found = [m.group(1) for m in PARA.finditer(pages(key)[page - 1][:pos])]
    if not found:
        raise ValueError(f"{key} p{page}: no paragraph number before position {pos}")
    return found[-1]


def number(s: str) -> float | None:
    return None if s == "n.a." else float(s.rstrip("%"))


def main() -> dict:
    out: dict = {"_source": "saved WTO PDFs in data/raw/, read by analysis/s7/tpr_facts.py", "facts": {},
                 "files": dict(FILES), "sources": {k: c.manifest_source(f, NAMES[k]) for k, f in FILES.items()}}
    F = out["facts"]

    # --- WAEMU origin rule, 2017 review (common report para 3.35)
    m, pg = one("W3", r"requires either a change in the first four digits of the HS tariff heading or community value "
                      r"added of (?P<pct>\d+)\s?% or more of the ex\s?-\s?factory cost price excluding tax")
    F["origin_2017"] = {"values": {"pct": int(m.group("pct"))}, "quote": m.group(0), "tag": "W3", "page": pg,
                        "para": para_of("W3", pg, m.start())}

    # --- how the rules of origin work inside WAEMU (common report paras 3.24 and 3.34 to 3.36) and Senegal's
    # approvals (Senegal annex para 3.15), for the rules-of-origin paragraph of section 7.2 (decision of 1 Dec 2026).
    # Each is one sentence of the saved PDF, so the page can say what the WTO says and nothing more.
    for key, tag, pattern in (
            ("single_entry", "W3", r"With a view to introducing a single entry point system within WAEMU \(free "
                                   r"movement\s?\d*\) under which goods can move freely once duties and taxes have been "
                                   r"paid at the first point of entry into the community market, the Commission is "
                                   r"working to help member States"),
            ("origin_regime", "W3", r"Preferential rules of origin governing intra\s?-\s?WAEMU trade still come under a "
                                    r"regime dating back to (?P<since>\d{4}) and revised in (?P<revised>\d{4})\s?\d*, "
                                    r"which retains MFN customs duty on intra\s?-\s?community trade except in certain "
                                    r"cases and for the following products, deemed to be of WAEMU origin"),
            ("origin_dual", "W3", r"These regulations not only require approval of the firm as producer of the goods in "
                                  r"question in a member Stat\s?e \(eligibility of the firm\), but also approval of the "
                                  r"product in terms of the origin criteria \(admissibility of the product\), in other "
                                  r"words, dual approval"),
            ("origin_zones", "W3", r"The status of originating industrial product may only be conferred on goods "
                                   r"processed under the special procedures involving suspension or partial or total "
                                   r"exemption from entry duty on the inputs \(for example, free zones\), unless the MFN "
                                   r"duties and taxes due have been pai\s?d"),
            ("origin_ecowas", "W2", r"Senegal applies WAEMU['’]s rules of origin \([^)]*\)\s?, which for the main "
                                    r"part have been harmonized with those of ECOWAS"),
            ("origin_senegal", "W2", r"A\s?t the end of (?P<year>\d{4}), (?P<firms>[\d,]+) Senegalese companies had been "
                                     r"approved for the community preferential regime with a total of "
                                     r"(?P<products>[\d,]+) products")):
        m, pg = one(tag, pattern)
        # Most of these sentences open their paragraph, right after "3.24. ". para_of() reads the text before the
        # position it is given and needs the capital that follows the number, so it gets the first letter too.
        F[key] = {"values": {k: int(v.replace(",", "")) for k, v in m.groupdict().items()}, "quote": m.group(0),
                  "tag": tag, "page": pg, "para": para_of(tag, pg, m.start() + 1)}
    # The four WAEMU facts sit in the rules-of-origin and transit paragraphs the review numbers 3.24 and 3.34 to 3.36,
    # and the Senegal facts in one paragraph. Stop if a different file moves them.
    assert [F[k]["para"] for k in ("single_entry", "origin_regime", "origin_dual", "origin_zones")] == \
        ["3.24", "3.34", F["origin_2017"]["para"], "3.36"], {k: F[k]["para"] for k in F}
    assert F["origin_ecowas"]["para"] == F["origin_senegal"]["para"], (F["origin_ecowas"]["para"], F["origin_senegal"]["para"])
    assert F["origin_regime"]["values"]["since"] < F["origin_regime"]["values"]["revised"]

    # --- the regional exemption in practice (common report para 3.48): duty-free in principle for originating goods,
    # but problems in applying it "considerably limit its scope". The paragraph points to a section of the review, so the
    # section's heading is read too: it must be "Rules of origin" and open the paragraph of the origin regime (3.34).
    # Then the 7.2 text can say the WTO puts the limit down to the rules of origin, not just to "problems".
    m, pg = one("W3", r"Within WAEMU/ECOWAS, full exemption from import duties and taxes is in principle given for "
                      r"products from the ECOWAS area\s?\d* when they are considered as originating, but the "
                      r"implementation of this provision has encountered pro\s?blems which considerably limit its scope "
                      r"\(section (?P<section>\d\.\d\.\d)\)")
    head, hpg = one("W3", rf"{re.escape(m.group('section'))} (?P<title>Rules of origin) "
                          rf"{re.escape(F['origin_regime']['para'])}\. Preferential rules of origin")
    F["origin_limits"] = {"values": {}, "quote": m.group(0), "tag": "W3", "page": pg,
                          "para": para_of("W3", pg, m.start() + 1),
                          "section": {"number": m.group("section"), "title": head.group("title"), "page": hpg}}
    assert hpg == F["origin_regime"]["page"], (hpg, F["origin_regime"]["page"])

    # --- firms in Senegal's special economic zones can import their inputs duty-free (Senegal annex para 2.34), the
    # case the origin rule of para 3.36 is about. Read from the PDF like the facts above, so the 7.2 paragraph can cite
    # s7-market-access for it instead of the zone chart, which carries facts still waiting for clearance.
    m, pg = one("W2", r"Enterprises approved under the ZES regime may be granted tax and customs concessions for up to "
                      r"(?P<years>\d+) ?ye ?ars\.\s?\d*\s?These include: imports of goods, raw materials and equipment "
                      r"free of all duties and taxes levied at the customs cordon")
    F["zone_inputs"] = {"values": {"years": int(m.group("years"))}, "quote": m.group(0), "tag": "W2", "page": pg,
                        "para": para_of("W2", pg, m.start())}

    # --- the treaty annex rule, as the WTO factual presentation summarises it
    m, pg = one("FP", r"value added is at least (?P<pct>\d+)\s?% of the ex\s?-\s?factory price of the industrial product")
    mod, _ = one("FP", r"T\s?hese percentages may be modified by the Council of Ministers")
    where, _ = one("FP", r"Rules of origin are set o?\s?ut in (?P<where>Title III of the Annex) to the Agreement")
    signed, _ = one("FP", r"Date of signature (?P<date>\d{1,2} \w+ \d{4})")
    F["origin_treaty"] = {"values": {"pct": int(m.group("pct")), "where": where.group("where"),
                                     "treaty_signed": signed.group("date")},
                          "quote": m.group(0), "quote_change": re.sub(r"^T\s", "T", mod.group(0)), "tag": "FP",
                          "page": pg}

    # --- free export enterprises: export obligation (Senegal annex para 3.4)
    m, pg = one("W2", r"The free export enterprises regime, with the obligation to re\s?-\s?export (?P<pct>\d+)\s?% of "
                      r"output, has expired")
    F["efe_reexport"] = {"values": {"pct": int(m.group("pct"))}, "quote": m.group(0), "tag": "W2", "page": pg,
                         "para": para_of("W2", pg, m.start())}

    # --- tax exemptions under all incentive regimes (Senegal annex para 3.44 and Table 3.3)
    txt, pg = one("W2", r"After reaching a peak in (?P<peak>\d{4}), the total amount of exemptions fell to CFAF "
                        r"(?P<total>\d+) billion in (?P<year>\d{4}), equivalent to almost (?P<pct>\d+)\s?% of fiscal "
                        r"revenue \(Table 3\.3\)\. Exemptions under the Mining Code account for close to two thirds of "
                        r"these exemptions")
    tab, tpg = one("W2", r"Table 3\.3 Exemptions from duties and taxes, (?P<y0>\d{4})-(?P<y1>\d{4}) \(CFAF billion, "
                         r"unless otherwise indicated\) (?P<years>(?:\d{4} ){4}\d{4}) (?P<body>.+?) n\.a\. Not available\.")
    assert tpg == pg, "Table 3.3 and para 3.44 are on different pages"
    years = [int(y) for y in tab.group("years").split()]
    assert years == list(range(int(tab.group("y0")), int(tab.group("y1")) + 1)), years
    val = r"(?:\d+\.\d+%?|n\.a\.)"
    rows = list(re.finditer(rf"(?:- )?(?P<label>[A-Z][^0-9]*?) (?P<vals>(?:{val} ){{{len(years) - 1}}}{val})(?= |$)",
                            tab.group("body")))
    if "".join(r.group(0) + " " for r in rows).strip() != tab.group("body").strip():
        raise ValueError(f"Table 3.3 rows not fully read: {tab.group('body')!r}")
    table = {r.group("label").strip(): [number(v) for v in r.group("vals").split()] for r in rows}
    labels = list(table)
    zone_word = re.compile(r"zone|free export|EFE|ZES", re.I)
    assert not any(zone_word.search(x) for x in labels), f"Table 3.3 now has a zone line: {labels}"
    total, share = table["Total exemptions"], table["Total, in % of fiscal revenue"]
    parts = [k for k in labels if k not in ("Total exemptions", "Total, in % of fiscal revenue")]
    for j, y in enumerate(years):  # parts add up to the total, where all are given (2011 is off by 0.2, rounding)
        got = [table[k][j] for k in parts if table[k][j] is not None]
        if len(got) == len(parts):
            assert abs(sum(got) - total[j]) < 0.25, (y, got, total[j])
        else:
            assert sum(got) <= total[j] + 0.25, (y, got, total[j])
    peak = years[max(range(len(years)), key=lambda j: total[j])]
    last = len(years) - 1
    mining_share = 100 * table["Mining Code"][last] / total[last]
    # the paragraph and the table must agree: peak year, last year, rounded total, "almost 5%", "close to two thirds"
    assert int(txt.group("peak")) == peak and int(txt.group("year")) == years[last], (txt.groupdict(), peak)
    assert round(total[last]) == int(txt.group("total")), (total[last], txt.group("total"))
    assert share[last] < int(txt.group("pct")) and int(txt.group("pct")) - share[last] < 0.5, share[last]
    assert 60 < mining_share < 2 / 3 * 100 + 1, mining_share
    F["exemptions"] = {
        "values": {"years": years, "rows": table, "labels": labels, "peak_year": peak, "peak_total": total[years.index(peak)],
                   "last_year": years[last], "last_total": total[last], "last_mining": table["Mining Code"][last],
                   "last_pct_revenue": share[last], "mining_share_last": mining_share,
                   "first_year": years[0]},
        "quote": txt.group(0), "tag": "W2", "page": pg, "para": para_of("W2", pg, txt.start()), "table": "Table 3.3"}

    # --- zone counts: every count of firms, jobs or exports in the Senegal annex, and the zone-linked ones
    count = re.compile(r"\b\d[\d,.]*\s?%?(?:\s+\S+){0,3}?\s+(?:approved\s+)?(?:enterprises|firms|companies|jobs|"
                       r"workers|employees|exports)\b|CFAF\s?[\d,.]+\s(?:million|billion)")
    zone = re.compile(r"\b(?:zones?|ZESI|ZES|EFE|free export enterpris\w*|Diass)\b", re.I)
    sentence_end = re.compile(r"(?<![A-Z][a-z])(?<!No)\.\s+(?=[A-Z0-9])")
    linked, n_counts = [], 0
    for i, t in enumerate(pages("W2")):
        for mm in count.finditer(t):
            n_counts += 1
            starts = [s.end() for s in sentence_end.finditer(t[:mm.start()])]
            begin = starts[-1] if starts else 0
            nxt = sentence_end.search(t, mm.end())
            sentence = t[begin:nxt.start() + 1 if nxt else len(t)]
            if zone.search(sentence):
                threshold = bool(re.search(r"(?:at least|minimum(?: investment)? of)\s*$", t[max(0, mm.start() - 40):mm.start()]))
                linked.append({"page": i + 1, "text": mm.group(0), "threshold": threshold, "sentence": sentence.strip()})
    if any(not x["threshold"] for x in linked):
        raise ValueError(f"a zone-linked count that is not a minimum requirement: {[x for x in linked if not x['threshold']]}")
    F["zone_counts"] = {"values": {"numbers_checked": n_counts, "zone_linked": len(linked)}, "zone_linked": linked,
                        "tag": "W2", "finding": "every zone-linked number is a minimum requirement, none is a count"}

    c.write_facts("tpr", out)
    o17, o94, ex = F["origin_2017"], F["origin_treaty"], F["exemptions"]["values"]
    sen = F["origin_senegal"]
    print(f"tpr facts: origin {o17['values']['pct']}% (W3 para {o17['para']}, p{o17['page']}), dual approval (para "
          f"{F['origin_dual']['para']}), free zones (para {F['origin_zones']['para']}), single entry (para "
          f"{F['single_entry']['para']}), regime {F['origin_regime']['values']} (para {F['origin_regime']['para']}), "
          f"limits in practice (para {F['origin_limits']['para']}, section {F['origin_limits']['section']}), "
          f"zone inputs duty-free (W2 para {F['zone_inputs']['para']}, p{F['zone_inputs']['page']}), "
          f"Senegal {sen['values']} (W2 para {sen['para']}, p{sen['page']}), treaty annex "
          f"{o94['values']['pct']}% (FP p{o94['page']}), free export enterprises {F['efe_reexport']['values']['pct']}% "
          f"(W2 para {F['efe_reexport']['para']}), exemptions {ex['last_year']} {ex['last_total']} bn CFAF "
          f"({ex['last_pct_revenue']}% of revenue, mining {ex['last_mining']}, {ex['mining_share_last']:.1f}%), peak "
          f"{ex['peak_year']} {ex['peak_total']}, labels {ex['labels']}; {n_counts} counts scanned, {len(linked)} "
          f"zone-linked, all minimum requirements: {[x['text'] for x in linked]}")
    return out


if __name__ == "__main__":
    main()
