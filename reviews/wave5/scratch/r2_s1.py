"""r2 T5.1: independent re-derivation of section 1 numbers from data/raw. Read-only; writes only
reviews/wave5/scratch/r2_results_s1.csv."""
import sys, json, re
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from r2_lib import *

R = []


def rec(where, what, shown, derived, raw, ok, note=''):
    R.append(dict(where=where, what=what, shown=shown, derived=derived, raw=raw, match='match' if ok else 'MISMATCH', note=note))


eco = economies(); ss = ssa(); wbe = wb_economies()
print('economies', len(eco), 'wb economies', len(wbe), 'ssa', len(ss))

# ---------- population ----------
pop = wdi_wide('SP.POP.TOTL')
p25 = pop[2025].dropna()
p25e = p25[p25.index.isin(eco)]
sen25 = p25['SEN']; sen60 = pop.loc['SEN', 1960]
r_w, n_w = rank_of(p25e.to_dict(), higher_better=True)
r_r, n_r = rank_of(p25e[p25e.index.isin(ss)].to_dict(), higher_better=True)
raw_pop = 'data/raw/wdi/SP.POP.TOTL/API_SP.POP.TOTL_*.csv'
rec('s1-facts-table/home', 'population 2025 (million)', 18.9, round(sen25 / 1e6, 2), raw_pop, round(sen25 / 1e6, 1) == 18.9, f'{sen25:,.0f}')
rec('s1-facts-table', 'population 1960 (million)', 3.3, round(sen60 / 1e6, 3), raw_pop, round(sen60 / 1e6, 1) == 3.3)
rec('s1-facts-table', 'population multiple 2025/1960', 5.7, round(sen25 / sen60, 3), raw_pop, round(sen25 / sen60, 1) == 5.7)
rec('s1-facts-table/home', 'population rank world 2025', '68 of 217', f'{r_w} of {n_w}', raw_pop, (r_w, n_w) == (68, 217))
rec('s1-facts-table/home', 'population rank SSA 2025', '22 of 48', f'{r_r} of {n_r}', raw_pop, (r_r, n_r) == (22, 48))
rec('s1 note', 'WDI population 2025 exact', '18,931,966', f'{sen25:,.0f}', raw_pop, round(sen25) == 18931966)


def t16(code):
    j = json.load(open(f'{ROOT}/data/raw/wdi/T1.6/SEN_{code}.json'))
    return {int(r['date']): r['value'] for r in j[1] if r['value'] is not None}


srf = t16('AG.SRF.TOTL.K2'); lnd = t16('AG.LND.TOTL.K2'); urb = t16('SP.URB.TOTL.IN.ZS')
rec('s1-facts-table/home', 'surface area km2 (2024)', 196710, srf[2024], 'data/raw/wdi/T1.6/SEN_AG.SRF.TOTL.K2.json', srf[2024] == 196710)
rec('s1-facts-table', 'land area km2 (2024)', 192530, lnd[2024], 'data/raw/wdi/T1.6/SEN_AG.LND.TOTL.K2.json', lnd[2024] == 192530)
dens = pop.loc['SEN', 2024] / lnd[2024]
rec('s1-facts-table', 'density per km2 land 2024', 96, round(dens, 2), 'SP.POP.TOTL + AG.LND.TOTL.K2', round(dens) == 96)
rec('s1-facts-table', 'urban share 2025 %', 55.8, urb.get(2025), 'data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json', round(urb.get(2025, -1), 1) == 55.8)
rec('s1-facts-table', 'urban share 1960 %', 22.6, urb.get(1960), 'data/raw/wdi/T1.6/SEN_SP.URB.TOTL.IN.ZS.json', round(urb.get(1960, -1), 1) == 22.6)
# T1.6 pop json vs bulk csv
tp = t16('SP.POP.TOTL')
rec('s1 cross', 'T1.6 json pop 2025 = bulk csv', sen25, tp.get(2025), 'data/raw/wdi/T1.6/SEN_SP.POP.TOTL.json', tp.get(2025) == sen25)

