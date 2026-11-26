# r2 T5.1 (session 2): chart sources vs data/MANIFEST.csv.
# Usage: awk -f r2_csv.awk -f r2_srccheck.awk data/MANIFEST.csv chart_sources.tsv
# chart_sources.tsv columns: chart id, url, retrieved, name (from jq).
# Prints one line per problem: URL not in manifest, or retrieved date not among the manifest dates for that URL.
FNR == NR {
    if (FNR == 1) next
    n = csvsplit($0, a)
    u = a[3]; gsub(/^ +| +$/, "", u)
    dates[u] = dates[u] " " a[4]
    files[u]++
    nu = u; sub(/\/$/, "", nu); norm[nu] = u
    next
}
{
    split($0, b, "\t")
    id = b[1]; u = b[2]; r = b[3]; nm = b[4]
    total++
    if (u in dates) {
        if (index(dates[u] " ", " " r " ") == 0) { print "DATE\t" id "\t" r "\tmanifest:" dates[u] "\t" u "\t" nm; bad++ }
        else ok++
    } else {
        nu = u; sub(/\/$/, "", nu)
        if (nu in norm) { print "SLASH\t" id "\t" r "\t" u "\t" nm; ok++ }
        else { print "NOURL\t" id "\t" r "\t" u "\t" nm; bad++ }
    }
}
END { print "TOTAL sources " total ", ok " ok ", problems " bad }
