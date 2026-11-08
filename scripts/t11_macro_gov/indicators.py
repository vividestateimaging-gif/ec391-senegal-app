"""Indicator lists for task T1.1 (macro and governance data).

Every World Bank series pulled by pull_worldbank.py and cleaned by clean_worldbank.py
is listed here once, with the clean file it lands in and its unit.
"""

# (code, clean_file_theme, unit)
# theme -> data/clean/macro_<theme>.csv or gov_<theme>.csv

WDI_SOURCE_ID = 2  # World Development Indicators
WGI_SOURCE_ID = 3  # Worldwide Governance Indicators
LPI_SOURCE_ID = 66  # Logistics Performance Index
DB_SOURCE_ID = 1  # Doing Business (discontinued 2021)
ARCHIVE_SOURCE_ID = 57  # WDI Database Archives

WDI_SERIES = [
    # GDP and growth -> macro_gdp.csv
    ("NY.GDP.MKTP.CD", "macro_gdp", "current US$"),
    ("NY.GDP.MKTP.PP.CD", "macro_gdp", "current international $ (PPP)"),
    ("NY.GDP.PCAP.CD", "macro_gdp", "current US$ per person"),
    ("NY.GDP.PCAP.PP.CD", "macro_gdp", "current international $ (PPP) per person"),
    ("NY.GDP.MKTP.KD.ZG", "macro_gdp", "annual % (real, constant prices)"),
    ("NY.GDP.MKTP.KD", "macro_gdp", "constant 2015 US$"),
    ("NY.GDP.PCAP.KD", "macro_gdp", "constant 2015 US$ per person"),
    ("NY.GDP.PCAP.KD.ZG", "macro_gdp", "annual % (real, constant prices)"),
    # Poverty and inequality -> macro_poverty.csv
    ("SI.POV.DDAY", "macro_poverty", "% of population (line: $3.00 a day, 2021 PPP)"),
    ("SI.POV.LMIC", "macro_poverty", "% of population (line: $4.20 a day, 2021 PPP)"),
    ("SI.POV.GINI", "macro_poverty", "Gini index (0 = perfect equality, 100 = perfect inequality)"),
    # Openness and trade -> macro_trade.csv
    ("NE.TRD.GNFS.ZS", "macro_trade", "% of GDP"),
    ("NE.EXP.GNFS.ZS", "macro_trade", "% of GDP"),
    ("NE.IMP.GNFS.ZS", "macro_trade", "% of GDP"),
    ("NE.EXP.GNFS.CD", "macro_trade", "current US$"),
    ("NE.IMP.GNFS.CD", "macro_trade", "current US$"),
    ("BX.GSR.MRCH.CD", "macro_trade", "current US$ (balance of payments)"),
    ("BM.GSR.MRCH.CD", "macro_trade", "current US$ (balance of payments)"),
    ("BX.GSR.NFSV.CD", "macro_trade", "current US$ (balance of payments)"),
    ("BM.GSR.NFSV.CD", "macro_trade", "current US$ (balance of payments)"),
    ("BN.GSR.MRCH.CD", "macro_trade", "current US$ (balance of payments)"),
    ("BN.GSR.GNFS.CD", "macro_trade", "current US$ (balance of payments)"),
    ("TX.VAL.MRCH.CD.WT", "macro_trade", "current US$ (WTO merchandise trade)"),
    ("TM.VAL.MRCH.CD.WT", "macro_trade", "current US$ (WTO merchandise trade)"),
    ("BN.CAB.XOKA.GD.ZS", "macro_trade", "% of GDP"),
    # FDI -> macro_fdi.csv
    ("BX.KLT.DINV.WD.GD.ZS", "macro_fdi", "% of GDP"),
    ("BX.KLT.DINV.CD.WD", "macro_fdi", "current US$ (balance of payments)"),
    ("BM.KLT.DINV.CD.WD", "macro_fdi", "current US$ (balance of payments)"),
    ("BM.KLT.DINV.WD.GD.ZS", "macro_fdi", "% of GDP"),
    # Natural resource rents -> macro_resources.csv
    ("NY.GDP.TOTL.RT.ZS", "macro_resources", "% of GDP"),
    ("NY.GDP.PETR.RT.ZS", "macro_resources", "% of GDP"),
    ("NY.GDP.NGAS.RT.ZS", "macro_resources", "% of GDP"),
    ("NY.GDP.COAL.RT.ZS", "macro_resources", "% of GDP"),
    ("NY.GDP.MINR.RT.ZS", "macro_resources", "% of GDP"),
    ("NY.GDP.FRST.RT.ZS", "macro_resources", "% of GDP"),
    # Human development, population, labor -> macro_social.csv
    ("SP.DYN.LE00.IN", "macro_social", "years"),
    ("SE.ADT.LITR.ZS", "macro_social", "% of people ages 15 and above"),
    ("SE.PRM.ENRR", "macro_social", "% gross enrollment ratio"),
    ("SE.SEC.ENRR", "macro_social", "% gross enrollment ratio"),
    ("SE.TER.ENRR", "macro_social", "% gross enrollment ratio"),
    ("SE.PRM.NENR", "macro_social", "% net enrollment ratio"),
    ("SP.POP.TOTL", "macro_social", "people"),
    ("SL.TLF.TOTL.IN", "macro_social", "people"),
    # Prices and exchange rates -> macro_prices.csv
    ("FP.CPI.TOTL.ZG", "macro_prices", "annual %"),
    ("PA.NUS.FCRF", "macro_prices", "local currency units per US$, period average"),
    ("PX.REX.REER", "macro_prices", "index, 2010 = 100"),
    # B-READY (Business Ready) scores, carried in WDI -> gov_bready.csv
    ("IC.BRE.P1.RF", "gov_bready", "score 0-100"),
    ("IC.BRE.P2.PS", "gov_bready", "score 0-100"),
    ("IC.BRE.P3.OE", "gov_bready", "score 0-100"),
    ("IC.BRE.BE.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.BL.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.US.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.LB.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.FS.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.IT.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.TX.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.DR.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.MC.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.BI.OS", "gov_bready", "score 0-100"),
    ("IC.BRE.IT.P1", "gov_bready", "score 0-100"),
    ("IC.BRE.IT.P2", "gov_bready", "score 0-100"),
    ("IC.BRE.IT.P3", "gov_bready", "score 0-100"),
]

