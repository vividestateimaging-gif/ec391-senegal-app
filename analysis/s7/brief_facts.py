"""Read the facts section 7 needs from research/policy-brief.md (T1.7), so no number is typed in a script.

Each fact is one regex over the brief. The script stops if a pattern matches zero or several times, so an
edit to the brief cannot silently change a number. For each fact it saves the captured values, the verbatim
sentence and the brief's citation tags (for example "W2 para 3.19"), which resolve to a raw file, URL and
retrieved date through the brief's Sources table and data/MANIFEST.csv (common.brief_source).

The brief cites only approved sources (WTO, UNCTAD, BCEAO, DESTA). Facts tagged N# or X# in the brief are
not used. Output: analysis/s7/facts/brief.json
Run: .venv/bin/python analysis/s7/brief_facts.py
"""
from __future__ import annotations

import re

import common as c

# key: (regex with named groups, tags whose source entries are needed)
PATTERNS: dict[str, str] = {
    # 7.1 WTO and tariffs
    "ldc": r"Senegal is one of the (?P<n_ldc>\d+) LDCs that are WTO members\. \| \[W6\]",
    "cet_bands_block": r"That tariff has five bands \[W3 ¶3\.43\]:\n(?P<block>(?:  - .+\n)+)",
    "intl_peak_def": r"The WTO counts an \"international peak\" as any rate above (?P<peak>\d+)% \[W3 Table 3\.7 notes\]",
    "bound_range": r"Senegal bound all its tariff lines at (?P<lo>\d+)% to (?P<hi>\d+)%\. The top CET band is (?P<top>\d+)%\. "
                   r"So on (?P<lines>\d+) tariff lines Senegal charges more than its WTO ceiling \[W2 ¶3\.19\]",
    "renegotiation": r"In (?P<year>\d{4}) Senegal told the WTO it reserved the right to renegotiate its tariff schedule\. "
                     r"As of (?P<asof>\d{4}) that work had not started \[W2 ¶3\.19\]",
    "stacking": r"Total protection may not go above (?P<cap>\d+)%, and only on up to (?P<share>\d+)% of tariff lines \[W3 ¶3\.42\]",
    # 7.2 and 7.3 agreements and blocs
    "cet_start": r"Its common external tariff took effect on (?P<date>\d{1,2} \w+ \d{4}) \[W3 ¶3\.40\]",
    "waemu_cu_more_advanced": r"The WTO calls WAEMU's customs union \"considerably more advanced\" than ECOWAS\. "
                              r"Unlike ECOWAS, it already has a common currency \[W3 ¶2\.6\]",
    "peg": r"Since (?P<date>\d{1,2} \w+ \d{4}) it has been fixed to the euro at (?P<rate>[\d.]+) CFA francs per euro \[B1\]",
    "no_single_market": r"The WTO says there is no real single market\. Goods do not move freely, which leads to many informal "
                        r"taxes and checkpoints on roads between member countries \[W3 ¶2\.11 to 2\.12\]",
    "ecowas_origin_practice": r"In practice, rules of origin and paperwork limit this a lot \[W3 ¶3\.48\]",
    "eco_planned": r"Single currency\.\*\* Planned, not done\. It was first targeted for (?P<first>\d{4}) \[W3 ¶2\.16\]",
    "cotonou_end": r"The one-way EU preferences under Cotonou ended on (?P<date>\d{1,2} \w+ \d{4}) \[W3 ¶2\.19 to 2\.20\]",
    "waemu_date_w3": r"The \d{4} WTO review gives (?P<date>\d{1,2} \w+ \d{4}) as the signing date instead \[W3 ¶2\.8\]",
    "eba": r"Senegal is an LDC \[W6\], so it qualifies for EBA \[W3 ¶2\.21\]",
    "eba_small_gain": r"Much of what LDCs sell the EU already enters duty-free at normal MFN rates \[W3 ¶2\.21\]",
    "pref_schemes": r"The WTO preference database lists Senegal as a beneficiary in (?P<n>\d+) scheme entries, "
                    r"(?P<n_noend>\d+) of them with no end date shown \[W5\]",
    "agoa_wto": r"The WTO still lists Senegal as an AGOA beneficiary in (?P<asof>\w+ \d{4}) \[W5\]",
    "agoa_since": r"AGOA has been in force since (?P<date>\d{1,2} \w+ \d{4}) in the WTO record \[W5\]",
    "epa_civ_gha": r"Côte d'Ivoire's own interim EPA with the EU has been in force since (?P<civ>\d{1,2} \w+ \d{4}), "
                   r"and Ghana's since (?P<gha>\d{1,2} \w+ \d{4}) \[W4\]",
    "afcfta_notified": r"Notified to the WTO on (?P<date>\d{1,2} \w+ \d{4}) \[W4\]",
    "not_gstp": r"Senegal is \*\*not\*\* a member of the Global System of Trade Preferences among developing countries \(GSTP\) \[W4\]",
    # 7.4 non-tariff measures (as of 2017)
    "no_licensing": r"Senegal told the WTO it has no import licensing regime \[W2 ¶3\.26\]",
    "freezes": r"Onion imports are usually frozen from (?P<on_from>\w+) to (?P<on_to>\w+) and potato imports from "
               r"(?P<po_from>\w+) to (?P<po_to>\w+)\. Carrots can be frozen too\. Sugar imports were restricted in "
               r"(?P<sugar>\d{4}) \[W2 ¶3\.27\]",
    "poultry_ban": r"Imports of live poultry, poultry meat and poultry products have been banned since (?P<year>\d{4}) "
                   r"under Senegal's SPS rules \[W2 ¶3\.59\]",
    "sps_not_notified": r"Most of Senegal's SPS measures had not been notified to the WTO as of (?P<asof>\d{4}) \[W2 ¶3\.59\]",
    "tci": r"A special import tax \(TCI\) applies to some foods, such as milk, fruit juices, sugar, tomatoes and wheat "
           r"flour, when the import price falls below a set level\. The WTO said this \"could be problematic\" under its "
           r"safeguard rules \[W2 ¶3\.31\]",
    # 7.5 investment treaties
    "bits_2017": r"As of (?P<asof>\d{4}), Senegal had signed (?P<signed>\d+) BITs and (?P<in_force>\d+) were in force\. "
                 r"The WTO took these counts from UNCTAD \[W2 ¶2\.28\]",
    "miga_icsid": r"Senegal belongs to the World Bank's investment guarantee agency \(MIGA\) and has signed the ICSID "
                  r"Convention \[W3 ¶2\.24\]",
    "isds_2025": r"UNCTAD reports that Senegal was one of (?P<n_words>\w+) LDCs facing new ISDS cases in (?P<year>\d{4}) "
                 r"\[U1 PDF p\.111\]",
    "afcfta_protocol_bits": r"The AfCFTA Investment Protocol says existing BITs between its parties are to be ended within "
                            r"(?P<years_words>\w+) years of the Protocol entering into force\. The Protocol then takes "
                            r"over \[U1 PDF p\.171\]",
    # 7.6 zones and investment promotion
    "zones_1970s": r"Senegal was among the early African countries with export zones, starting in the (?P<decade>\d{4})s "
                   r"\[U2 PDF p\.164\]",
    "efe": r"A (?P<year>\d{4}) law created a \"free export enterprise\" \(EFE\) status with tax breaks for exporters "
           r"\[W2 ¶2\.30 and footnote 20\]\. Firms with this status paid a reduced (?P<cit>\d+)% corporate tax rate, "
           r"against (?P<cit_normal>\d+)% normally \[W2 ¶2\.25\]\. This free zone regime expired in "
           r"(?P<expired>\w+ \d{4}) \[W2 ¶2\.33\]",
    "zesi": r"In (?P<year>\d{4}) Senegal created a Special Integrated Economic Zone \(ZESI\) near the new Blaise Diagne "
            r"airport, to be linked to Dakar by a toll highway \[W2 ¶2\.33\]\. Weak governance and being limited to one "
            r"zone held it back \[W2 ¶2\.34\]",
    "sez_law": r"A new SEZ law in (?P<month>\w+ \d{4}) \(Law (?P<law>\d{4}-\d{2})\) replaced it\. It widened the target "
               r"sectors to (?P<sectors>[^.\[]+?) \[W2 ¶2\.34\]",
    "sez_incentives": r"Approved firms can get tax and customs breaks for up to (?P<years>\d+) years\. These include "
                      r"duty-free imports of goods, raw materials and equipment, a (?P<cit>\d+)% corporate tax rate, and "
                      r"exemption from some other taxes, such as the business tax and property taxes \[W2 ¶2\.34\]",
    "diass": r"In (?P<month>\w+ \d{4}) a zone was created at Diass\. Firms there must invest at least CFAF "
             r"(?P<invest>\d+) million, create at least (?P<jobs>\d+) direct jobs in their first year, and earn at least "
             r"(?P<export>\d+)% of their turnover from exports \[W2 ¶2\.35\]",
    "zones_main_tool": r"The WTO calls the free zone and SEZ regimes Senegal's main tools for promoting exports \[W2 ¶3\.42\]",
    "unctad_broader": r"UNCTAD says most zones in Sub-Saharan Africa target low-skill, labour-intensive work such as "
                      r"garments, while Senegal's newer SEZ regime aims at a broader range of higher-value activities "
                      r"\[U2 PDF p\.164\]\. Mauritian public bodies helped develop Senegal's first industrial park "
                      r"\[U2 PDF p\.165\]",
    "code_2025": r"A new Investment Code came in (?P<year>\d{4})\. It keeps standard incentives, with their length "
                 r"depending on location\. It adds two targeted regimes\. A \"Strategic Investment Regime\" favours "
                 r"projects outside Dakar, in strategic sectors, or that export or replace imports\. In return firms take "
                 r"on duties on local skills, local inputs, quality, reporting and technology transfer\. A \"Socially "
                 r"Responsible Investment\" regime ties incentives to commitments with local authorities and to local "
                 r"development \[U1 PDF p\.191\]",
    "apix": r"APIX is Senegal's agency for investment promotion and major works \[W2 ¶2\.23, 2\.30\]",
    "apix_days": r"It grants approval under the Investment Code \(target: (?P<code_days>\d+) days\) and for free export "
                 r"enterprise status \((?P<efe_days>\d+) days\)\. It also approved firms in the ZESI \[W2 ¶2\.30, 2\.33\]",
    "digital_platform": r"UNCTAD also notes that Senegal set up a digital investment platform to make investing easier "
                        r"\[U1 PDF p\.92\]",
    # 7.7 restrictions and controversies
    "groundnut_duty": r"Since (?P<since>\w+ \d{4}) Senegal has charged an export duty on groundnuts: CFAF (?P<shell>\d+) "
                      r"per kg in the shell and CFAF (?P<shelled>\d+) per kg shelled\. The aim is to keep raw nuts for "
                      r"local oil mills and stop subsidized inputs from leaking abroad \[W2 ¶3\.38\]",
    "scrap_ban": r"Exports of scrap metal have been banned since (?P<since>\w+ \d{4}), to keep supply for local industry "
                 r"\[W2 ¶3\.39\]",
    "phosphate": r"The (?P<code>\d{4}) Mining Code charges a (?P<raw>\d+)% royalty on raw phosphate rock but only "
                 r"(?P<acid>[\d.]+)% on processed phosphoric acid, to reward processing at home \[U1 PDF p\.138\] "
                 r"\[W2 Table 4\.8\]\. UNCTAD links this to a shift toward exporting phosphoric acid\. In "
                 r"(?P<ref_year>\d{4}) Senegal began charging phosphate rock royalties on the higher of an index-linked "
                 r"reference price or the declared sale price \[U1 PDF p\.138\]",
    "petroleum_code": r"In (?P<month>\w+ \d{4}) Senegal changed its petroleum code to \"reinforce the preservation of "
                      r"national interests and local content\" \[U2 PDF p\.101\]",
    "fisheries_code": r"The (?P<year>\d{4}) Maritime Fisheries Code requires a licence for industrial fishing, puts a "
                      r"government observer on every foreign industrial vessel, and bans monofilament nets "
                      r"\[W2 ¶4\.23, 4\.27\]",
    "mining_state_share": r"Under the (?P<code>\d{4}) Mining Code the state gets a free (?P<free>\d+)% stake in every "
                          r"mining company and can negotiate up to (?P<more>\d+)% more, paid for \[W2 ¶4\.31\]",
}

WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}


def cites(sentence: str) -> list[str]:
    """Citation brackets inside the matched sentence, ¶ written as 'para'."""
    out = []
    for b in re.findall(r"\[([WDBU]\d+[^\]]*)\]", sentence):
        out.append(b.replace("¶", "para "))
    return out


def tags(sentence: str) -> list[str]:
    return sorted(set(re.findall(r"\[([WDBU]\d+)", sentence)))


def short_name(tag: str) -> str:
    """Plain short name of a brief source, with the year read from its title."""
    t = c.brief_source_table()[tag]["title"]
    years = re.findall(r"(?:19|20)\d{2}", t)
    yr = years[-1] if years else ""
    if t.startswith("WTO Trade Policy Review") and "Senegal" in t:
        return f"WTO Trade Policy Review ({yr}), Senegal annex"
    if t.startswith("WTO Trade Policy Review"):
        return f"WTO Trade Policy Review ({yr}), WAEMU report"
    if t.startswith("WTO Regional Trade Agreements"):
        return "WTO Regional Trade Agreements database"
    if t.startswith("WTO Preferential Trade Arrangements"):
        return "WTO Preferential Trade Arrangements database"
    if t.startswith("WTO, least-developed"):
        return "WTO list of least developed countries"
    if t.startswith("WTO, \"Senegal and the WTO\""):
        return "WTO member page for Senegal"
    if t.startswith("UNCTAD, World Investment Report"):
        return f"UNCTAD World Investment Report {yr}"
    if t.startswith("BCEAO, \"Chronologie"):
        return "BCEAO chronology"
    if t.startswith("BCEAO, \"Histoire"):
        return "BCEAO, history of the CFA franc"
    if t.startswith("BCEAO"):
        return "BCEAO"
    if t.startswith("DESTA"):
        return "DESTA"
    return t


