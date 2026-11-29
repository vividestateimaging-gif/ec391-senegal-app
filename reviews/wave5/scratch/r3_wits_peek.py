import zipfile, io
Z = zipfile.ZipFile("/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_wits_gvc/gvc_trade.zip")
for i in Z.infolist():
    print(i.filename, i.file_size, i.compress_size)
for name in Z.namelist():
    with Z.open(name) as fh:
        t = io.TextIOWrapper(fh, encoding="utf-8", errors="replace")
        print("==", name)
        for k in range(6):
            print("  ", t.readline().rstrip()[:400])