# ---------- income per person ----------
gpc = wdi_wide('NY.GDP.PCAP.KD')
s = gpc.loc['SEN'].dropna()
c = chart('s1-income-timeline'); ser = series(c)['Senegal']
out = []
bad = compare_series(ser['x'], ser['y'], s.to_dict(), 's1-income-timeline SEN', out)
rec('s1-income-timeline', 'series NY.GDP.PCAP.KD SEN 1960-2025 (66 values)', f"{len(ser['y'])} values", f"{out[-1]['bad']} differ", 'data/raw/wdi/NY.GDP.PCAP.KD', out[-1]['bad'] == 0, str(out[-1]['examples']))
v60, v25 = s[1960], s[2025]
mn_y = int(s.loc[:2025].idxmin()); mn = s.min()
rec('s1-income-timeline/home', '2025 vs 1960 %', 37, round((v25 / v60 - 1) * 100, 2), 'NY.GDP.PCAP.KD', round((v25 / v60 - 1) * 100) == 37)
rec('s1-income-timeline', '1960 level', 1151, round(v60, 2), 'NY.GDP.PCAP.KD', round(v60) == 1151)
rec('s1-income-timeline', '2025 level', 1582, round(v25, 2), 'NY.GDP.PCAP.KD', round(v25) == 1582)
rec('s1-income-timeline/home', 'low year', 1994, mn_y, 'NY.GDP.PCAP.KD', mn_y == 1994)
rec('s1-income-timeline', 'low value', 935, round(mn, 2), 'NY.GDP.PCAP.KD', round(mn) == 935)
rec('s1-income-timeline', 'low vs 1960 % below', 19, round((1 - mn / v60) * 100, 2), 'NY.GDP.PCAP.KD', round((1 - mn / v60) * 100) == 19)
above = s[s > v60]
first_above = int(above.index[(above.index > 1994)].min())
after = s.loc[first_above:]
below_after = [int(y) for y in after.index if after[y] <= v60]
since = max(below_after) + 1 if below_after else first_above
rec('s1-income-timeline/home', 'first back above 1960 after 1994', 2010, first_above, 'NY.GDP.PCAP.KD', first_above == 2010)
rec('s1-income-timeline', 'years back below after first return', '2011, 2013', below_after, 'NY.GDP.PCAP.KD', below_after == [2011, 2013])
rec('s1-income-timeline/home', 'above since', 2014, since, 'NY.GDP.PCAP.KD', since == 2014)
# was it above 1960 before 1994? check claim "stayed above its 1960 level only since 2014" consistent
pre = [int(y) for y in s.index if y < 1994 and s[y] > v60]
rec('s1-income-timeline', 'years above 1960 level before 1994 (context)', 'n/a', pre, 'NY.GDP.PCAP.KD', True, 'context only: years before 1994 also above 1960 level')

# event y values and table vs 1960
ev = {e['id']: e for e in c['events']}
evbad = [(e['id'], e['x'], e['y'], round(s[e['x']], 1)) for e in c['events'] if round(s[e['x']], 1) != e['y']]
rec('s1-income-timeline', 'event marker y values (11)', '11 values', f'{len(evbad)} differ', 'NY.GDP.PCAP.KD', not evbad, str(evbad))
t = chart('s1-timeline-events')
tb = []
for row in t['data']['rows']:
    date = row[0]; yr = int(re.findall(r'\d{4}', date)[-1])
    lvl = s[yr]; vs = (lvl / v60 - 1) * 100
    if round(lvl) != row[4] or round(vs, 1) != row[5]:
        tb.append((date, row[4], round(lvl, 1), row[5], round(vs, 2)))
rec('s1-timeline-events', 'GDP per person + vs 1960 % for 11 events (22 values)', '22 values', f'{len(tb)} differ', 'NY.GDP.PCAP.KD', not tb, str(tb))

