"""r5 s4 HS4: s4-rca-shift-hs4, s4-top5-rca-hs4, s4-chapter-detail (BACI clean trade_world_hs4.parquet, trade_sen_hs6.parquet)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s4_hs4")
BACI = "BACI clean (trade_world_hs4.parquet, trade_sen_hs6.parquet)"
w4 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs4.parquet"))
wt = w4[w4.is_world_total].pivot_table(index="year", columns="hs4", values="export_value_kusd", aggfunc="sum").fillna(0)
ex = w4[~w4.is_world_total].pivot_table(index=["exporter_iso3", "year"], columns="hs4", values="export_value_kusd", aggfunc="sum").fillna(0)
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
W = w2[w2.is_world_total].groupby("year").export_value_kusd.sum()  # world total over all chapters


def rca4(iso, y):
    x = ex.loc[(iso, y)]
    return ((x / x.sum()) / (wt.loc[y] / W[y])).fillna(0)


def share4(iso, y):
    x = ex.loc[(iso, y)]
    return 100 * x / x.sum()


chk = abs(wt.loc[2023].sum() / W[2023] - 1)
L.add("s4 HS4 / world HS4 totals sum to the world HS2 total (2023)", "consistent", f"relative gap {chk:.2e}", BACI, chk < 1e-6)
r = {y: rca4("SEN", y) for y in (2013, 2014, 2023, 2024)}
s = {y: share4("SEN", y) for y in (2013, 2014, 2023, 2024)}


def direction(a, b):
    if a < 1 <= b:
        return "New advantage"
    if a >= 1 > b:
        return "Advantage lost"
    if b >= 1.25 * a:
        return "Rising"
    if b <= 0.8 * a:
        return "Falling"
    return "Stable"


eq = lambda a, b: close(a, b, rel=0.006) or close(a, b, dec=2)
c = chart("s4-rca-shift-hs4")
bad = []
for row in c["data"]["rows"]:
    h = row[0].split()[1]
    der = [round(r[2013].get(h, 0), 6), round(r[2023].get(h, 0), 2), round(r[2024].get(h, 0), 2), round(s[2023].get(h, 0), 1), direction(r[2013].get(h, 0), r[2023].get(h, 0))]
    if not (eq(row[3], r[2013].get(h, 0)) and eq(row[4], r[2023].get(h, 0)) and eq(row[5], r[2024].get(h, 0)) and close(row[6], s[2023].get(h, 0), dec=1) and row[7] == der[4]):
        bad.append((h, row[3:8], der))
L.add("s4-rca-shift-hs4 / 29 rows (RCA 2013, 2023, 2024, share 2023, direction)", "29 rows", bad or "all equal", BACI, not bad)
elig = {h for h in r[2023].index if max(r[2013].get(h, 0), r[2023].get(h, 0), r[2024].get(h, 0)) > 1}
listed = {h for h in elig if max(s[2013].get(h, 0), s[2023].get(h, 0), s[2024].get(h, 0)) >= 1}
shown = {row[0].split()[1] for row in c["data"]["rows"]}
cnt = {y: int((r[y] > 1).sum()) for y in (2013, 2023, 2024)}
cov = {y: round(s[y][r[y] > 1].sum(), 1) for y in (2013, 2023, 2024)}
L.add("s4-rca-shift-hs4 note / 145, 127, 119 headings >1 covering 92, 93, 93%; 175 smaller left out; listed set", "145, 127, 119; 92, 93, 93; 175",
      f"{cnt}; {cov}; {len(elig - listed)} left out; listed set equal: {listed == shown}", BACI,
      cnt == {2013: 145, 2023: 127, 2024: 119} and all(close(v, cov[y], dec=0) for y, v in {2013: 92, 2023: 93, 2024: 93}.items()) and len(elig - listed) == 175 and listed == shown)
labels = [row[7] for row in c["data"]["rows"]]
rose25 = [row[0].split()[1] for row in c["data"]["rows"] if r[2023].get(row[0].split()[1], 0) >= 1.25 * r[2013].get(row[0].split()[1], 0)]
fell20 = [row[0].split()[1] for row in c["data"]["rows"] if r[2023].get(row[0].split()[1], 0) <= 0.8 * r[2013].get(row[0].split()[1], 0)]
L.add("s4-rca-shift-hs4 takeaway / 'Of the 29 industries in the table, 8 rose by a quarter or more and 13 fell by a fifth or more'", "8 and 13",
      f"labels: Rising {labels.count('Rising')}, New advantage {labels.count('New advantage')}, Falling {labels.count('Falling')}, Advantage lost {labels.count('Advantage lost')}, Stable {labels.count('Stable')}. "
      f"By the stated thresholds {len(rose25)} rose by a quarter or more ({rose25}) and {len(fell20)} fell by a fifth or more ({fell20})",
      BACI, len(rose25) == 8 and len(fell20) == 13,
      "The 8 and 13 count only the rows labelled Rising and Falling. The 2 new advantages also rose by far more than a quarter and the 3 lost advantages fell by more than a fifth.")
# top 5 HS4 2024
c = chart("s4-top5-rca-hs4")
big = [h for h in r[2024].index if s[2024].get(h, 0) >= 1]
top5 = sorted(big, key=lambda h: r[2024][h], reverse=True)[:5]
wa = [i for i in set(ex.index.get_level_values(0))]
bad = []
for row, h in zip(c["data"]["rows"], top5):
    vals = {iso: (rca4(iso, 2024).get(h, 0) if (iso, 2024) in ex.index else 0) for iso in wa}
    rk = rank_of(vals, "SEN", True)
    if not (row[1].split()[1] == h and eq(row[4], r[2024][h]) and eq(row[5], r[2023].get(h, 0)) and eq(row[6], r[2014].get(h, 0)) and close(row[7], s[2024][h], dec=1) and row[8] == f"{rk[0]} of {rk[1]}"):
        bad.append((row[1], row[4:9], h, round(r[2024][h], 2), round(r[2023].get(h, 0), 2), round(r[2014].get(h, 0), 2), round(s[2024][h], 1), rk))
L.add("s4-top5-rca-hs4 / 5 rows (heading, RCA 2024/2023/2014, share, rank among 15 West African exporters)", "5 rows", bad or f"all equal; exporters in HS4 file: {len(wa)}", BACI, not bad and len(wa) == 15)
top_all = r[2024].sort_values(ascending=False)
pos6704 = sorted(big, key=lambda h: r[2024][h], reverse=True).index("6704") + 1
L.add("s4-top5-rca-hs4 note / HS 5506 RCA 392.1 at 0.6% above the floor; five together 17.8%; HS 6704 8th (RCA 70.26, 1.2%)", "392.1, 0.6, 17.8, 8th, 70.26, 1.2",
      f"{r[2024]['5506']:.1f}, {s[2024]['5506']:.2f}, {sum(s[2024][h] for h in top5):.2f}, {pos6704}th among headings >=1% (overall position {list(top_all.index).index('6704')+1}), {r[2024]['6704']:.2f}, {s[2024]['6704']:.2f}",
      BACI, close(392.1, r[2024]["5506"], dec=1) and close(0.6, s[2024]["5506"], dec=1) and close(17.8, sum(s[2024][h] for h in top5), dec=1) and list(top_all.index).index("6704") + 1 == 8 and close(70.26, r[2024]["6704"], dec=2) and close(1.2, s[2024]["6704"], dec=1),
      "'8th on RCA alone' = position among all headings with no share floor (8th). Among headings of at least 1% of exports it is 7th (behind HS 2104 Soups at 105.86).")
# chapter detail (2023)
x23 = ex.loc[("SEN", 2023)]
c = chart("s4-chapter-detail")
bad = []
for row in c["data"]["rows"]:
    ch = row[0].split()[1]
    sub = x23[[h for h in x23.index if h[:2] == ch]]
    lead = sub.idxmax()
    if not (row[3].split()[1] == lead and close(row[5], 100 * sub[lead] / sub.sum(), dec=1) and close(row[2], 100 * sub.sum() / x23.sum(), dec=1)):
        bad.append((ch, row[2:6], lead, round(100 * sub[lead] / sub.sum(), 1), round(100 * sub.sum() / x23.sum(), 1)))
L.add("s4-chapter-detail / 9 rows (leading heading, its share of the chapter, chapter share)", "9 rows", bad or "all equal", BACI, not bad)
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
lines = {}
for y in (2023, 2024):
    d = hs6[(hs6.flow == "export") & (hs6.year == y) & (hs6.hs2 == "67")]
    h6704 = d[d.hs4 == "6704"]
    lines[y] = (round(100 * h6704.value_kusd.sum() / d.value_kusd.sum(), 1), round(100 * h6704[h6704.hs6 == "670419"].value_kusd.sum() / h6704.value_kusd.sum(), 1),
                round(100 * h6704[h6704.hs6 == "670420"].value_kusd.sum() / h6704.value_kusd.sum(), 2))
L.add("s4 notes / HS 67: 99% is heading 6704; 98% (2023) and 97% (2024) of it is line 670419; 0.1% (2023) and 0.4% (2024) is 670420", "99, 98, 0.1; 97, 0.4", lines, "BACI clean trade_sen_hs6.parquet",
      close(99, lines[2023][0], dec=0) and close(98, lines[2023][1], dec=0) and close(0.1, lines[2023][2], dec=1) and close(97, lines[2024][1], dec=0) and close(0.4, lines[2024][2], dec=1))
L.dump()
