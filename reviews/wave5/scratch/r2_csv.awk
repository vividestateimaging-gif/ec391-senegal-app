# r2 T5.1 helper (session 2, Python denied): quote-aware CSV splitter for BWK awk.
# csvsplit(line, arr) fills arr[1..n] with the fields of one CSV line and returns n.
# Handles "quoted, fields" and doubled quotes "" inside quotes. One physical line = one record.
function csvsplit(s, a,    n, i, c, f, inq, L) {
    n = 0; f = ""; inq = 0; L = length(s)
    for (i = 1; i <= L; i++) {
        c = substr(s, i, 1)
        if (inq) {
            if (c == "\"") {
                if (substr(s, i + 1, 1) == "\"") { f = f "\""; i++ }
                else inq = 0
            } else f = f c
        } else {
            if (c == "\"") inq = 1
            else if (c == ",") { a[++n] = f; f = "" }
            else if (c == "\r") { }
            else f = f c
        }
    }
    a[++n] = f
    return n
}