# growth 2020, external debt 2005/2006
gr = t16('NY.GDP.MKTP.KD.ZG'); dd = t16('DT.DOD.DECT.GN.ZS')
rec('s1-timeline-events', '2020 real GDP growth %', 1.3, round(gr[2020], 3), 'data/raw/wdi/T1.6/SEN_NY.GDP.MKTP.KD.ZG.json', round(gr[2020], 1) == 1.3)
rec('s1-timeline-events', 'external debt % GNI 2005', 35, round(dd[2005], 2), 'data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json', round(dd[2005]) == 35)
rec('s1-timeline-events', 'external debt % GNI 2006', 17, round(dd[2006], 2), 'data/raw/wdi/T1.6/SEN_DT.DOD.DECT.GN.ZS.json', round(dd[2006]) == 17)
gb = wdi_wide('NY.GDP.MKTP.KD.ZG').loc['SEN']
rec('s1 cross', 'bulk NY.GDP.MKTP.KD.ZG 2020 = T1.6', round(gr[2020], 4), round(gb[2020], 4), 'data/raw/wdi/NY.GDP.MKTP.KD.ZG', abs(gb[2020] - gr[2020]) < 1e-9)

# ---------- growth decomposition ----------
gdp = (gpc.loc['SEN'] * pop.loc['SEN']).dropna()
idx_g = gdp / gdp[1960] * 100; idx_p = pop.loc['SEN'] / pop.loc['SEN', 1960] * 100; idx_pc = s / v60 * 100
g = chart('s1-growth-decomposition'); gs = series(g)
for nm, tr in [('Real GDP', idx_g), ('Population', idx_p), ('Real GDP per person', idx_pc)]:
    compare_series(gs[nm]['x'], gs[nm]['y'], tr.to_dict(), nm, out)
    rec('s1-growth-decomposition', f'index series {nm} (66)', '66 values', f"{out[-1]['bad']} differ", 'NY.GDP.PCAP.KD x SP.POP.TOTL', out[-1]['bad'] == 0, str(out[-1]['examples']))
mult_g = gdp[2025] / gdp[1960]; mult_p = pop.loc['SEN', 2025] / sen60
rec('s1-growth-decomposition', 'real GDP multiple 1960-2025', 7.8, round(mult_g, 3), 'derived', round(mult_g, 1) == 7.8)
cg = lambda m: (m ** (1 / 65) - 1) * 100
rec('s1-growth-decomposition', 'avg real GDP growth %/yr', 3.2, round(cg(mult_g), 3), 'derived', round(cg(mult_g), 1) == 3.2)
rec('s1-growth-decomposition', 'avg population growth %/yr', 2.7, round(cg(mult_p), 3), 'derived', round(cg(mult_p), 1) == 2.7)
rec('s1-growth-decomposition/s1.md', 'avg per person growth %/yr', 0.5, round(cg(v25 / v60), 3), 'derived', round(cg(v25 / v60), 1) == 0.5)
comp = np.prod([(1 + gb[y] / 100) for y in range(1961, 2026)])
rec('s1-growth-decomposition', 'compounded NY.GDP.MKTP.KD.ZG multiple', 7.79, round(comp, 4), 'data/raw/wdi/NY.GDP.MKTP.KD.ZG', round(comp, 2) == 7.79)

# ---------- phases ----------
ph = chart('s1-phases-table')
bounds = [(1960, 1979), (1979, 1993), (1993, 2013), (2013, 2023), (2023, 2025)]
pb = []
for row, (a, b) in zip(ph['data']['rows'], bounds):
    n = b - a
    gg = ((gdp[b] / gdp[a]) ** (1 / n) - 1) * 100
    pp = ((pop.loc['SEN', b] / pop.loc['SEN', a]) ** (1 / n) - 1) * 100
    pc = ((s[b] / s[a]) ** (1 / n) - 1) * 100
    end = s[b]; ch = (s[b] / s[a] - 1) * 100
    der = [round(gg, 1), round(pp, 1), round(pc, 1), round(end), round(ch, 1)]
    if der != row[3:8]:
        pb.append((row[0], row[3:8], [round(gg, 2), round(pp, 2), round(pc, 2), round(end, 1), round(ch, 2)]))