WGI_DIMS = ["VA", "PV", "GE", "RQ", "RL", "CC"]
WGI_MEASURES = [
    ("EST", "estimate, standard normal units (approx. -2.5 to +2.5)"),
    ("SC", "governance score 0-100 (linear rescaling, not a percentile)"),
    ("SC_LB", "governance score 0-100, lower bound of 90% CI"),
    ("SC_UB", "governance score 0-100, upper bound of 90% CI"),
    ("SE", "standard error of the estimate"),
    ("SR", "number of underlying data sources"),
]
WGI_SERIES = [
    (f"GOV_WGI_{d}.{m}", "gov_wgi", unit) for d in WGI_DIMS for (m, unit) in WGI_MEASURES
]

LPI_SERIES = [
    ("LP.LPI.OVRL.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.OVRL.XQ.LB", "gov_lpi", "score 1-5, lower bound"),
    ("LP.LPI.OVRL.XQ.UB", "gov_lpi", "score 1-5, upper bound"),
    ("LP.LPI.OVRL.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.OVRL.RK.LB", "gov_lpi", "rank, lower bound"),
    ("LP.LPI.OVRL.RK.UB", "gov_lpi", "rank, upper bound"),
    ("LP.LPI.OVRL.RK.ZS", "gov_lpi", "% of highest performer"),
    ("LP.LPI.CUST.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.INFR.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.ITRN.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.LOGS.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.TRAC.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.TIME.XQ", "gov_lpi", "score 1-5 (5 = best)"),
    ("LP.LPI.CUST.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.INFR.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.ITRN.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.LOGS.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.TRAC.RK", "gov_lpi", "rank (1 = best)"),
    ("LP.LPI.TIME.RK", "gov_lpi", "rank (1 = best)"),
]

# Doing Business (source 1) is pulled as JSON, never as the CSV bulk download:
# the CSV route for source=1 silently serves the WDI archive (source 57), where each
# value is summed across archive versions (Senegal 2019 shows 4797 = 123 x 39).
DB_SERIES = [
    ("IC.BUS.EASE.XQ", "gov_doing_business", "rank (1 = most business-friendly), of 190"),
    ("IC.BUS.EASE.DFRN.XQ.DB1719", "gov_doing_business", "score 0-100 (DB17-20 methodology)"),
    ("TRD.ACRS.BRDR.RK.DB19", "gov_doing_business", "rank (1 = most business-friendly), of 190"),
    ("TRD.ACRS.BRDR.DB1619.DFRN", "gov_doing_business", "score 0-100 (DB16-20 methodology)"),
]

# WDI archive version that still carries the $2.15 a day (2017 PPP) poverty line.
# Versions 202209 to 202504 use $2.15 (2017 PPP). From 202506 the line is $3.00 (2021 PPP).
ARCHIVE_POVERTY_VERSION = "202504"

# Series also written 1960 onward for the long-run development timeline (macro_longrun.csv)
LONGRUN_SERIES = [
    "NY.GDP.MKTP.CD",
    "NY.GDP.PCAP.KD",
    "NY.GDP.MKTP.KD.ZG",
    "NY.GDP.PCAP.KD.ZG",
    "FP.CPI.TOTL.ZG",
    "PA.NUS.FCRF",
    "SP.POP.TOTL",
    "NE.TRD.GNFS.ZS",
]

FOCUS = ["SEN", "CIV", "GHA", "MLI"]
KEEP_AGGREGATES = ["SSF", "WLD"]
