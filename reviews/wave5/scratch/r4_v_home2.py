"""T5.1 r4: final status for the two home facts the regex pass missed (read by hand)."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("home2")
log.add("home country table", "President Bassirou Diomaye Faye (World Bank overview)", "in source", "found", "wb_senegal_country_overview.html", status="match",
        note="'President Bassirou Diomaye Diakhar Faye was elected on March 24, 2024' (HTML; first regex missed the middle name)")
log.add("home country table", "French official, Wolof most spoken (World Bank CPF 2020)", "in source", "found", "wb_cpf_fy20_24.pdf p.9", status="match",
        note="'The Wolof language remains the dominant form of verbal communication ... the state bureaucracy and the education system use French as their official language'")
log.save()