rec('s1-phases-table', 'phase growth rates, end level, change (25 values)', '25 values', f'{len(pb)} rows differ', 'NY.GDP.PCAP.KD, SP.POP.TOTL', not pb, str(pb))

# ---------- income peers ----------
ip = chart('s1-income-peers')
pbad = []
for sr in ip['data']['series']:
    tr = gpc.loc[sr['iso3']].dropna().to_dict()
    o = []
    compare_series(sr['x'], sr['y'], tr, sr['iso3'], o)
    if o[-1]['bad']:
        pbad.append((sr['iso3'], o[-1]['examples']))
    # first year check
    fy = min(k for k in tr if k >= 1960)
    if sr['x'][0] != fy:
        pbad.append((sr['iso3'], 'first year', sr['x'][0], fy))
rec('s1-income-peers', '16 series NY.GDP.PCAP.KD (1003 values)', '1003 values', f'{len(pbad)} series differ', 'data/raw/wdi/NY.GDP.PCAP.KD', not pbad, str(pbad))
ssf = gpc.loc['SSF']
rec('s1-income-peers', 'SEN/SSA 1960 %', 99, round(v60 / ssf[1960] * 100, 2), 'NY.GDP.PCAP.KD', round(v60 / ssf[1960] * 100) == 99)
rec('s1-income-peers', 'SEN/SSA 2025 %', 98, round(v25 / ssf[2025] * 100, 2), 'NY.GDP.PCAP.KD', round(v25 / ssf[2025] * 100) == 98)
rec('s1-income-peers', 'SSA gain 1960-2025 %', 39, round((ssf[2025] / ssf[1960] - 1) * 100, 2), 'NY.GDP.PCAP.KD', round((ssf[2025] / ssf[1960] - 1) * 100) == 39)
for iso, shown, y0 in [('CIV', 67, 1960), ('GHA', 105, 1960), ('MLI', 82, 1967)]:
    v = gpc.loc[iso]
    gpct = (v[2025] / v[y0] - 1) * 100
    rec('s1-income-peers', f'{iso} gain since {y0} %', shown, round(gpct, 2), 'NY.GDP.PCAP.KD', round(gpct) == shown)
# West African economies: WAEMU + ECOWAS members other than SEN (as in chart's series list)
wa = [sr['iso3'] for sr in ip['data']['series'] if sr['iso3'] not in ('SEN', 'SSF')]
with1960 = [i for i in wa if not np.isnan(gpc.loc[i].get(1960, np.nan))]
more = [i for i in with1960 if gpc.loc[i, 2025] / gpc.loc[i, 1960] > v25 / v60]
rec('s1-income-peers', 'other West African with 1960 data', 9, len(with1960), 'NY.GDP.PCAP.KD', len(with1960) == 9, ','.join(with1960))
rec('s1-income-peers', 'of them gained more than SEN', 6, len(more), 'NY.GDP.PCAP.KD', len(more) == 6, ','.join(more))
# check the West African list vs config/peers.json
peers = json.load(open(f'{ROOT}/config/peers.json'))
print('peers.json keys', list(peers.keys()))

# ---------- HDI (UNDP) ----------
h = pd.read_csv(f'{ROOT}/data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv', encoding='latin-1')
hc = h[~h.iso3.str.startswith('ZZ')].set_index('iso3')
hs = h.set_index('iso3')
raw_h = 'data/raw/undp_hdr/HDR25_Composite_indices_complete_time_series.csv'


def urank(col, iso='SEN', subset=None, higher=True):
    v = hc[col].dropna()
    if subset is not None:
        v = v[v.index.isin(subset)]
    return rank_of(v.to_dict(), iso, higher_better=higher)


