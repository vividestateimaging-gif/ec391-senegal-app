"""r2 T5.1: section 2 macro charts re-derived from data/raw/wdi. Writes reviews/wave5/scratch/r2_results_s2_macro.csv."""
import sys
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from r2_lib import *

R = []


def rec(where, what, shown, derived, raw, ok, note=''):
    R.append(dict(where=where, what=what, shown=shown, derived=derived, raw=raw, match='match' if ok else 'MISMATCH', note=note))


eco = economies(); ss = ssa()
gdp = wdi_wide('NY.GDP.MKTP.CD'); ppp = wdi_wide('NY.GDP.MKTP.PP.CD')
pc = wdi_wide('NY.GDP.PCAP.CD'); pcp = wdi_wide('NY.GDP.PCAP.PP.CD')
gr = wdi_wide('NY.GDP.MKTP.KD.ZG'); kd = wdi_wide('NY.GDP.MKTP.KD'); pkd = wdi_wide('NY.GDP.PCAP.KD')
fx = wdi_wide('PA.NUS.FCRF'); pop = wdi_wide('SP.POP.TOTL')


def chk_series(cid, table, scale=1.0, key_map=None):
    c = chart(cid); bad = []; n = 0
    for s in c['data']['series']:
        iso = s['iso3']
        if key_map:
            tab = key_map[s['name']]
        else:
            tab = table
        tr = (tab.loc[iso] / scale).dropna().to_dict()
        o = []
        compare_series(s['x'], s['y'], tr, iso, o)
        n += o[-1]['n']
        if o[-1]['bad']:
            bad.append((s['name'], o[-1]['examples'][:3]))
    rec(cid, f'all plotted values ({n})', f'{n} values', f'{len(bad)} series differ', 'data/raw/wdi', not bad, str(bad))


def ranks(tab, year, iso='SEN', higher=True):
    v = tab[year].dropna(); v = v[v.index.isin(eco)]
    g = rank_of(v.to_dict(), iso, higher)
    r = rank_of(v[v.index.isin(ss)].to_dict(), iso, higher)
    return g, r


chk_series('s2-gdp-levels', None, 1e9, key_map={'GDP, current US$': gdp, 'GDP, PPP (current international $)': ppp})
chk_series('s2-gdp-peers', gdp, 1e9)
chk_series('s2-gdp-per-capita-usd', pc)
chk_series('s2-gdp-per-capita-ppp', pcp)
chk_series('s2-real-growth', gr)

s25 = gdp.loc['SEN', 2025]; s05 = gdp.loc['SEN', 2005]; p25 = ppp.loc['SEN', 2025]
rec('s2-gdp-levels/home', 'GDP 2025 bn US$', 37.0, round(s25 / 1e9, 3), 'NY.GDP.MKTP.CD', round(s25 / 1e9, 1) == 37.0)
rec('s2-gdp-levels', 'GDP 2025/2005', 3.4, round(s25 / s05, 3), 'NY.GDP.MKTP.CD', round(s25 / s05, 1) == 3.4)
rec('s2-gdp-levels', 'GDP PPP 2025 bn', 103.4, round(p25 / 1e9, 3), 'NY.GDP.MKTP.PP.CD', round(p25 / 1e9, 1) == 103.4)
rec('s2-gdp-levels', 'PPP / US$ 2025', 2.8, round(p25 / s25, 3), 'derived', round(p25 / s25, 1) == 2.8)
yrs = [y for y in range(2006, 2026) if gdp.loc['SEN', y] < gdp.loc['SEN', y - 1] and gr.loc['SEN', y] > 0]
fxw = [y for y in yrs if fx.loc['SEN', y] > fx.loc['SEN', y - 1]]
rec('s2-gdp-levels', 'years $ GDP fell while real grew', '2009, 2010, 2012, 2015', yrs, 'NY.GDP.MKTP.CD, NY.GDP.MKTP.KD.ZG', yrs == [2009, 2010, 2012, 2015])
rec('s2-gdp-levels', 'in each, CFA lost value vs US$', 'all 4', fxw, 'PA.NUS.FCRF', fxw == yrs)

g, r = ranks(gdp, 2024)
rec('s2-gdp-peers/home', 'GDP rank 2024', '109 of 200; 14 of 46', f'{g[0]} of {g[1]}; {r[0]} of {r[1]}', 'NY.GDP.MKTP.CD', g == (109, 200) and r == (14, 46))
n25 = len(gdp[2025].dropna()[lambda v: v.index.isin(eco)])
rec('s2-gdp-peers', 'economies with GDP 2025', 186, n25, 'NY.GDP.MKTP.CD', n25 == 186)
for iso, shown, kind in [('CIV', 37, 'pct'), ('GHA', 32, 'pct'), ('MLI', 1.2, 'x')]:
    v = s25 / gdp.loc[iso, 2025]
    val = round(v * 100) if kind == 'pct' else round(v, 1)
    rec('s2-gdp-peers', f'SEN GDP vs {iso} 2025', shown, round(v, 4), 'NY.GDP.MKTP.CD', val == shown)

