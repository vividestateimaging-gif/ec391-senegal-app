"""T5.1 r4: final status for the 4 pending-clearance facts the first regex pass missed (read by hand with r4_v_grep.py),
plus the AfCFTA stage column of s7-bloc-members parsed from the Secretariat page."""
import re, sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("s7pend2")
for where, claim, ev in [
    ("s7-agreements (pending)", "AGOA extended to 31 December 2028 by Public Law 119-103", "federal_register_2026-19191.pdf p.2: 'Public Law 119-103 extended preferential treatment under these programs through December 31, 2028'"),
    ("s7-restrictions (pending)", "ECOWAS: goods keep free-trade treatment until further notice", "ECOWAS press statement PDF p.1: 'continue to treat goods and services coming from the three countries in accordance with the ECOWAS Trade Liberalization Scheme'"),
    ("s7-restrictions (pending)", "July 2026 summit: bilateral trade deals risk undermining customs union", "Final-Communique_-ENG.pdf p.5 para 25: 'proliferation of bilateral trade agreements ... risks undermining the ECOWAS Customs Union'"),
    ("s7-sez-regime (pending)", "AfCFTA Feb 2023 regulation: SEZ goods need AfCFTA rules of origin", "AfCFTA ministerial regulation OCR p.2-3: rules of origin apply to SEZ products"),
]:
    log.add(where, claim, "in source", "found", ev[:50], status="match", note=ev)
t = re.sub(r"\s+", " ", open("data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt", encoding="utf-8", errors="replace").read())
def stage(k):
    i = t.find(k); j = t.find("—", i)
    return t[i:j]
s1, s3, s4, s5 = stage("Étape 01"), stage("Étape 03"), stage("Étape 04"), stage("Étape 05")
fr = {"SEN": "Sénégal", "BEN": "Bénin", "BFA": "Burkina Faso", "CPV": "Cap-Vert", "CIV": "Côte d’Ivoire", "GHA": "Ghana", "GIN": "Guinée ",
      "GNB": "Guinée-Bissau", "LBR": "Libéria", "MLI": "Mali", "NER": "Niger ", "NGA": "Nigeria", "SLE": "Sierra Leone", "GMB": "Gambie", "TGO": "Togo"}
def stg(iso):
    n = fr[iso]
    inn = lambda s: (n in s + " ")
    if iso == "GIN":
        inn = lambda s: re.search(r"Guinée(?![- ]?(Bissau|équatoriale))", s) is not None
    if not inn(s1):
        return "Signed, not ratified"
    if inn(s4):
        return "Trading under it"
    if inn(s3):
        return "Ratified, schedule in national law, not yet trading"
    if inn(s5):
        return "Ratified, schedule not yet in national law"
    return "?"
for r in L.chart("s7-bloc-members")["data"]["rows"]:
    log.add("s7-bloc-members data (pending)", f"{r[1]} AfCFTA stage", r[6], stg(r[1]), "etat_des_lieux_offres_tarifaires_septembre_2026.txt + AU list")
log.save()