def cite_text(cite: str) -> str:
    """'W2 para 3.19' -> 'WTO Trade Policy Review (2017), Senegal annex, para 3.19'."""
    m = re.match(r"([WDBU]\d+)\s*(.*)$", cite)
    tag, rest = m.group(1), m.group(2).strip()
    return short_name(tag) + (f", {rest}" if rest else "")


def main() -> dict:
    text = c.brief_text()
    out = {"_source": "research/policy-brief.md (T1.7), regex extraction by analysis/s7/brief_facts.py", "facts": {}}
    for key, pat in PATTERNS.items():
        hits = list(re.finditer(pat, text))
        if len(hits) != 1:
            raise ValueError(f"brief fact {key!r}: pattern matched {len(hits)} times, expected 1")
        m = hits[0]
        sentence = m.group(0).strip()
        vals = {k: v for k, v in m.groupdict().items() if k != "block"}
        for k, v in list(vals.items()):
            if k.endswith("_words"):
                if v.lower() not in WORDS:
                    raise ValueError(f"{key}: cannot read number word {v!r}")
                vals[k[:-6]] = WORDS[v.lower()]
        rec = {"values": vals, "quote": sentence, "cites": cites(sentence), "tags": tags(sentence)}
        rec["cite_text"] = [cite_text(x) for x in rec["cites"]]
        if key == "cet_bands_block":
            bands = []
            for line in m.group("block").splitlines():
                b = re.match(r"\s+- (\d+)% for (.+)$", line)
                if not b:
                    raise ValueError(f"cet band line not understood: {line!r}")
                bands.append({"rate": int(b.group(1)), "goods": b.group(2).strip().strip('"')})
            rec["values"] = {"bands": bands}
        out["facts"][key] = rec
    out["sources"] = {}
    used = sorted({t for f in out["facts"].values() for t in f["tags"]})
    for tg in used:
        s = c.brief_source(tg)
        yrs = re.findall(r"(?:19|20)\d{2}", c.brief_source_table()[tg]["title"])
        out["sources"][tg] = {"short": short_name(tg), "year": yrs[-1] if yrs else None, **s}
    c.write_facts("brief", out)
    print(f"brief facts: {len(out['facts'])} read, sources {used}")
    return out


if __name__ == "__main__":
    main()