rec('s2-gdp-per-capita-usd/home', 'GDP pc 2025', 1955, round(pc.loc['SEN', 2025], 2), 'NY.GDP.PCAP.CD', round(pc.loc['SEN', 2025]) == 1955)
rec('s2-gdp-per-capita-usd', 'SSA GDP pc 2025', 1673, round(pc.loc['SSF', 2025], 2), 'NY.GDP.PCAP.CD', round(pc.loc['SSF', 2025]) == 1673)
above = [y for y in range(2005, 2026) if pc.loc['SEN', y] > pc.loc['SSF', y]]
since = min(y for y in above if all(pc.loc['SEN', z] > pc.loc['SSF', z] for z in range(y, 2026)))
rec('s2-gdp-per-capita-usd', 'above SSA every year since', 2023, since, 'NY.GDP.PCAP.CD', since == 2023, f'years above: {above}')
g, r = ranks(pc, 2024)
rec('s2-gdp-per-capita-usd', 'GDP pc rank 2024', '168 of 200; 20 of 46', f'{g[0]} of {g[1]}; {r[0]} of {r[1]}', 'NY.GDP.PCAP.CD', g == (168, 200) and r == (20, 46))

rec('s2-gdp-per-capita-ppp/home', 'GDP pc PPP 2025', 5463, round(pcp.loc['SEN', 2025], 2), 'NY.GDP.PCAP.PP.CD', round(pcp.loc['SEN', 2025]) == 5463)
q = pcp.loc['SEN', 2025] / pcp.loc['SSF', 2025] * 100
rec('s2-gdp-per-capita-ppp', 'PPP pc as % SSA 2025', 94, round(q, 2), 'NY.GDP.PCAP.PP.CD', round(q) == 94)
order = {i: pcp.loc[i, 2025] for i in ['SEN', 'CIV', 'GHA', 'MLI']}
rec('s2-gdp-per-capita-ppp', 'above MLI, below CIV and GHA 2025', 'yes', str({k: round(v) for k, v in order.items()}), 'NY.GDP.PCAP.PP.CD', order['MLI'] < order['SEN'] < min(order['CIV'], order['GHA']))
g, r = ranks(pcp, 2024)
rec('s2-gdp-per-capita-ppp/home', 'GDP pc PPP rank 2024', '160 of 195; 20 of 46', f'{g[0]} of {g[1]}; {r[0]} of {r[1]}', 'NY.GDP.PCAP.PP.CD', g == (160, 195) and r == (20, 46))
v24 = pcp[2024].dropna(); v24 = v24[v24.index.isin(eco)]
v25 = pcp[2025].dropna(); v25 = v25[v25.index.isin(eco)]
missing = [i for i in v24.index if i not in v25.index]
richer = [i for i in missing if v24[i] > v24['SEN']]
rec('s2-gdp-per-capita-ppp', 'economies with PPP pc 2025 / missing 2025 / of which richer', '185; 10; 9', f'{len(v25)}; {len(missing)}; {len(richer)}', 'NY.GDP.PCAP.PP.CD', (len(v25), len(missing), len(richer)) == (185, 10, 9))


def cagr(tab, iso, a, b):
    return ((tab.loc[iso, b] / tab.loc[iso, a]) ** (1 / (b - a)) - 1) * 100


