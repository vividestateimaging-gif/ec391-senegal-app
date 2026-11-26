"""r2: fourth (final) search batch for loose ends. Run: .venv/bin/python -I reviews/wave5/scratch/r2_docsearch4.py"""
import sys, os, glob
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = f'{ROOT}/reviews/wave5/scratch'
sys.path.insert(0, SCR)
from r2_text import search
OUT = open(f'{SCR}/r2_docsearch4_out.txt', 'w', encoding='utf-8')


def s(label, path, *pats, ctx=130, maxn=2):
    OUT.write(f'\n######## {label}\n   FILE {path}\n')
    full = path if path.startswith('/') else os.path.join(ROOT, path)
    if not os.path.exists(full):
        OUT.write('   MISSING FILE\n')
        return
    for pat in pats:
        try:
            n, hits = search(full, pat, ctx=ctx, maxn=maxn)
        except Exception as e:
            OUT.write(f'--- {pat!r}: ERROR {e}\n')
            continue
        OUT.write(f'--- {pat!r}: {n} hits\n')
        for pg, txt in hits:
            OUT.write(f'   p{pg}: ..{txt}..\n')
    OUT.flush()


TPR7 = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf'
TPR0 = 'data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf'
WIR19 = 'data/raw/unctad_wir/t17_unctad_wir2019_en.pdf'
WIR26 = 'data/raw/unctad_wir/t17_unctad_wir2026_en.pdf'
s('P1 TPR main: checkpoints / roadblocks wording', TPR0, 'check.?points?.{0,200}', 'road.?blocks?.{0,200}', 'control posts?.{0,200}', 'illicit.{0,200}', 'do not move freely|free movement of goods.{0,200}')
s('P2 TPR annex: Table 3.2 gold and arms, 3.31 sugar wheat flour', TPR7, 'gold.{0,120}', 'arms.{0,120}|weapons.{0,120}', 'sugar \\(1701\\)|CFAF.{0,20}/kg of sugar|sugar.{0,80}trigger|wheat flour.{0,60}CFAF|CFAF.{0,40}wheat flour', 'tomato.{0,100}')
s('P3 TPR annex: Table 3.3 fiscal revenue row', TPR7, 'Table 3\\.3.{0,500}', 'As a percentage of fiscal revenue.{0,120}|% of fiscal revenue.{0,120}|of tax revenue.{0,120}')
s('P4 WIR 2019: Cyprus conduit (p73), Caribbean list note a (p230)', WIR19, 'Cyprus.{0,160}conduit|conduit.{0,200}Cyprus', 'Anguilla.{0,400}', 'note a.{0,300}|Financial centres in the Caribbean.{0,400}')
s('P5 WIR 2026: 2024 reference price royalty (p138), five-year BIT phase-out (p171)', WIR26, 'In the years fo.{0,400}', 'reference price.{0,300}|declared price.{0,300}|index.{0,80}price.{0,200}', 'existing BITs.{0,300}|existing bilateral investment treaties.{0,300}|terminat.{0,160}five|within five.{0,200}|phased out.{0,200}')
# "473 million barrels" and "upper-middle-income ... 2035" anywhere in saved World Bank / WTO / IMF docs
for f in sorted(glob.glob(f'{ROOT}/data/raw/worldbank/**/*.pdf', recursive=True)) + [f'{ROOT}/{TPR7}', f'{ROOT}/data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf']:
    s(f'P6 473 barrels / upper-middle 2035 in {os.path.relpath(f, ROOT)}', f, '473.{0,10}million.{0,150}|473 ?mn.{0,100}', 'upper.middle.{0,160}', 'emerg.{0,120}2035|2035.{0,120}emerg')
s('P7 WB country overview html: 473 / upper middle / 2035', 'data/raw/worldbank/T1.6/wb_senegal_country_overview.html', '473.{0,160}', 'upper.middle.{0,160}', '2035.{0,160}', 'oil.{0,200}')
s('P8 BCEAO chronology: 2014 oil discovery', 'data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf', 'p.trol.{0,200}', 'Sangomar.{0,200}|SNE.{0,200}')
OUT.write('\nDONE\n')
OUT.close()
print('ok')
