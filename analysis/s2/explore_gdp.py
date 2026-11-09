"""Coverage of the GDP measures by year (N of economies, aggregates dropped) and Senegal's values.

Prints only. Run: .venv/bin/python analysis/s2/explore_gdp.py
"""
import common as c

g = c.load("macro_gdp.csv")
agg = c.aggregate_isos()
ssa = c.ssa_isos()
for code in ["NY.GDP.MKTP.CD", "NY.GDP.MKTP.PP.CD", "NY.GDP.PCAP.CD", "NY.GDP.PCAP.PP.CD",
             "NY.GDP.MKTP.KD", "NY.GDP.PCAP.KD", "NY.GDP.MKTP.KD.ZG", "NY.GDP.PCAP.KD.ZG"]:
    s = c.series(g, code)
    s = s[~s["iso3"].isin(agg)]
    n = s.groupby("year")["iso3"].count()
    nssa = s[s["iso3"].isin(ssa)].groupby("year")["iso3"].count()
    print(code, "N by year (last 6):", n.tail(6).to_dict(), "SSA:", nssa.tail(6).to_dict())

pc = c.wide(g, "NY.GDP.PCAP.PP.CD")
pc = pc[~pc.index.isin(agg)]
miss = pc[pc[2024].notna() & pc[2025].isna()]
print("Have PPP per capita in 2024 but not 2025:", len(miss))
print(miss[[2024]].sort_values(2024, ascending=False).round(0).to_dict()[2024])
sen25 = pc.loc["SEN", 2025]
print("of those, richer than SEN's 2025 level:", int((miss[2024] > sen25).sum()))
usd = c.wide(g, "NY.GDP.MKTP.CD")
usd = usd[~usd.index.isin(agg)]
m2 = usd[usd[2024].notna() & usd[2025].isna()]
print("GDP USD 2024 not 2025, larger than SEN 2025:", int((m2[2024] > usd.loc["SEN", 2025]).sum()), "of", len(m2))
print("SSA economies with no GDP at all:", sorted(ssa - set(usd.dropna(how="all").index)))

w = {code: c.wide(g, code) for code in ["NY.GDP.MKTP.CD", "NY.GDP.MKTP.PP.CD", "NY.GDP.PCAP.CD",
                                         "NY.GDP.PCAP.PP.CD", "NY.GDP.MKTP.KD.ZG", "NY.GDP.PCAP.KD.ZG"]}
for iso in ["SEN", "CIV", "GHA", "MLI", "SSF"]:
    print(iso)
    for code, df in w.items():
        row = df.loc[iso] if iso in df.index else None
        if row is not None:
            print("  ", code, {y: round(v, 2) if v < 1e6 else round(v / 1e9, 2) for y, v in row.items() if y >= 2005})