r = urank('hdi_2023'); rr = urank('hdi_2023', subset=ss)
rec('s1-hdi-trend/home', 'HDI 2023', 0.530, hs.loc['SEN', 'hdi_2023'], raw_h, round(hs.loc['SEN', 'hdi_2023'], 3) == 0.53)
rec('s1-hdi-trend/home', 'SSA HDI 2023 (UNDP aggregate)', 0.568, hs.loc['ZZJ.SSA', 'hdi_2023'], raw_h, round(hs.loc['ZZJ.SSA', 'hdi_2023'], 3) == 0.568)
rec('s1-hdi-trend/home', 'HDI rank world 2023', '169 of 193', f'{r[0]} of {r[1]}', raw_h, r == (169, 193), f"UNDP published hdi_rank_2023 = {hs.loc['SEN', 'hdi_rank_2023']}")
rec('s1-hdi-trend/home', 'HDI rank SSA 2023', '27 of 48', f'{rr[0]} of {rr[1]}', raw_h, rr == (27, 48))
# do our ranks match UNDP published ranks for all?
pub = hc['hdi_rank_2023'].dropna()
ours = hc['hdi_2023'].dropna().rank(ascending=False, method='min')
diff = (pub - ours.reindex(pub.index)).abs()
rec('s1-hdi-trend', 'our HDI ranks = UNDP published ranks for all 193', '0 mismatches', f'{int((diff > 0).sum())} mismatches of {len(pub)}', raw_h, int((diff > 0).sum()) == 0 and len(pub) == 193)
for yr, shown in [(1990, '20 of 31'), (2000, '27 of 40'), (2010, '29 of 47'), (2023, '27 of 48')]:
    q = urank(f'hdi_{yr}', subset=ss)
    rec('s1-hdi-trend', f'HDI SSA rank {yr}', shown, f'{q[0]} of {q[1]}', raw_h, f'{q[0]} of {q[1]}' == shown)
d_sen = hs.loc['SEN', 'hdi_2023'] - hs.loc['SEN', 'hdi_1990']; d_ssa = hs.loc['ZZJ.SSA', 'hdi_2023'] - hs.loc['ZZJ.SSA', 'hdi_1990']
rec('s1-hdi-trend', 'SEN HDI change 1990-2023', 0.153, round(d_sen, 4), raw_h, round(d_sen, 3) == 0.153)
rec('s1-hdi-trend', 'SSA HDI change 1990-2023', 0.163, round(d_ssa, 4), raw_h, round(d_ssa, 3) == 0.163)
rec('s1-hdi-trend', 'HDI 1990 SEN', 0.377, hs.loc['SEN', 'hdi_1990'], raw_h, round(hs.loc['SEN', 'hdi_1990'], 3) == 0.377)
g90 = hs.loc['ZZJ.SSA', 'hdi_1990'] - hs.loc['SEN', 'hdi_1990']; g23 = hs.loc['ZZJ.SSA', 'hdi_2023'] - hs.loc['SEN', 'hdi_2023']
rec('s1-hdi-trend', 'gap 1990 / 2023', '0.028 / 0.038', f'{g90:.4f} / {g23:.4f}', raw_h, round(g90, 3) == 0.028 and round(g23, 3) == 0.038)
hd = chart('s1-hdi-trend'); hb = []
for sr in hd['data']['series']:
    key = 'ZZJ.SSA' if sr['iso3'] == 'SSA' else sr['iso3']
    tr = {yy: hs.loc[key, f'hdi_{yy}'] for yy in range(1990, 2024)}
    tr = {k: v for k, v in tr.items() if not pd.isna(v)}
    o = []
    compare_series(sr['x'], sr['y'], tr, key, o)
    if o[-1]['bad'] or len(sr['x']) != len(tr):
        hb.append((key, o[-1]['examples'], len(sr['x']), len(tr)))
