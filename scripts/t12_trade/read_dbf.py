import struct, sys, csv
def read_dbf(path, enc='utf-8'):
    with open(path,'rb') as f:
        hdr=f.read(32); n=struct.unpack('<I',hdr[4:8])[0]; hlen,rlen=struct.unpack('<HH',hdr[8:12])
        fields=[]
        while True:
            d=f.read(32)
            if d[0]==0x0D: break
            name=d[:11].split(b'\x00')[0].decode(); typ=chr(d[11]); flen=d[16]; fields.append((name,typ,flen))
        f.seek(hlen); rows=[]
        for _ in range(n):
            r=f.read(rlen)
            if not r or r[0:1]==b'*': continue
            pos=1; rec={}
            for name,typ,flen in fields:
                rec[name]=r[pos:pos+flen].decode(enc,'replace').strip(); pos+=flen
            rows.append(rec)
    return fields, rows
if __name__=='__main__':
    fields, rows = read_dbf(sys.argv[1])
    keep=['name','nameascii','featurecla','adm0cap','capin','adm0_a3','sov_a3','iso_a2','adm0name','latitude','longitude','pop_max','worldcity','megacity']
    keep=[k for k in keep if k in [f[0] for f in fields]]
    w=csv.DictWriter(open(sys.argv[2],'w',newline='',encoding='utf-8'), fieldnames=keep, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    print(len(rows), [f[0] for f in fields])