rec('s2-real-growth/home', 'avg real growth 2005-2025 SEN', 4.4, round(cagr(kd, 'SEN', 2005, 2025), 3), 'NY.GDP.MKTP.KD', round(cagr(kd, 'SEN', 2005, 2025), 1) == 4.4)
rec('s2-real-growth/home', 'avg real growth 2005-2025 SSA', 3.5, round(cagr(kd, 'SSF', 2005, 2025), 3), 'NY.GDP.MKTP.KD', round(cagr(kd, 'SSF', 2005, 2025), 1) == 3.5)
rec('s2-real-growth', 'avg 2005-2015 SEN', 3.5, round(cagr(kd, 'SEN', 2005, 2015), 3), 'NY.GDP.MKTP.KD', round(cagr(kd, 'SEN', 2005, 2015), 1) == 3.5)
rec('s2-real-growth', 'avg 2015-2025 SEN', 5.4, round(cagr(kd, 'SEN', 2015, 2025), 3), 'NY.GDP.MKTP.KD', round(cagr(kd, 'SEN', 2015, 2025), 1) == 5.4)
rec('s2-real-growth/home', 'avg per person growth 2005-2025', 1.7, round(cagr(pkd, 'SEN', 2005, 2025), 3), 'NY.GDP.PCAP.KD', round(cagr(pkd, 'SEN', 2005, 2025), 1) == 1.7)
rec('s2-macro-ranks', 'SSA per person growth 2005-2025', 0.8, round(cagr(pkd, 'SSF', 2005, 2025), 3), 'NY.GDP.PCAP.KD', round(cagr(pkd, 'SSF', 2005, 2025), 1) == 0.8)
rec('s2-real-growth', 'population growth about', 2.6, round(cagr(pop, 'SEN', 2005, 2025), 3), 'SP.POP.TOTL', round(cagr(pop, 'SEN', 2005, 2025), 1) == 2.6)
both = kd[[2005, 2025]].dropna(); both = both[both.index.isin(eco)]
avg = ((both[2025] / both[2005]) ** (1 / 20) - 1)
g = rank_of(avg.to_dict(), 'SEN'); r = rank_of(avg[avg.index.isin(ss)].to_dict(), 'SEN')
rec('s2-real-growth/home', 'avg growth rank', '45 of 183; 17 of 46', f'{g[0]} of {g[1]}; {r[0]} of {r[1]}', 'NY.GDP.MKTP.KD', g == (45, 183) and r == (17, 46))
bp = pkd[[2005, 2025]].dropna(); bp = bp[bp.index.isin(eco)]
avgp = ((bp[2025] / bp[2005]) ** (1 / 20) - 1)
g = rank_of(avgp.to_dict(), 'SEN'); r = rank_of(avgp[avgp.index.isin(ss)].to_dict(), 'SEN')
rec('s2-macro-ranks', 'avg per person growth rank', '89 of 183; 21 of 46', f'{g[0]} of {g[1]}; {r[0]} of {r[1]}', 'NY.GDP.PCAP.KD', g == (89, 183) and r == (21, 46))
g, r = ranks(gr, 2025)
rec('s2-macro-ranks', 'growth 2025 and rank', '6.7 (SSA 4.1); 20 of 186; 7 of 46', f"{gr.loc['SEN', 2025]:.2f} (SSA {gr.loc['SSF', 2025]:.2f}); {g[0]} of {g[1]}; {r[0]} of {r[1]}", 'NY.GDP.MKTP.KD.ZG', round(gr.loc['SEN', 2025], 1) == 6.7 and round(gr.loc['SSF', 2025], 1) == 4.1 and g == (20, 186) and r == (7, 46))
# table rows 2024 levels
mr = chart('s2-macro-ranks')['data']['rows']
vals = {'GDP, billions of current US$': (gdp, 1e9, 1), 'GDP, PPP, billions of current international $': (ppp, 1e9, 1),
        'GDP per capita, current US$': (pc, 1, 0), 'GDP per capita, PPP, current international $': (pcp, 1, 0)}
for row in mr:
    if row[0] in vals:
        tab, sc, d = vals[row[0]]
        sv = round(tab.loc['SEN', 2024] / sc, d); av = round(tab.loc['SSF', 2024] / sc, d)
        g, r = ranks(tab, 2024)
        fmt = (lambda x: f'{x:,.1f}') if d == 1 else (lambda x: f'{x:,.0f}')
        ok = row[2] == fmt(sv) and row[3] == fmt(av) and row[4] == f'{g[0]} of {g[1]}' and row[5] == f'{r[0]} of {r[1]}'
        rec('s2-macro-ranks', row[0] + ' 2024', f'{row[2]}; {row[3]}; {row[4]}; {row[5]}', f'{fmt(sv)}; {fmt(av)}; {g[0]} of {g[1]}; {r[0]} of {r[1]}', 'WDI', ok)
    if row[0].startswith('Real GDP growth, average'):
        ok = row[2] == '4.4' and row[3] == '3.5'
        rec('s2-macro-ranks', 'avg growth row', f'{row[2]}; {row[3]}', f"{cagr(kd, 'SEN', 2005, 2025):.2f}; {cagr(kd, 'SSF', 2005, 2025):.2f}", 'NY.GDP.MKTP.KD', ok)
    if row[0].startswith('Real GDP per capita growth'):
        ok = row[2] == '1.7' and row[3] == '0.8'
        rec('s2-macro-ranks', 'avg pc growth row', f'{row[2]}; {row[3]}', f"{cagr(pkd, 'SEN', 2005, 2025):.2f}; {cagr(pkd, 'SSF', 2005, 2025):.2f}", 'NY.GDP.PCAP.KD', ok)

df = pd.DataFrame(R)
df.to_csv('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r2_results_s2_macro.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 110); pd.set_option('display.max_rows', 500)
print(df[['where', 'what', 'shown', 'derived', 'match']].to_string())
print(df[df.match != 'match'][['where', 'what', 'shown', 'derived', 'note']].to_string())