rec('s1-hdi-trend', '16 HDI series (495 values)', '495 values', f'{len(hb)} series differ', raw_h, not hb, str(hb))

# scorecard UNDP rows
for col, lab, shown_v, shown_r, shown_rr, ssa_v in [('le_2023', 'UNDP life exp 2023', 68.7, '138 of 195', '6 of 48', None),
                                                     ('eys_2023', 'expected yrs schooling', 9.1, '177 of 195', '34 of 48', 10.3),
                                                     ('mys_2023', 'mean yrs schooling', 2.9, '185 of 193', '41 of 48', 6.2),
                                                     ('gnipc_2023', 'GNI pc 2021 PPP', 4202, '157 of 193', '19 of 48', 4352)]:
    v = hs.loc['SEN', col]; q = urank(col); qq = urank(col, subset=ss)
    dpp = 0 if col.startswith('gni') else 1
    ok = round(v, dpp) == shown_v and f'{q[0]} of {q[1]}' == shown_r and f'{qq[0]} of {qq[1]}' == shown_rr
    sv = hs.loc['ZZJ.SSA', col]
    if ssa_v is not None:
        ok = ok and round(sv, dpp) == ssa_v
    rec('s1-human-development-table', lab, f'{shown_v}; {shown_r}; {shown_rr}; SSA {ssa_v}', f'{v:.3f}; {q[0]} of {q[1]}; {qq[0]} of {qq[1]}; SSA {sv:.3f}', raw_h, ok)
# gaps in scorecard
for col, shown in [('hdi_2023', -0.038), ('eys_2023', -1.2), ('mys_2023', -3.2), ('gnipc_2023', -150)]:
    gap = hs.loc['SEN', col] - hs.loc['ZZJ.SSA', col]
    dpp = 3 if col.startswith('hdi') else (0 if col.startswith('gni') else 1)
    rec('s1-human-development-table', f'gap {col}', shown, round(gap, 4), raw_h, round(gap, dpp) == shown)
inc_minus_hdi = urank('gnipc_2023')[0] - urank('hdi_2023')[0]
rec('s1-human-development-table', 'GNI rank minus HDI rank', -12, inc_minus_hdi, raw_h, inc_minus_hdi == -12, f"UNDP's own published column? see note")
for iso, shown in [('CIV', -21), ('GHA', -8), ('MLI', -10)]:
    x = urank('gnipc_2023', iso)[0] - urank('hdi_2023', iso)[0]
    rec('s1-human-development-table', f'{iso} GNI rank minus HDI rank', shown, x, raw_h, x == shown)
mys_ratio = hs.loc['SEN', 'mys_2023'] / hs.loc['ZZJ.SSA', 'mys_2023'] * 100
eys_ratio = hs.loc['SEN', 'eys_2023'] / hs.loc['ZZJ.SSA', 'eys_2023'] * 100
rec('s1.md', 'mean years as % of region', 48, round(mys_ratio, 2), raw_h, round(mys_ratio) == 48)
rec('s1.md', 'expected years as % of region', 88, round(eys_ratio, 2), raw_h, round(eys_ratio) == 88)

# ---------- WDI human rows ----------
def latest_window(code, year, iso='SEN', window=5, subset=None, higher=True):
    w = wdi_wide(code)
    cols = [y for y in range(year - window + 1, year + 1) if y in w.columns]
    lv = w[cols].ffill(axis=1).iloc[:, -1]
    lv = lv[lv.index.isin(eco)].dropna()
    if subset is not None:
        lv = lv[lv.index.isin(subset)]
    return rank_of(lv.to_dict(), iso, higher_better=higher), lv


for code, yr, lab, sv, ssav, sr_, srr in [('SP.DYN.LE00.IN', 2024, 'life expectancy', 68.9, 62.8, '161 of 217', '6 of 48'),
                                          ('SE.ADT.LITR.ZS', 2023, 'adult literacy', 50.4, 68.4, '101 of 108', '29 of 35'),
                                          ('SE.PRM.ENRR', 2024, 'primary gross enrollment', 85.3, 97.1, '173 of 191', '34 of 41'),
                                          ('SE.SEC.ENRR', 2023, 'secondary gross enrollment', 44.1, 45.7, '160 of 175', '21 of 34'),
                                          ('SE.TER.ENRR', 2021, 'tertiary gross enrollment', 14.7, 9.3, '129 of 153', '11 of 27')]:
    w = wdi_wide(code)
    v = w.loc['SEN', yr]; a = w.loc['SSF', yr]
    (q, lv) = latest_window(code, yr); (qq, _) = latest_window(code, yr, subset=ss)
    ok = round(v, 1) == sv and round(a, 1) == ssav and f'{q[0]} of {q[1]}' == sr_ and f'{qq[0]} of {qq[1]}' == srr
    rec('s1-human-development-table/s1 charts', lab + f' {yr}', f'{sv} vs {ssav}; {sr_}; {srr}', f'{v:.2f} vs {a:.2f}; {q[0]} of {q[1]}; {qq[0]} of {qq[1]}', f'data/raw/wdi/{code}', ok)
    if code == 'SE.ADT.LITR.ZS':
        hi = regions().set_index('iso3').income_code
        nhi = int((hi.reindex(lv.index) == 'HIC').sum())
        rec('s1-literacy', 'high income among the 108', 16, nhi, f'data/raw/wdi/{code} + regions.csv', nhi == 16)
        rec('s1-literacy', 'SEN literacy 2011 / 2013', '51.8 / 43.5', f"{w.loc['SEN', 2011]:.2f} / {w.loc['SEN', 2013]:.2f}", f'data/raw/wdi/{code}', round(w.loc['SEN', 2011], 1) == 51.8 and round(w.loc['SEN', 2013], 1) == 43.5)
        nv = w.loc['SEN'].dropna(); nv = nv[(nv.index >= 2000)]
        rec('s1-literacy', 'SEN literacy values 2002-2023 count', 11, len(nv), f'data/raw/wdi/{code}', len(nv) == 11 and nv.index.min() == 2002)
        for iso, yv, shown in [('CIV', 2021, 50), ('GHA', 2021, 76)]:
            rec('s1-literacy', f'{iso} literacy {yv}', shown, round(w.loc[iso, yv], 2), f'data/raw/wdi/{code}', round(w.loc[iso, yv]) == shown)
        mli = w.loc['MLI', [y for y in range(2019, 2024)]].dropna()
        rec('s1-literacy', 'Mali no value 2019-2023', 'none', len(mli), f'data/raw/wdi/{code}', len(mli) == 0)
        # chart series
        lc = chart('s1-literacy'); lb = []
        for sr in lc['data']['series']:
            tr = w.loc[sr['iso3']].dropna().to_dict()
            o = []; compare_series(sr['x'], sr['y'], tr, sr['iso3'], o)
            if o[-1]['bad']:
                lb.append((sr['iso3'], o[-1]['examples']))
        rec('s1-literacy', 'literacy series (53 values)', '53 values', f'{len(lb)} series differ', f'data/raw/wdi/{code}', not lb, str(lb))
    if code == 'SP.DYN.LE00.IN':
        lc = chart('s1-life-expectancy'); lb = []
        for sr in lc['data']['series']:
            tr = w.loc[sr['iso3']].dropna().to_dict()
            o = []; compare_series(sr['x'], sr['y'], tr, sr['iso3'], o)
            if o[-1]['bad']:
                lb.append((sr['iso3'], o[-1]['examples']))
        rec('s1-life-expectancy', 'life expectancy series (400 values)', '400 values', f'{len(lb)} series differ', f'data/raw/wdi/{code}', not lb, str(lb))
        g00 = w.loc['SEN', 2000] - w.loc['SSF', 2000]; g24 = w.loc['SEN', 2024] - w.loc['SSF', 2024]
        rec('s1-life-expectancy', 'lead over region 2000 / 2024', '6.0 / 6.1', f'{g00:.3f} / {g24:.3f}', f'data/raw/wdi/{code}', round(g00, 1) == 6.0 and round(g24, 1) == 6.1)

# enrollment chart values
en = chart('s1-enrollment'); eb = []
codes = {'Primary (2024)': ('SE.PRM.ENRR', 2024), 'Secondary (2023)': ('SE.SEC.ENRR', 2023), 'Tertiary (2021)': ('SE.TER.ENRR', 2021)}
for sr in en['data']['series']:
    for xl, yv in zip(sr['x'], sr['y']):
        code, yr = codes[xl]
        w = wdi_wide(code)
        row = w.loc[sr['iso3'], [y for y in range(yr - 4, yr + 1) if y in w.columns]].dropna()
        tv = row.iloc[-1] if len(row) else None
        if (tv is None) != (yv is None) or (tv is not None and round(tv, 1) != yv):
            eb.append((sr['iso3'], xl, yv, tv, row.index[-1] if len(row) else None))
rec('s1-enrollment', 'enrollment bars (14 values)', '14 values', f'{len(eb)} differ', 'data/raw/wdi/SE.*.ENRR', not eb, str(eb))
w = wdi_wide('SE.SEC.ENRR'); wp = wdi_wide('SE.PRM.ENRR')
rec('s1-enrollment', 'secondary 2015 / 2019', '50.5 / 44.5', f"{w.loc['SEN', 2015]:.2f} / {w.loc['SEN', 2019]:.2f}", 'data/raw/wdi/SE.SEC.ENRR', round(w.loc['SEN', 2015], 1) == 50.5 and round(w.loc['SEN', 2019], 1) == 44.5)
rec('s1 takeaways', 'primary 2015 / 2019', '84.9 / 83.3', f"{wp.loc['SEN', 2015]:.2f} / {wp.loc['SEN', 2019]:.2f}", 'data/raw/wdi/SE.PRM.ENRR', round(wp.loc['SEN', 2015], 1) == 84.9 and round(wp.loc['SEN', 2019], 1) == 83.3)
miss_p = [y for y in range(2000, 2025) if pd.isna(wp.loc['SEN'].get(y, np.nan))]
last_s = int(w.loc['SEN'].dropna().index.max())
miss_s = [y for y in range(2000, last_s + 1) if pd.isna(w.loc['SEN'].get(y, np.nan))]
rec('s1-enrollment', 'missing primary years 2000-2024', '2016-2018', miss_p, 'data/raw/wdi/SE.PRM.ENRR', miss_p == [2016, 2017, 2018])
rec('s1-enrollment', 'missing secondary years 2000-last (2023)', '2003, 2007, 2009, 2016-2018', miss_s, 'data/raw/wdi/SE.SEC.ENRR', miss_s == [2003, 2007, 2009, 2016, 2017, 2018])
wt = wdi_wide('SE.TER.ENRR')
rec('s1 takeaways', 'tertiary SEN 2024', 15.3, round(wt.loc['SEN'].get(2024, np.nan), 2), 'data/raw/wdi/SE.TER.ENRR', round(wt.loc['SEN'].get(2024, np.nan), 1) == 15.3)
ssf_ter_last = wt.loc['SSF'].dropna().index.max()
rec('s1 takeaways', 'SSF tertiary ends', 2021, ssf_ter_last, 'data/raw/wdi/SE.TER.ENRR', ssf_ter_last == 2021)

df = pd.DataFrame(R)
df.to_csv('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r2_results_s1.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 120); pd.set_option('display.max_rows', 500)
print(df[['where', 'what', 'shown', 'derived', 'match']].to_string())
print(df[df.match != 'match'][['where', 'what', 'shown', 'derived', 'note']].to_string())
